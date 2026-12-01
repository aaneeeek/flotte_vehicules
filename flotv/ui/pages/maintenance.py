from .base import TablePage
from .vehicles import vehicle_choices


MSTATUS = [("Planifiée", "PLANIFIEE"), ("En cours", "EN_COURS"), ("Terminée", "TERMINEE")]


class MaintenancePage(TablePage):
    title, subtitle = "Maintenance", "Interventions planifiées, en cours et terminées"
    endpoint, add_label, edit_label = "/maintenance", "Planifier une maintenance", "Modifier la maintenance"
    columns = (("plate", "Véhicule"), ("kind", "Intervention"), ("planned_date", "Date prévue"), ("status", "Statut"))
    fields = (("vehicle_id", "Véhicule", "combo", vehicle_choices), ("kind", "Intervention", "text", None),
              ("planned_date", "Date prévue", "date", None))
    edit_fields = fields + (("status", "Statut", "combo", MSTATUS),)
    actions = (("Marquer terminée", "check", "finish"),)

    def finish(self, row):
        self.api.patch(f"/maintenance/{row['id']}/done")
