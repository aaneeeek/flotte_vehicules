"""Thème repris du modèle CourseHub : violet, fonds lavande, cartes blanches arrondies."""
from PySide6.QtWidgets import QApplication

PRIMARY, PRIMARY_DARK = "#6B3BE8", "#4D2BC2"
LAVENDER, TINT, LINE = "#F6F2FF", "#EEE8FF", "#E8E2FA"
INK, MUTED = "#14123A", "#6F6C90"
OK, WARN, DANGER = "#1FA971", "#D98A00", "#DC3C4A"

GRADIENT = f"qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 {PRIMARY},stop:1 {PRIMARY_DARK})"

QSS = f"""
* {{ font-family: 'Aptos Display','Segoe UI','Helvetica Neue',sans-serif; font-size: 14px; color: {INK}; }}
QMainWindow, QStackedWidget, QDialog {{ background: {LAVENDER}; }}
QDialog {{ background: white; }}
#sidebar {{ background: white; border-right: 1px solid {LINE}; }}
#logo {{ font-size: 26px; font-weight: 800; padding: 0 6px 4px 6px; }}
#badge {{ background: {TINT}; color: {PRIMARY_DARK}; border-radius: 8px; padding: 7px 10px; font-weight: 600; }}
QPushButton#nav {{ text-align: left; padding: 12px 14px; border: none; border-radius: 12px; background: transparent; }}
QPushButton#nav:hover {{ background: {TINT}; }}
QPushButton#nav:checked {{ background: {GRADIENT}; color: white; font-weight: 700; }}
QPushButton#primary {{ background: {GRADIENT}; color: white; border: none; border-radius: 12px; padding: 10px 20px; font-weight: 700; }}
QPushButton#primary:hover {{ background: {PRIMARY_DARK}; }}
QPushButton#primary:disabled {{ background: {LINE}; color: {MUTED}; }}
QPushButton#ghost {{ background: white; color: {PRIMARY}; border: 1.5px solid {PRIMARY}; border-radius: 12px; padding: 9px 18px; font-weight: 600; }}
QPushButton#ghost:hover {{ background: {TINT}; }}
QPushButton#danger {{ background: white; color: {DANGER}; border: 1.5px solid {DANGER}; border-radius: 12px; padding: 9px 18px; font-weight: 600; }}
QPushButton#danger:hover {{ background: #FDECEE; }}
QFrame#card {{ background: white; border: 1px solid {LINE}; border-radius: 16px; }}
QLabel {{ background: transparent; }}
QLabel#h1 {{ font-size: 28px; font-weight: 800; }}
QLabel#h2 {{ font-size: 20px; font-weight: 700; }}
QLabel#muted {{ color: {MUTED}; }}
QLabel#kpi {{ font-size: 34px; font-weight: 800; color: {PRIMARY}; }}
QLabel#error {{ color: {DANGER}; }}
QLineEdit, QComboBox, QDateEdit, QSpinBox {{ background: white; border: 1.5px solid {LINE}; border-radius: 10px; padding: 8px 12px; min-height: 22px; }}
QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus {{ border-color: {PRIMARY}; }}
QTableWidget {{ background: white; border: 1px solid {LINE}; border-radius: 16px; gridline-color: transparent; selection-background-color: {TINT}; selection-color: {INK}; outline: 0; }}
QTableWidget::item {{ padding: 6px 10px; border-bottom: 1px solid {LINE}; }}
QHeaderView::section {{ background: white; border: none; border-bottom: 2px solid {LINE}; padding: 10px; color: {MUTED}; font-weight: 600; }}
QStatusBar {{ background: white; border-top: 1px solid {LINE}; color: {MUTED}; }}
"""


def apply(app: QApplication) -> None:
    app.setStyleSheet(QSS)
