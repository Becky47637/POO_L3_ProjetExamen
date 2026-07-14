

from abc import ABC, abstractmethod
import json
import os
import tkinter as tk
from tkinter import messagebox, ttk


# =====================================================================
# 1. EXCEPTIONS PERSONNALISÉES (Exigence 4.2)
# =====================================================================
class CliniqueError(Exception):
    """Exception de base pour toutes les anomalies de l'application clinique."""

    pass


class InvalidDataError(CliniqueError):
    """Levée lorsque les données fournies par l'utilisateur sont invalides."""

    pass


class StorageError(CliniqueError):
    """Levée lors d'un problème de lecture ou d'écriture des données."""

    pass


# =====================================================================
# 2. ABSTRACTION & HÉRITAGE SUR 3 NIVEAUX (Exigence 4.1)
# =====================================================================
class Personne(ABC):
    """Classe abstraite représentant une entité humaine au sein de la clinique.

    Sert de classe de base de Niveau 1 pour la hiérarchie.
    """

    def __init__(self, nom: str, email: str):
        """Initialise une nouvelle instance de Personne.

        Args:
            nom (str): Nom complet.
            email (str): Adresse email.
        """
        self._nom = nom
        self._email = email

    @property
    def nom(self) -> str:
        """str: Récupère le nom de la personne."""
        return self._nom

    @nom.setter
    def nom(self, valeur: str):
        """Définit le nom avec validation intégrée."""
        if not valeur.strip():
            raise InvalidDataError("Le nom ne peut pas être vide.")
        self._nom = valeur

    @property
    def email(self) -> str:
        """str: Récupère l'adresse email."""
        return self._email

    @email.setter
    def email(self, valeur: str):
        """Définit l'adresse email avec validation."""
        if "@" not in valeur:
            raise InvalidDataError("Adresse email invalide.")
        self._email = valeur

    @abstractmethod
    def obtenir_details(self) -> str:
        """Génère un résumé textuel des informations de la personne."""
        pass

    @abstractmethod
    def exporter_donnees(self) -> dict:
        """Convertit l'objet en dictionnaire pour la persistance JSON."""
        pass


# --- NIVEAU 2 DE L'HÉRITAGE ---
class Personnel(Personne):
    """Classe représentant un membre du personnel de la clinique.

    Hérite de Personne (Niveau 2 d'héritage).
    """

    def __init__(self, nom: str, email: str, matricule: str):
        """Initialise un membre du personnel."""
        super().__init__(nom, email)
        self._matricule = matricule

    @property
    def matricule(self) -> str:
        """str: Récupère le matricule de l'employé."""
        return self._matricule

    def obtenir_details(self) -> str:
        """Surcharge la méthode abstraite."""
        return f"Personnel [{self._matricule}] : {self._nom}"

    def exporter_donnees(self) -> dict:
        return {
            "type": "Personnel",
            "nom": self._nom,
            "email": self._email,
            "matricule": self._matricule,
        }


# --- NIVEAU 3 DE L'HÉRITAGE ---
class Medecin(Personnel):
    """Classe représentant un médecin spécialiste.

    Hérite de Personnel (Niveau 3 d'héritage).
    """

    def __init__(self, nom: str, email: str, matricule: str, specialite: str):
        """Initialise un médecin."""
        super().__init__(nom, email, matricule)
        self._specialite = specialite

    @property
    def specialite(self) -> str:
        """str: Récupère la spécialité médicale."""
        return self._specialite

    def obtenir_details(self) -> str:
        """Surcharge polymorphique avec Method Overriding et super()."""
        parent_details = super().obtenir_details()
        return f"{parent_details} - Spécialité : {self._specialite}"

    def exporter_donnees(self) -> dict:
        donnees = super().exporter_donnees()
        donnees.update({"type": "Medecin", "specialite": self._specialite})
        return donnees


# --- BRANCHE CLINIQUE DE NIVEAU 2 (PATIENT) ---
class Patient(Personne):
    """Classe représentant un patient suivi par la clinique.

    Hérite de Personne (Niveau 2 d'héritage).
    """

    def __init__(self, nom: str, email: str, dossier_id: str):
        """Initialise un profil patient avec dossier médical intégré."""
        super().__init__(nom, email)
        self._dossier_id = dossier_id
        self.prescriptions: list[str] = []

    @property
    def dossier_id(self) -> str:
        """str: Récupère l'ID du dossier médical."""
        return self._dossier_id

    def ajouter_prescription(self, prescription: str):
        """Ajoute une note ou ordonnance médicale au dossier du patient."""
        if not prescription.strip():
            raise InvalidDataError("La prescription ne peut pas être vide.")
        self.prescriptions.append(prescription)

    def obtenir_details(self) -> str:
        """Surcharge pour le patient."""
        rx_count = len(self.prescriptions)
        return f"Patient [ID: {self._dossier_id}] : {self._nom} ({rx_count} prescription(s))"

    def exporter_donnees(self) -> dict:
        return {
            "type": "Patient",
            "nom": self._nom,
            "email": self._email,
            "dossier_id": self._dossier_id,
            "prescriptions": self.prescriptions,
        }


# =====================================================================
# 3. CLASSES MÉTIERS : RENDEZ-VOUS & FACTURATION
# =====================================================================
class RendezVous:
    """Représente un rendez-vous médical planifié."""

    def __init__(self, patient_id: str, medecin_nom: str, date_heure: str):
        self.patient_id = patient_id
        self.medecin_nom = medecin_nom
        self.date_heure = date_heure

    def obtenir_details(self) -> str:
        """Permet l'usage du Duck Typing pour l'affichage."""
        return f"Rendez-vous : Patient ID [{self.patient_id}] avec {self.medecin_nom} le {self.date_heure}"

    def exporter(self) -> dict:
        """Convertit l'instance en dictionnaire pour JSON."""
        return {
            "patient_id": self.patient_id,
            "medecin_nom": self.medecin_nom,
            "date_heure": self.date_heure,
        }


class Facture:
    """Gère l'édition de factures pour les consultations."""

    def __init__(self, patient_id: str, montant: float, statut: str = "Impayée"):
        self.patient_id = patient_id
        self.montant = montant
        self.statut = statut

    def obtenir_details(self) -> str:
        """Permet l'usage du Duck Typing pour l'affichage."""
        return f"Facture : Patient ID [{self.patient_id}] - Montant : {self.montant} USD - Statut : {self.statut}"

    def exporter(self) -> dict:
        return {
            "patient_id": self.patient_id,
            "montant": self.montant,
            "statut": self.statut,
        }


# =====================================================================
# 4. DESIGN PATTERNS (Exigence 4.2)
# =====================================================================
class PersonneFactory:
    """Classe Fabrique (Pattern Factory) pour centraliser la création d'objets."""

    @staticmethod
    def creer_personne(type_pers: str, **kwargs) -> Personne:
        """Génère dynamiquement un objet dérivé de Personne."""
        try:
            if type_pers == "Patient":
                instance = Patient(
                    kwargs["nom"], kwargs["email"], kwargs["dossier_id"]
                )
                if "prescriptions" in kwargs:
                    instance.prescriptions = kwargs["prescriptions"]
                return instance
            elif type_pers == "Medecin":
                return Medecin(
                    kwargs["nom"],
                    kwargs["email"],
                    kwargs["matricule"],
                    kwargs["specialite"],
                )
            else:
                raise InvalidDataError(f"Type '{type_pers}' inconnu.")
        except KeyError as err:
            raise InvalidDataError(f"Attribut manquant pour la création : {err}")


class CliniqueManager:
    """Gestionnaire central de l'application (Pattern Singleton)."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialiser()
        return cls._instance

    def _initialiser(self):
        self.registre: list[Personne] = []
        self.rendez_vous: list[RendezVous] = []
        self.factures: list[Facture] = []
        self.fichier_sauvegarde = "clinique_data_complete.json"
        self.charger_donnees()

    def ajouter_personne(self, personne: Personne):
        """Ajoute une personne et sauvegarde."""
        self.registre.append(personne)
        self.sauvegarder_donnees()

    def ajouter_rdv(self, rdv: RendezVous):
        """Planifie un rendez-vous et sauvegarde."""
        self.rendez_vous.append(rdv)
        self.sauvegarder_donnees()

    def ajouter_facture(self, facture: Facture):
        """Émet une facture et sauvegarde."""
        self.factures.append(facture)
        self.sauvegarder_donnees()

    def sauvegarder_donnees(self):
        """Sauvegarde l'ensemble du système en JSON."""
        try:
            with open(self.fichier_sauvegarde, "w", encoding="utf-8") as f:
                payload = {
                    "personnes": [p.exporter_donnees() for p in self.registre],
                    "rdv": [r.exporter() for r in self.rendez_vous],
                    "factures": [fac.exporter() for fac in self.factures],
                }
                json.dump(payload, f, indent=4, ensure_ascii=False)
        except IOError as err:
            raise StorageError(f"Erreur d'écriture sur le disque : {err}")

    def charger_donnees(self):
        """Charge l'ensemble du système depuis le fichier JSON."""
        if not os.path.exists(self.fichier_sauvegarde):
            return

        try:
            with open(self.fichier_sauvegarde, "r", encoding="utf-8") as f:
                payload = json.load(f)

                # Reconstitution Personnes
                self.registre.clear()
                for item in payload.get("personnes", []):
                    type_pers = item.pop("type")
                    personne = PersonneFactory.creer_personne(
                        type_pers, **item
                    )
                    self.registre.append(personne)

                # Reconstitution Rendez-vous
                self.rendez_vous.clear()
                for item in payload.get("rdv", []):
                    self.rendez_vous.append(RendezVous(**item))

                # Reconstitution Factures
                self.factures.clear()
                for item in payload.get("factures", []):
                    self.factures.append(Facture(**item))
        except (json.JSONDecodeError, CliniqueError, IOError):
            pass


# =====================================================================
# 5. POLYMORPHISME & DUCK TYPING (Exigence 4.1)
# =====================================================================
def afficher_resume_entite(entite) -> str:
    """Démonstration de Duck Typing."""
    if hasattr(entite, "obtenir_details") and callable(
        entite.obtenir_details
    ):
        return entite.obtenir_details()
    return "Entité incompatible"


# =====================================================================
# 6. INTERFACE GRAPHIQUE IHM - 3 VUES COMPLÈTES (Exigence 4.2)
# =====================================================================
class CliniqueApp(tk.Tk):
    """Fenêtre racine et routeur d'IHM."""

    def __init__(self):
        super().__init__()
        self.title("UNH - Système Clinique Médicale Intégral")
        self.geometry("800x550")
        self.manager = CliniqueManager()

        self.conteneur = tk.Frame(self)
        self.conteneur.pack(fill="both", expand=True)

        self.vues = {}
        # Les 3 Écrans de l'application
        for VueClasse in (VueAccueil, VueSaisieDossier, VueConsultationDonnees):
            nom_vue = VueClasse.__name__
            vue = VueClasse(parent=self.conteneur, controleur=self)
            self.vues[nom_vue] = vue
            vue.grid(row=0, column=0, sticky="nsew")

        self.montrer_vue("VueAccueil")

    def montrer_vue(self, nom_vue: str):
        """Affiche l'écran demandé."""
        vue = self.vues[nom_vue]
        if hasattr(vue, "rafraichir"):
            vue.rafraichir()
        vue.tkraise()


class VueAccueil(tk.Frame):
    """Vue 1 : Menu principal unifié."""

    def __init__(self, parent: tk.Frame, controleur: CliniqueApp):
        super().__init__(parent)
        label = tk.Label(
            self,
            text="Direction Générale - Clinique Médicale",
            font=("Helvetica", 18, "bold"),
        )
        label.pack(pady=40)

        btn_action = ttk.Button(
            self,
            text="Saisie et Actes Médicaux (Patients, Ordonnances, RDV, Factures)",
            command=lambda: controleur.montrer_vue("VueSaisieDossier"),
        )
        btn_action.pack(pady=20, ipadx=10, ipady=8)

        btn_consult = ttk.Button(
            self,
            text="Consulter le Registre et Journal Central",
            command=lambda: controleur.montrer_vue("VueConsultationDonnees"),
        )
        btn_consult.pack(pady=20, ipadx=10, ipady=8)


class VueSaisieDossier(tk.Frame):
    """Vue 2 : Formulaire d'opérations et de saisies métiers."""

    def __init__(self, parent: tk.Frame, controleur: CliniqueApp):
        super().__init__(parent)
        self.controleur = controleur

        label = tk.Label(
            self, text="Terminal de Saisie Métier", font=("Helvetica", 14, "bold")
        )
        label.pack(pady=10)

        # Onglets internes pour diviser les formulaires proprement
        onglets = ttk.Notebook(self)
        onglets.pack(fill="both", expand=True, padx=15, pady=5)

        # ---- ONGLET PATIENT ----
        f_patient = ttk.Frame(onglets)
        onglets.add(f_patient, text="Nouveau Patient")
        tk.Label(f_patient, text="Nom :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.e_pnom = ttk.Entry(f_patient, width=25)
        self.e_pnom.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(f_patient, text="Email :").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.e_pemail = ttk.Entry(f_patient, width=25)
        self.e_pemail.grid(row=1, column=1, padx=5, pady=5)
        tk.Label(f_patient, text="ID Dossier :").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.e_pid = ttk.Entry(f_patient, width=25)
        self.e_pid.grid(row=2, column=1, padx=5, pady=5)
        ttk.Button(f_patient, text="Créer Patient", command=self.save_patient).grid(row=3, column=1, pady=10)

        # ---- ONGLET ORDINANCE ----
        f_rx = ttk.Frame(onglets)
        onglets.add(f_rx, text="Prescription Ordonnance")
        tk.Label(f_rx, text="ID Dossier Patient :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.e_rx_id = ttk.Entry(f_rx, width=25)
        self.e_rx_id.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(f_rx, text="Médicaments / Soins :").grid(row=1, column=0, padx=5, pady=5, sticky="nw")
        self.e_rx_txt = tk.Text(f_rx, width=30, height=4)
        self.e_rx_txt.grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(f_rx, text="Ajouter au Dossier", command=self.save_prescription).grid(row=2, column=1, pady=10)

        # ---- ONGLET RENDEZ-VOUS ----
        f_rdv = ttk.Frame(onglets)
        onglets.add(f_rdv, text="Planifier RDV")
        tk.Label(f_rdv, text="ID Dossier Patient :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.e_rdv_id = ttk.Entry(f_rdv, width=25)
        self.e_rdv_id.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(f_rdv, text="Médecin Traitant :").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.e_rdv_med = ttk.Entry(f_rdv, width=25)
        self.e_rdv_med.grid(row=1, column=1, padx=5, pady=5)
        tk.Label(f_rdv, text="Date & Heure :").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.e_rdv_date = ttk.Entry(f_rdv, width=25)
        self.e_rdv_date.insert(0, "12/07/2026 10:00")
        self.e_rdv_date.grid(row=2, column=1, padx=5, pady=5)
        ttk.Button(f_rdv, text="Fixer Rendez-vous", command=self.save_rdv).grid(row=3, column=1, pady=10)

        # ---- ONGLET FACTURATION ----
        f_facture = ttk.Frame(onglets)
        onglets.add(f_facture, text="Émettre Facture")
        tk.Label(f_facture, text="ID Dossier Patient :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.e_fac_id = ttk.Entry(f_facture, width=25)
        self.e_fac_id.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(f_facture, text="Montant (USD) :").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.e_fac_mtnt = ttk.Entry(f_facture, width=25)
        self.e_fac_mtnt.grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(f_facture, text="Générer la Facture", command=self.save_facture).grid(row=2, column=1, pady=10)

        ttk.Button(self, text="Retour à l'accueil", command=lambda: controleur.montrer_vue("VueAccueil")).pack(pady=10)

    # Handlers de Saisie avec Gestion Rigoureuse des Exceptions
    def save_patient(self):
        try:
            p = PersonneFactory.creer_personne("Patient", nom=self.e_pnom.get(), email=self.e_pemail.get(), dossier_id=self.e_pid.get())
            self.controleur.manager.ajouter_personne(p)
            messagebox.showinfo("Succès", "Patient enregistré.")
        except CliniqueError as err:
            messagebox.showerror("Erreur", str(err))

    def save_prescription(self):
        pid = self.e_rx_id.get()
        txt = self.e_rx_txt.get("1.0", tk.END).strip()
        patient = next((p for p in self.controleur.manager.registre if isinstance(p, Patient) and p.dossier_id == pid), None)
        if patient:
            try:
                patient.ajouter_prescription(txt)
                self.controleur.manager.generer_sauvegarde_directe = self.controleur.manager.sauvegarder_donnees()
                messagebox.showinfo("Succès", "Prescription ajoutée au dossier médical.")
            except CliniqueError as err:
                messagebox.showerror("Erreur", str(err))
        else:
            messagebox.showerror("Introuvable", "Aucun patient ne possède cet ID de dossier.")

    def save_rdv(self):
        rdv = RendezVous(self.e_rdv_id.get(), self.e_rdv_med.get(), self.e_rdv_date.get())
        self.controleur.manager.ajouter_rdv(rdv)
        messagebox.showinfo("Succès", "Rendez-vous planifié.")

    def save_facture(self):
        try:
            montant = float(self.e_fac_mtnt.get())
            fac = Facture(self.e_fac_id.get(), montant)
            self.controleur.manager.ajouter_facture(fac)
            messagebox.showinfo("Succès", "Facture émise avec succès.")
        except ValueError:
            messagebox.showerror("Erreur numérique", "Veuillez saisir un montant valide.")


class VueConsultationDonnees(tk.Frame):
    """Vue 3 : Journal et registre polymorphique global."""

    def __init__(self, parent: tk.Frame, controleur: CliniqueApp):
        super().__init__(parent)
        self.controleur = controleur

        label = tk.Label(
            self, text="Journal d'Activité et Registres", font=("Helvetica", 14, "bold")
        )
        label.pack(pady=10)

        self.zone_texte = tk.Text(self, width=85, height=18, state="disabled")
        self.zone_texte.pack(pady=5)

        ttk.Button(self, text="Retour à l'accueil", command=lambda: controleur.montrer_vue("VueAccueil")).pack(pady=10)

    def rafraichir(self):
        """Actualise l'affichage global en exploitant le Duck Typing."""
        self.zone_texte.config(state="normal")
        self.zone_texte.delete("1.0", tk.END)

        mgr = self.controleur.manager

        self.zone_texte.insert(tk.END, "--- REGISTRE DU PERSONNEL ET DES PATIENTS ---\n")
        for ind in mgr.registre:
            self.zone_texte.insert(tk.END, f"{afficher_resume_entite(ind)}\n")

        self.zone_texte.insert(tk.END, "\n--- PLANNING DES RENDEZ-VOUS MEDICAL ---\n")
        for r in mgr.rendez_vous:
            self.zone_texte.insert(tk.END, f"{afficher_resume_entite(r)}\n")

        self.zone_texte.insert(tk.END, "\n--- JOURNAL DES FACTURATIONS COMPTABLES ---\n")
        for f in mgr.factures:
            self.zone_texte.insert(tk.END, f"{afficher_resume_entite(f)}\n")

        self.zone_texte.config(state="disabled")


# =====================================================================
# 7. POINT D'ENTRÉE PRINCIPAL (Exigence 5)
# =====================================================================
if __name__ == "__main__":
    manager_sys = CliniqueManager()

    # Injection automatique du Dr. becky kabembo si le registre est vierge
    if not manager_sys.registre:
        try:
            medecin_chef = PersonneFactory.creer_personne(
                "Medecin",
                nom="Dr.becky kabembo",
                email="b.kabembo817@.med",
                matricule="MED-2026",
                specialite="cardiologie",
            )
            manager_sys.ajouter_personne(medecin_chef)
        except CliniqueError:
            pass

    # Lancement du système d'exploitation de la clinique
    application = CliniqueApp()
    application.mainloop()