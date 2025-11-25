from datetime import datetime
import json

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")

class Validable:
    def valider(self):
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")

class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False)

class Historisable:
    def __init__(self):
        self.historique = []

    def ajouter_historique(self, action):
        self.historique.append((datetime.now(), action))

class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre, contenu):
        Historisable.__init__(self)
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.ajouter_historique("Sauvegarde")
        print(f"Document '{self.titre}' sauvegardé.")

if __name__ == "__main__":
    doc = Document("Rapport", "Contenu important")
    doc.sauvegarder()
    print(doc.to_json())
