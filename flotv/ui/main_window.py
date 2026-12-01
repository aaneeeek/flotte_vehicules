from PySide6.QtCore import QSize
from PySide6.QtWidgets import QButtonGroup, QFrame, QHBoxLayout, QMainWindow, QPushButton, QStackedWidget, QVBoxLayout, QWidget

from . import icons, theme
from .pages.accounts import ServerPage, ValidationPage
from .pages.dashboard import DashboardPage
from .pages.journeys import JourneysPage
from .pages.maintenance import MaintenancePage
from .pages.vehicles import VehiclesPage
from .widgets import button, label


class MainWindow(QMainWindow):
    def __init__(self, api, user: dict, settings):
        super().__init__()
        self.setWindowTitle(f"flot_v ({settings.device})")
        self.resize(1280, 800)
        su = user["role"] == "SUPER_ADMIN"
        pages = [("Tableau de bord", "grid", DashboardPage(api)), ("Véhicules", "car", VehiclesPage(api)),
                 ("Maintenance", "wrench", MaintenancePage(api)), ("Trajets", "route", JourneysPage(api))]
        if su:
            pages += [("Validation des comptes", "shield", ValidationPage(api)),
                      ("Serveur et postes", "server", ServerPage(api, f"Serveur : {settings.server_host}:{settings.server_port}"))]
        root = QWidget()
        h = QHBoxLayout(root)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(0)
        side = QFrame()
        side.setObjectName("sidebar")
        side.setFixedWidth(260)
        v = QVBoxLayout(side)
        v.setContentsMargins(16, 24, 16, 16)
        v.setSpacing(6)
        v.addWidget(label(f"flot<span style='color:{theme.PRIMARY}'>_v</span>", "logo"))
        badge = label(("Super Administrateur, " if su else "Administrateur, ") + user["full_name"], "badge")
        badge.setWordWrap(True)
        v.addWidget(badge)
        v.addSpacing(10)
        self.stack, self.group = QStackedWidget(), QButtonGroup(self)
        for i, (text, ic, page) in enumerate(pages):
            b = QPushButton(text)
            b.setObjectName("nav")
            b.setCheckable(True)
            b.setIcon(icons.icon(ic, theme.INK, 20, "#FFFFFF"))
            b.setIconSize(QSize(20, 20))
            self.group.addButton(b, i)
            v.addWidget(b)
            self.stack.addWidget(page)
        self.group.idClicked.connect(self.go)
        v.addStretch()
        v.addWidget(label(f"Appareil : {settings.device}", "muted"))
        out = button("Se déconnecter", "ghost", "logout")
        out.clicked.connect(self.close)
        v.addWidget(out)
        h.addWidget(side)
        h.addWidget(self.stack, 1)
        self.setCentralWidget(root)
        self.group.button(0).setChecked(True)
        self.go(0)

    def go(self, i: int):
        self.stack.setCurrentIndex(i)
        self.stack.widget(i).refresh()

    def notify(self, msg: str):
        self.statusBar().showMessage(msg, 8000)
