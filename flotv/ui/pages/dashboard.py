from PySide6.QtWidgets import QGridLayout, QMessageBox, QVBoxLayout, QWidget

from ...network.client import ApiError
from ..widgets import Kpi, label


class DashboardPage(QWidget):
    def __init__(self, api):
        super().__init__()
        self.api = api
        v = QVBoxLayout(self)
        v.setContentsMargins(32, 28, 32, 28)
        v.setSpacing(16)
        v.addWidget(label("Tableau de bord", "h1"))
        v.addWidget(label("Vue d'ensemble de la flotte", "muted"))
        self.grid = QGridLayout()
        self.grid.setSpacing(16)
        v.addLayout(self.grid)
        v.addStretch()

    def refresh(self):
        try:
            s = self.api.get("/stats")
        except ApiError as e:
            return QMessageBox.warning(self, "Erreur", str(e))
        while self.grid.count():
            self.grid.takeAt(0).widget().deleteLater()
        items = [("Véhicules", s["vehicles"]), ("En service", s["en_service"]), ("En maintenance", s["en_maintenance"]),
                 ("En panne", s["en_panne"]), ("Interventions à suivre", s["maintenance_open"]), ("Trajets", s["journeys"])]
        for i, (t, val) in enumerate(items):
            self.grid.addWidget(Kpi(t, val), i // 3, i % 3)
