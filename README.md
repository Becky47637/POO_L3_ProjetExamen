Dilan Clinique
1. Presentation generale
Dilan Clinique est une application de bureau developpee en Python dans le cadre de l'examen final du cours de Programmation Oriensee Objet (L3 Genie Logiciel, Universite Nouveaux Horizons).
Elle simule la gestion administrative et medicale d'une clinique fictive situee au quartier gambela, non loin de l'ecole cecile, a lubumbashi (Republique Democratique du Congo).
La clinique est dirigee par le Dr Rebecca Kabembo Kapana, medecin chef et proprietaire de l'application.
1.1 Probleme metier resolu
Le logiciel repond a un besoin reel de gestion clinique :
 Enregistrement du personnel soignant et des patients.
 Planification des rendez-vous avec detection des conflits de creneaux.
 Tenue des dossiers medicaux et prescriptions.
 Facturation des consultations.
1.2 Domaine et fonctionnalites
 Authentification du personnel soignant (medecins, infirmiers).
 Enregistrement et consultation des patients.
 Planification de rendez-vous avec verification de disponibilite.
 Ajout de prescriptions medicales a un dossier patient.
 Emission de factures liees a une consultation.
 Generation d'un recapitulatif complet d'un dossier medical.
2. Architecture du systeme
Le code est organise en packages Python independants, chacun responsable d'une seule couche de l'application :
 models/ : Classes metier (Utilisateur, PersonnelSoignant, Medecin, Infirmier, Patient, RendezVous, DossierMedical, Prescription, Facture).
 patterns/ : Implementation des Design Patterns (Factory et Observer).
 database/ : Persistance des donnees (Database Manager en Singleton avec SQLite).
 exceptions/ : Exceptions personnalisees du domaine metier.
 views/ : Interface graphique Tkinter (vues et controleur applicatif).
Le controleur fait le lien entre les vues, les modeles et la base de donnees (les vues ne communiquent jamais directement avec SQLite).
3. Concepts POO appliques
 Encapsulation : Attributs proteges ou prives, acces exclusif via des getters et setters qui valident les donnees (ex: verification des groupes sanguins, format d'email).
 Heritage : Hierarchie a trois niveaux (Utilisateur -> PersonnelSoignant -> Medecin / Infirmier).
 Polymorphisme : Surcharge des methodes selon le type d'objet et utilisation de duck typing pour la generation des resumes.
 Abstraction : Classe de base abstraite Utilisateur heritant de ABC.
4. Design Patterns utilises
 Singleton : Garantit une instance unique de connexion a la base de donnees (DatabaseManager).
 Factory : Centralise la creation des objets utilisateurs (UtilisateurFactory).
 Observer : Notifie automatiquement les changements de statut des rendez-vous sans coupler la logique metier.
5. Gestion des exceptions
Le module exceptions/ definit des erreurs metier specifiques heritant de DilanCliniqueError :
 PatientNonTrouveError
 CreneauIndisponibleError
 DonneeInvalideError
 AuthentificationError
 PersistanceError
6. Persistance des donnees
Les donnees sont stockees dans une base SQLite (dilan_clinique.db) structuree autour de 5 tables principales :
1. personnel (medecins et infirmiers)
2. patients (dossiers et coordonnees)
3. rendezvous (planification et statuts)
4. prescriptions (traitements associes)
5. factures (montants et suivis de paiement)
6. Interface graphique (Tkinter)
L'application s'articule autour de trois vues principales :
 Vue 1 : Ecran de connexion securise pour le personnel soignant.
 Vue 2 : Gestion des patients et planification des rendez-vous.
 Vue 3 : Consultation des dossiers medicaux, ajout de prescriptions, emission de factures et impression des recapitulatifs.
8. Conclusion et perspectives
Le projet respecte l'ensemble du cahier des charges en integrant les piliers de la POO, des design patterns adaptes, une gestion rigoureuse des erreurs et une interface graphique fonctionnelle.
Pistes d'amelioration futures :
 Ajout de statistiques de frequentation.
 Gestion des stocks pharmaceutiques.
 Module de rappel automatique des rendez-vous par SMS ou email.
Instructions d'Installation et Configuration

Prérequis

Python 3.10 ou version ultérieure installé sur votre machine.
Git (pour le clonage du dépôt).
Procédure d'installation

Cloner le dépôt GitHub :
git clone [https://github.com/becky47637/POO_L3_ProjetExamen.git]
cd POO_L3_ProjetExamen