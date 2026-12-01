from PySide6.QtWidgets import (QAbstractItemView, QHBoxLayout, QHeaderView, QLineEdit, QMessageBox, QTableWidget,
                               QTableWidgetItem, QVBoxLayout, QWidget)
from PySide6.QtGui import QColor

from ...network.client import ApiError
from .. import icons, theme
from ..dialogs import FormDialog
from ..widgets import STATUS, button, label


class TablePage(QWidget):
    """Page liste : titre, recherche, tableau alimenté par l'API, ajout, modification, suppression
    et actions sur la ligne choisie. Sans `fields`, la page est en lecture seule."""
    title = subtitle = endpoint = add_label = edit_label = ""
    columns: tuple = ()      # (clé, libellé)
    fields: tuple = ()       # formulaire d'ajout (voir FormDialog)
    edit_fields: tuple = ()  # formulaire de modification (par défaut : le même que l'ajout)
    actions: tuple = ()      # (libellé, icône, nom de méthode)

    def __init__(self, api, subtitle: str | None = None):
        super().__init__()
        self.api, self.rows = api, []
        v = QVBoxLayout(self)
        v.setContentsMargins(32, 28, 32, 28)
        v.setSpacing(16)
        head = QHBoxLayout()
        t = QVBoxLayout()
        t.addWidget(label(self.title, "h1"))
        t.addWidget(label(subtitle or self.subtitle, "muted"))
        head.addLayout(t)
        head.addStretch()
        for text, ic, method in self.actions:
            b = button(text, "ghost", ic)
            b.clicked.connect(lambda _=False, m=method: self.run_action(m))
            head.addWidget(b)
        if self.fields:
            for text, kind, ic, method in (("Modifier", "ghost", "edit", self.edit), ("Supprimer", "danger", "trash", self.remove)):
                b = button(text, kind, ic)
                b.clicked.connect(lambda _=False, m=method: m())
                head.addWidget(b)
            b = button(self.add_label, "primary", "plus")
            b.clicked.connect(self.add)
            head.addWidget(b)
        v.addLayout(head)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Rechercher")
        self.search.addAction(icons.icon("search", theme.MUTED, 18), QLineEdit.LeadingPosition)
        self.search.setMaximumWidth(340)
        self.search.textChanged.connect(self.filter)
        v.addWidget(self.search)
        self.table = QTableWidget(0, len(self.columns))
        self.table.setHorizontalHeaderLabels([c[1] for c in self.columns])
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setShowGrid(False)
        if self.fields:
            self.table.doubleClicked.connect(lambda *_: self.edit())
        v.addWidget(self.table)

    def error(self, e):
        QMessageBox.warning(self, "Erreur", str(e))

    def refresh(self):
        try:
            self.rows = self.api.get(self.endpoint)
        except ApiError as e:
            return self.error(e)
        self.table.setRowCount(len(self.rows))
        for r, row in enumerate(self.rows):
            for c, (key, _) in enumerate(self.columns):
                val = row.get(key)
                color, text = STATUS.get(val, (None, "" if val is None else str(val)))
                it = QTableWidgetItem(text)
                if color:
                    it.setForeground(QColor(color))
                    f = it.font()
                    f.setBold(True)
                    it.setFont(f)
                self.table.setItem(r, c, it)
        self.filter(self.search.text())

    def filter(self, text: str):
        text = text.lower()
        for r in range(self.table.rowCount()):
            hay = " ".join(self.table.item(r, c).text() for c in range(self.table.columnCount())).lower()
            self.table.setRowHidden(r, text not in hay)

    def selected(self):
        r = self.table.currentRow()
        return self.rows[r] if 0 <= r < len(self.rows) else None

    def need_selection(self):
        QMessageBox.information(self, "Sélection", "Choisissez d'abord une ligne dans le tableau.")

    def add(self):
        try:
            d = FormDialog(self.add_label, self.fields, self.api, self)
            if d.exec():
                self.api.post(self.endpoint, d.values())
                self.refresh()
        except ApiError as e:
            self.error(e)

    def edit(self):
        row = self.selected()
        if not row:
            return self.need_selection()
        try:
            d = FormDialog(self.edit_label or "Modifier", self.edit_fields or self.fields, self.api, self, initial=row)
            if d.exec():
                self.api.put(f"{self.endpoint}/{row['id']}", d.values())
                self.refresh()
        except ApiError as e:
            self.error(e)

    def remove(self):
        row = self.selected()
        if not row:
            return self.need_selection()
        box = QMessageBox(QMessageBox.Question, "Supprimer", "Supprimer la ligne sélectionnée ?\nCette action est définitive.",
                          QMessageBox.Yes | QMessageBox.No, self)
        box.button(QMessageBox.Yes).setText("Supprimer")
        box.button(QMessageBox.No).setText("Annuler")
        box.setDefaultButton(QMessageBox.No)
        if box.exec() != QMessageBox.Yes:
            return
        try:
            self.api.delete(f"{self.endpoint}/{row['id']}")
            self.refresh()
        except ApiError as e:
            self.error(e)

    def run_action(self, method: str):
        row = self.selected()
        if not row:
            return self.need_selection()
        try:
            getattr(self, method)(row)
            self.refresh()
        except ApiError as e:
            self.error(e)
