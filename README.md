# Détection de Phishing — Interface Streamlit

Petit projet pour prototyper une interface web de détection de sites de phishing.

Prerequis
- Python 3.8+
- Installer les dépendances :

```bash
pip install -r requirements.txt
pip install streamlit
```

Lancer l'application

```bash
streamlit run app/app.py
```

Usage
- Le formulaire est généré automatiquement à partir de `feature_names.json`.
- Vous pouvez téléverser un modèle `.pkl` (joblib) via la barre latérale ou utiliser le modèle factice pour tester l'interface.
- Placez des visuels (matrice confusion, ROC) dans `images/` pour les afficher sur la page "Performances".

Intégration
- Convenez d'un *contrat d'interface* avec la personne qui entraîne le modèle : la liste exacte des colonnes, leurs types et l'ordre (le front-end utilise `feature_names.json`).
- Placez le modèle final dans `models/best_model.pkl` ou téléversez-le depuis la barre latérale.

Structure du dépôt

- `app/` — application Streamlit (`app/app.py`)
- `feature_names.json` — liste des colonnes attendues par l'interface
- `models/` — placez ici `model.pkl` (optionnel)
- `images/` — visuels de performance

Notes
- L'application utilise un modèle factice par défaut si aucun modèle valide n'est chargé — pratique pour le prototypage.
- Pour l'intégration finale, assurez-vous que le modèle entraîné accepte un DataFrame avec les colonnes dans le même ordre que `feature_names.json`.

