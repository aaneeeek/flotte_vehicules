from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout

from . import icons, theme

STATUS = {
    "EN_SERVICE": (theme.OK, "En service"), "EN_MAINTENANCE": (theme.WARN, "En maintenance"), "EN_PANNE": (theme.DANGER, "En panne"),
    "PLANIFIEE": (theme.MUTED, "Planifiée"), "EN_COURS": (theme.PRIMARY, "En cours"), "TERMINEE": (theme.OK, "Terminée"),
    "PLANIFIE": (theme.MUTED, "Planifié"), "TERMINE": (theme.OK, "Terminé"),
    "EN_ATTENTE": (theme.WARN, "En attente"), "VALIDE": (theme.OK, "Validé"), "REFUSE": (theme.DANGER, "Refusé"),
    "SUPER_ADMIN": (theme.PRIMARY, "Super Administrateur"), "ADMIN": (theme.MUTED, "Administrateur"),
}


def button(text: str, kind: str = "primary", ic: str | None = None) -> QPushButton:
    b = QPushButton(text)
    b.setObjectName(kind)
    b.setCursor(Qt.PointingHandCursor)
    if ic:
        b.setIcon(icons.icon(ic, "#FFFFFF" if kind == "primary" else theme.DANGER if kind == "danger" else theme.PRIMARY))
    return b


def label(text: str, kind: str = "") -> QLabel:
    lb = QLabel(text)
    if kind:
        lb.setObjectName(kind)
    return lb


class Kpi(QFrame):
    def __init__(self, title: str, value):
        super().__init__()
        self.setObjectName("card")
        v = QVBoxLayout(self)
        v.setContentsMargins(20, 18, 20, 18)
        v.addWidget(label(title, "muted"))
        v.addWidget(label(str(value), "kpi"))
