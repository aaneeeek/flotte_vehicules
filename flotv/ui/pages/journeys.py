from .base import TablePage
from .vehicles import vehicle_choices


JSTATUS = [("Planifié", "PLANIFIE"), ("En cours", "EN_COURS"), ("Terminé", "TERMINE")]


class JourneysPage(TablePage):
    title, subtitle = "Trajets", "Trajets effectués et planifiés"
    endpoint, add_label, edit_label = "/journeys", "Enregistrer un trajet", "Modifier le trajet"
    columns = (("plate", "Véhicule"), ("origin", "Départ"), ("destination", "Arrivée"), ("depart_date", "Date"),
               ("distance_km", "Distance (km)"), ("status", "Statut"))
    fields = (("vehicle_id", "Véhicule", "combo", vehicle_choices), ("origin", "Départ", "text", None),
              ("destination", "Arrivée", "text", None), ("depart_date", "Date de départ", "date", None),
              ("distance_km", "Distance (km)", "int", (0, 5000, 0)))
    edit_fields = fields + (("status", "Statut", "combo", JSTATUS),)
