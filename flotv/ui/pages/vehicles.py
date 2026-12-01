from .base import TablePage

VTYPES = [("Camion", "camion"), ("Pick-up", "pickup"), ("Jeep 4x4", "jeep"), ("Fourgon", "fourgon"), ("Berline", "berline")]


VSTATUS = [("En service", "EN_SERVICE"), ("En maintenance", "EN_MAINTENANCE"), ("En panne", "EN_PANNE")]


def vehicle_choices(api):
    return [(f"{v['plate']}, {v['model']}", v["id"]) for v in api.get("/vehicles")]


class VehiclesPage(TablePage):
    title, subtitle = "Véhicules", "Camions, pick-up, jeeps, fourgons et berlines"
    endpoint, add_label, edit_label = "/vehicles", "Ajouter un véhicule", "Modifier le véhicule"
    columns = (("plate", "Immatriculation"), ("model", "Marque et modèle"), ("vtype", "Type"),
               ("year", "Année"), ("mileage", "Kilométrage"), ("status", "État"))
    fields = (("plate", "Immatriculation", "text", None), ("model", "Marque et modèle", "text", None),
              ("vtype", "Type", "combo", VTYPES), ("year", "Année", "int", (1990, 2035, 2022)),
              ("mileage", "Kilométrage", "int", (0, 2_000_000, 0)))
    edit_fields = fields + (("status", "État", "combo", VSTATUS),)
