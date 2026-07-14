# Système de Gestion Clinique Médicale (UNH - L3 Génie Logiciel)

##  Présentation du Projet
Ce projet a été développé dans le cadre de l'examen final du cours de **Programmation Orientée Objet en Python** dispensé par le **Prof. Patrick Mukala** (Session de Juillet 2026). 

Il s'agit d'une solution logicielle complète et robuste dédiée à la gestion des opérations d'une clinique médicale. L'application intègre :
- La gestion des profils du personnel (dont les médecins spécialistes) et des patients.
- Un module de planification des rendez-vous.
- Le suivi des dossiers médicaux (historique des prescriptions et ordonnances).
- Un système d'émission et de suivi de la facturation comptable.

---

##  Architecture Technique & Principes POO Appliqués
L'application implémente de manière rigoureuse les exigences académiques suivantes :
1. **Abstraction & Encapsulation :** Utilisation d'une classe abstraite `Personne` (ABC) avec attributs privés et contrôle d'accès strict via des décorateurs `@property` (Getters/Setters).
2. **Héritage sur 3 Niveaux :** `Personne` (Niveau 1) ➔ `Personnel` (Niveau 2) ➔ `Medecin` (Niveau 3).
3. **Polymorphisme & Duck Typing :** Traitement unifié des entités métiers lors de l'affichage dynamique des journaux d'activité.
4. **Design Patterns :** 
   - **Singleton** (`CliniqueManager`) pour centraliser les structures de données en mémoire et coordonner la persistance.
   - **Factory** (`PersonneFactory`) pour instancier dynamiquement les objets sans couplage fort.
5. **Robustesse :** Hiérarchie d'exceptions personnalisées (`CliniqueError`, `InvalidDataError`, `StorageError`) interceptées par des blocs `try/except/else`.
6. **Persistance :** Sauvegarde automatique et transparente dans un fichier structuré `clinique_data_complete.json`.
7. **Interface Graphique (IHM) :** Interface fluide multi-vues structurée à l'aide de la bibliothèque standard `Tkinter`.

---

##  Instructions d'Installation et Configuration

### Prérequis
- Python 3.10 ou version ultérieure installé sur votre machine.
- Git (pour le clonage du dépôt).

### Procédure d'installation
1. **Cloner le dépôt GitHub :**
   ```bash
   git clone [https://github.com/becky47637/POO_L3_ProjetExamen.git]
   cd POO_L3_ProjetExamen