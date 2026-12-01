from PySide6.QtCore import QDate
from PySide6.QtWidgets import (QCheckBox, QComboBox, QDateEdit, QDialog, QFormLayout, QHBoxLayout, QLineEdit,
                               QMessageBox, QSpinBox, QVBoxLayout)

from ..network.client import ApiClient, ApiError
from .widgets import button, label


class FormDialog(QDialog):
    """Formulaire générique. fields = (clé, libellé, type, extra) ; types : text, password, int, date, combo.

    initial : valeurs de départ {clé: valeur} (modification d'une ligne existante)."""

    def __init__(self, title, fields, api=None, parent=None, initial: dict | None = None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(440)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 24, 24, 24)
        lay.setSpacing(14)
        lay.addWidget(label(title, "h2"))
        form = QFormLayout()
        form.setSpacing(12)
        self.w = []
        for key, lab, kind, extra in fields:
            if kind in ("text", "password"):
                w = QLineEdit()
                if kind == "password":
                    w.setEchoMode(QLineEdit.Password)
            elif kind == "int":
                lo, hi, d = extra
                w = QSpinBox()
                w.setRange(lo, hi)
                w.setValue(d)
            elif kind == "date":
                w = QDateEdit(QDate.currentDate())
                w.setCalendarPopup(True)
                w.setDisplayFormat("dd/MM/yyyy")
            else:
                w = QComboBox()
                for text, value in (extra(api) if callable(extra) else extra):
                    w.addItem(text, value)
            if initial and initial.get(key) is not None:
                self._set(w, kind, initial[key])
            form.addRow(lab, w)
            self.w.append((key, w, kind))
        lay.addLayout(form)
        row = QHBoxLayout()
        row.addStretch()
        cancel, ok = button("Annuler", "ghost"), button("Enregistrer", "primary", "check")
        cancel.clicked.connect(self.reject)
        ok.clicked.connect(self.accept)
        row.addWidget(cancel)
        row.addWidget(ok)
        lay.addLayout(row)

    @staticmethod
    def _set(w, kind: str, value) -> None:
        if kind in ("text", "password"):
            w.setText(str(value))
        elif kind == "int":
            w.setValue(int(value))
        elif kind == "date":
            w.setDate(QDate.fromString(str(value)[:10], "yyyy-MM-dd"))
        elif (i := w.findData(value)) >= 0:
            w.setCurrentIndex(i)

    def accept(self):
        if any(k in ("text", "password") and not w.text().strip() for _, w, k in self.w):
            QMessageBox.warning(self, "Champs manquants", "Merci de remplir tous les champs.")
            return
        super().accept()

    def values(self) -> dict:
        out = {}
        for key, w, kind in self.w:
            if kind in ("text", "password"):
                out[key] = w.text().strip()
            elif kind == "int":
                out[key] = w.value()
            elif kind == "date":
                out[key] = w.date().toString("yyyy-MM-dd")
            else:
                out[key] = w.currentData()
        return out


class SuperAdminSetup(QDialog):
    """Premier lancement sans réseau : ce poste devient le Super Administrateur."""

    def __init__(self, settings):
        super().__init__()
        self.setWindowTitle("flot_v : configuration du poste principal")
        self.setMinimumWidth(460)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 24, 24, 24)
        lay.setSpacing(12)
        lay.addWidget(label("Poste principal (Super Administrateur)", "h2"))
        info = label("Aucun réseau local détecté : ce poste héberge la base de données et valide les comptes. "
                     "Il ne peut y avoir qu'un seul Super Administrateur.", "muted")
        info.setWordWrap(True)
        lay.addWidget(info)
        form = QFormLayout()
        self.name, self.user, self.pw, self.pw2 = QLineEdit(), QLineEdit(), QLineEdit(), QLineEdit()
        for w in (self.pw, self.pw2):
            w.setEchoMode(QLineEdit.Password)
        for lab, w in (("Nom complet", self.name), ("Identifiant", self.user), ("Mot de passe", self.pw), ("Confirmer", self.pw2)):
            form.addRow(lab, w)
        lay.addLayout(form)
        self.err = label("", "error")
        lay.addWidget(self.err)
        ok = button("Créer le compte Super Administrateur", "primary", "shield")
        ok.clicked.connect(self.create)
        lay.addWidget(ok)

    def create(self):
        if not (self.name.text().strip() and self.user.text().strip() and self.pw.text()):
            self.err.setText("Tous les champs sont obligatoires.")
        elif self.pw.text() != self.pw2.text():
            self.err.setText("Les mots de passe ne correspondent pas.")
        else:
            try:
                from ..server.bootstrap import create_super_admin
                create_super_admin(self.user.text().strip(), self.name.text().strip(), self.pw.text())
            except Exception as e:  # base injoignable, Super Administrateur déjà présent...
                self.err.setText(f"Impossible de créer le compte : {e}\nLa base est-elle démarrée ? (docker compose up -d)")
                return
            self.accept()


class ClientSetup(QDialog):
    """Premier lancement avec réseau : autorisation, puis adresse IP:port du Super Administrateur."""

    def __init__(self, settings):
        super().__init__()
        self.settings = settings
        self.setWindowTitle("flot_v : connexion au poste principal")
        self.setMinimumWidth(460)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 24, 24, 24)
        lay.setSpacing(12)
        lay.addWidget(label("Connexion au réseau local", "h2"))
        self.ok_net = QCheckBox("Autoriser flot_v à utiliser le réseau local")
        self.host = QLineEdit(settings.server_host)
        self.port = QSpinBox()
        self.port.setRange(1, 65535)
        self.port.setValue(settings.server_port)
        form = QFormLayout()
        form.addRow("Adresse IP du Super Administrateur", self.host)
        form.addRow("Port", self.port)
        lay.addWidget(self.ok_net)
        lay.addLayout(form)
        self.msg = label("", "muted")
        lay.addWidget(self.msg)
        row = QHBoxLayout()
        test, self.go = button("Tester la connexion", "ghost", "net"), button("Continuer", "primary", "check")
        test.clicked.connect(self.test)
        self.go.clicked.connect(self.finish)
        row.addWidget(test)
        row.addStretch()
        row.addWidget(self.go)
        lay.addLayout(row)

    def test(self) -> bool:
        try:
            ApiClient(self.host.text().strip(), self.port.value()).health()
            self.msg.setText("Serveur joignable.")
            return True
        except ApiError as e:
            self.msg.setText(str(e))
            return False

    def finish(self):
        if not self.ok_net.isChecked():
            self.msg.setText("L'accès au réseau local doit être autorisé pour continuer.")
        elif self.test():
            s = self.settings
            s.server_host, s.server_port, s.network_granted = self.host.text().strip(), self.port.value(), True
            self.accept()


class LoginDialog(QDialog):
    def __init__(self, api: ApiClient):
        super().__init__()
        self.api, self.user = api, None
        self.setWindowTitle("flot_v : connexion")
        self.setMinimumWidth(400)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 28, 28, 28)
        lay.setSpacing(12)
        lay.addWidget(label("Connexion", "h2"))
        self.u, self.p = QLineEdit(), QLineEdit()
        self.u.setPlaceholderText("Identifiant")
        self.p.setPlaceholderText("Mot de passe")
        self.p.setEchoMode(QLineEdit.Password)
        self.p.returnPressed.connect(self.submit)
        lay.addWidget(self.u)
        lay.addWidget(self.p)
        self.err = label("", "error")
        lay.addWidget(self.err)
        go = button("Se connecter", "primary")
        go.clicked.connect(self.submit)
        reg = button("Demander un compte", "ghost")
        reg.clicked.connect(self.register)
        lay.addWidget(go)
        lay.addWidget(reg)

    def submit(self):
        try:
            self.user = self.api.login(self.u.text().strip(), self.p.text())
            self.accept()
        except ApiError as e:
            self.err.setText(str(e))

    def register(self):
        d = FormDialog("Demander un compte", (("full_name", "Nom complet", "text", None),
                                              ("username", "Identifiant", "text", None),
                                              ("password", "Mot de passe", "password", None)), self.api, self)
        if d.exec():
            try:
                self.api.post("/auth/register", d.values())
                QMessageBox.information(self, "Demande envoyée", "Votre compte sera actif après validation par le Super Administrateur.")
            except ApiError as e:
                self.err.setText(str(e))
