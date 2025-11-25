from datetime import datetime
import copy

class ValidationMixin:
    def valider(self):
        if not getattr(self, "titre", "").strip():
            raise ValueError("Titre invalide")

class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_version(self, description):
        self.historique.append((datetime.now(), description))

class JournalisationMixin:
    def log(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.valider()
        self.log("Création de la tâche")
        self.enregistrer_version(description)

    def mettre_a_jour(self, description):
        self.log("Mise à jour de la tâche")
        self.enregistrer_version(self.description)
        self.description = description
        self.valider()

    def afficher_historique(self):
        for date, desc in self.historique:
            print(date, "-", desc)
