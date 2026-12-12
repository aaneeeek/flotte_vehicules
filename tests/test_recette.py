"""Tests de recette complémentaires : cas limites, validations et erreurs que les autres fichiers ne couvrent pas.

Réutilise les fixtures de conftest.py (client, sa = Super Administrateur, admin = Administrateur validé).
Lancer : pytest tests/test_recette.py -v
"""
import pytest

VEHICLE = {"plate": "LT 900 ZZ", "model": "Isuzu NPR", "vtype": "camion", "year": 2020, "mileage": 5000}


def vehicle(client, h, **kw):
    r = client.post("/vehicles", json=VEHICLE | kw, headers=h)
    assert r.status_code == 201, r.text
    return r.json()


# --- comptes -----------------------------------------------------------------------------

def test_registration_rejects_empty_fields(client):
    for body in ({"username": "", "full_name": "A", "password": "pw"},
                 {"username": "a", "full_name": "", "password": "pw"},
                 {"username": "a", "full_name": "A", "password": ""}):
        assert client.post("/auth/register", json=body).status_code == 422


def test_decision_on_unknown_user_is_404(client, sa):
    assert client.post("/users/9999/decision", json={"approve": True}, headers=sa).status_code == 404


def test_admin_cannot_validate_accounts(client, admin):
    assert client.post("/users/1/decision", json={"approve": True}, headers=admin).status_code == 403


def test_user_list_never_exposes_password_hashes(client, sa, admin):
    for u in client.get("/users", headers=sa).json():
        assert not any("pass" in k.lower() or "hash" in k.lower() for k in u)


# --- appareils ---------------------------------------------------------------------------

def test_device_registration_updates_instead_of_duplicating(client, sa):
    assert client.post("/devices/register", json={"name": "poste1", "host": "127.0.0.1", "port": 9001}).json() == {"ok": True}
    client.post("/devices/register", json={"name": "poste1", "host": "127.0.0.1", "port": 9002})
    devs = client.get("/devices", headers=sa).json()
    assert len(devs) == 1 and devs[0]["port"] == 9002


# --- véhicules : validations -------------------------------------------------------------

@pytest.mark.parametrize("patch", [
    {"year": 1899}, {"year": 2101}, {"mileage": -1}, {"vtype": "avion"}, {"status": "CASSE"}, {"plate": ""}, {"model": ""},
])
def test_vehicle_invalid_values_are_refused(client, admin, patch):
    assert client.post("/vehicles", json=VEHICLE | patch, headers=admin).status_code == 422


def test_vehicle_text_is_trimmed(client, admin):
    v = vehicle(client, admin, plate="  CE 1 AB  ", model="  Corolla ")
    assert v["model"] == "Corolla" and v["plate"].strip() == v["plate"]


def test_vehicle_update_and_delete_unknown_id(client, admin):
    assert client.put("/vehicles/9999", json=VEHICLE, headers=admin).status_code == 404
    assert client.delete("/vehicles/9999", headers=admin).status_code == 404


def test_vehicle_update_validates_too(client, admin):
    v = vehicle(client, admin)
    assert client.put(f"/vehicles/{v['id']}", json=VEHICLE | {"year": 1800}, headers=admin).status_code == 422


def test_vehicle_can_be_deleted_once_history_is_removed(client, admin):
    v = vehicle(client, admin)
    m = client.post("/maintenance", json={"vehicle_id": v["id"], "kind": "Vidange", "planned_date": "2026-12-20"}, headers=admin).json()
    assert client.delete(f"/vehicles/{v['id']}", headers=admin).status_code == 409
    assert client.delete(f"/maintenance/{m['id']}", headers=admin).status_code == 200
    assert client.delete(f"/vehicles/{v['id']}", headers=admin).status_code == 200
    assert client.get("/vehicles", headers=admin).json() == []


# --- maintenance -------------------------------------------------------------------------

@pytest.mark.parametrize("patch", [{"planned_date": "pas-une-date"}, {"kind": ""}, {"status": "ANNULEE"}])
def test_maintenance_invalid_values_are_refused(client, admin, patch):
    v = vehicle(client, admin)
    body = {"vehicle_id": v["id"], "kind": "Vidange", "planned_date": "2026-12-20"} | patch
    assert client.post("/maintenance", json=body, headers=admin).status_code == 422


def test_maintenance_unknown_ids(client, admin):
    body = {"vehicle_id": 1, "kind": "X", "planned_date": "2026-12-20"}
    assert client.put("/maintenance/9999", json=body, headers=admin).status_code == 404
    assert client.patch("/maintenance/9999/done", headers=admin).status_code == 404
    assert client.delete("/maintenance/9999", headers=admin).status_code == 404


def test_finishing_maintenance_twice_is_harmless(client, admin):
    v = vehicle(client, admin, status="EN_MAINTENANCE")
    m = client.post("/maintenance", json={"vehicle_id": v["id"], "kind": "Révision", "planned_date": "2026-12-01"}, headers=admin).json()
    for _ in range(2):
        assert client.patch(f"/maintenance/{m['id']}/done", headers=admin).json()["status"] == "TERMINEE"
    assert client.get("/vehicles", headers=admin).json()[0]["status"] == "EN_SERVICE"


# --- trajets -----------------------------------------------------------------------------

@pytest.mark.parametrize("patch", [{"origin": ""}, {"destination": ""}, {"depart_date": "31/12/2026"}, {"status": "PERDU"}, {"distance_km": -1}])
def test_journey_invalid_values_are_refused(client, admin, patch):
    v = vehicle(client, admin)
    body = {"vehicle_id": v["id"], "origin": "Douala", "destination": "Kribi", "depart_date": "2026-12-11"} | patch
    assert client.post("/journeys", json=body, headers=admin).status_code == 422


def test_journey_unknown_vehicle_or_id(client, admin):
    v = vehicle(client, admin)
    body = {"vehicle_id": 9999, "origin": "A", "destination": "B", "depart_date": "2026-12-11"}
    assert client.post("/journeys", json=body, headers=admin).status_code == 404
    j = client.post("/journeys", json=body | {"vehicle_id": v["id"]}, headers=admin).json()
    assert client.put(f"/journeys/{j['id']}", json=body, headers=admin).status_code == 404   # véhicule inconnu
    assert client.put("/journeys/9999", json=body | {"vehicle_id": v["id"]}, headers=admin).status_code == 404
    assert client.delete("/journeys/9999", headers=admin).status_code == 404


@pytest.mark.xfail(reason="ANOMALIE : un trajet peut être planifié pour un véhicule EN_PANNE (aucune règle de gestion)", strict=False)
def test_journey_refused_for_a_broken_vehicle(client, admin):
    v = vehicle(client, admin, status="EN_PANNE")
    body = {"vehicle_id": v["id"], "origin": "A", "destination": "B", "depart_date": "2026-12-11"}
    assert client.post("/journeys", json=body, headers=admin).status_code in (400, 409, 422)


# --- tableau de bord ---------------------------------------------------------------------

def test_stats_follow_changes(client, admin):
    v = vehicle(client, admin)
    m = client.post("/maintenance", json={"vehicle_id": v["id"], "kind": "V", "planned_date": "2026-12-20"}, headers=admin).json()
    client.post("/journeys", json={"vehicle_id": v["id"], "origin": "A", "destination": "B", "depart_date": "2026-12-11"}, headers=admin)
    s = client.get("/stats", headers=admin).json()
    assert (s["vehicles"], s["maintenance_open"], s["journeys"]) == (1, 1, 1)
    client.patch(f"/maintenance/{m['id']}/done", headers=admin)
    assert client.get("/stats", headers=admin).json()["maintenance_open"] == 0
