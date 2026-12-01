"""Pages réservées au Super Administrateur : validation des comptes et serveur."""
from .base import TablePage


class ValidationPage(TablePage):
    title, subtitle = "Validation des comptes", "Vérifiez l'identité de la personne avant d'activer son compte"
    endpoint = "/users"
    columns = (("full_name", "Nom"), ("username", "Identifiant"), ("role", "Rôle"), ("status", "Statut"), ("created_at", "Demande"))
    actions = (("Refuser", "x", "reject"), ("Valider", "check", "approve"))

    def approve(self, row):
        self.api.post(f"/users/{row['id']}/decision", {"approve": True})

    def reject(self, row):
        self.api.post(f"/users/{row['id']}/decision", {"approve": False})


class ServerPage(TablePage):
    title = "Serveur et postes"
    endpoint = "/devices"
    columns = (("name", "Poste"), ("host", "Adresse IP"), ("port", "Port"), ("last_seen", "Dernière connexion"))
