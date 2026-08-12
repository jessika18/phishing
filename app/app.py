import streamlit as st
import joblib
import json
import pandas as pd
import numpy as np
import tempfile
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
FEATURES_PATH = BASE_DIR / "feature_names.json"
MODEL_PATHS = [BASE_DIR / "models" / "best_model.pkl", BASE_DIR / "models" / "model.pkl", BASE_DIR / "model.pkl"]
IMAGE_DIR = BASE_DIR / "images"

st.set_page_config(page_title="Phishing Detection", layout="wide")

st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
      html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
      .stApp { background: #0b1120; color: #e2e8f0; }
      .title-bar { padding: 32px 32px; border-radius: 28px; background: linear-gradient(135deg, #111827, #0f172a); box-shadow: 0 30px 90px rgba(15,23,42,0.45); margin-bottom: 28px; }
      .title-bar h1 { margin: 0; font-size: 36px; letter-spacing: -0.03em; color: #ffffff; }
      .title-bar p { margin: 14px 0 0; color: #94a3b8; font-size: 16px; max-width: 680px; }
      .card { background: #0f172a; border: 1px solid rgba(148,163,184,0.16); border-radius: 22px; padding: 24px; }
      .card-light { background: #111827; }
      .metric { border-radius: 18px; background: rgba(148,163,184,0.08); padding: 18px 22px; }
      .metric h3 { margin: 0; font-size: 13px; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.08em; }
      .metric p { margin: 10px 0 0; font-size: 22px; font-weight: 700; color: #fff; }
      .result-card { border-radius: 24px; padding: 32px; text-align: center; color: #fff; }
      .result-phish { background: linear-gradient(135deg, #dc2626, #f97316); }
      .result-legit { background: linear-gradient(135deg, #10b981, #22c55e); }
      .result-text { font-size: 34px; font-weight: 700; margin-bottom: 14px; }
      .confidence-text { color: #cbd5e1; margin-bottom: 12px; }
      .confidence-bar { height: 14px; border-radius: 999px; background: rgba(148,163,184,0.16); overflow: hidden; margin: 16px auto 0; max-width: 420px; }
      .confidence-fill { height: 100%; background: linear-gradient(90deg, #38bdf8, #8b5cf6); }
      .sidebar .stButton>button { border-radius: 14px; }
      .button-primary { background: #2563eb; color: white; border-radius: 16px; padding: 0.85rem 1.2rem; }
      .muted { color: #94a3b8; font-size: 13px; }
      .compact-label { color: #94a3b8; font-size: 13px; margin-bottom: 4px; }
      .stFileUploader { border-radius: 16px; }
    </style>
    """,
    unsafe_allow_html=True,
)


def safe_load_model(model_source):
    try:
        if isinstance(model_source, (str, Path)):
            return joblib.load(model_source)
        tmp = tempfile.NamedTemporaryFile(delete=False)
        tmp.write(model_source.getbuffer())
        tmp.flush()
        tmp.close()
        model = joblib.load(tmp.name)
        return model
    except Exception as err:
        st.error(f"Impossible de charger le modèle : {err}")
        return None


def render_result_card(prediction, confidence):
    status = "PHISHING" if prediction == 1 else "LÉGITIME"
    style = "result-phish" if prediction == 1 else "result-legit"
    confidence = float(confidence) if confidence is not None else 0.0
    st.markdown(
        f"<div class='result-card {style}'><div class='result-text'>{status}</div><div class='confidence-text'>Confiance estimée</div><div class='confidence-text'>{confidence:.2f}%</div><div class='confidence-bar'><div class='confidence-fill' style='width:{confidence:.2f}%;'></div></div></div>",
        unsafe_allow_html=True,
    )


def load_feature_names():
    try:
        with open(FEATURES_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as err:
        st.error(f"Impossible de charger feature_names.json : {err}")
        return []


FEATURE_NAMES = load_feature_names()

st.sidebar.title("Configuration")
page = st.sidebar.radio("Navigation", ["Accueil", "Prédiction", "Performances", "À propos"])
model_source = st.sidebar.radio("Source du modèle", ["Modèle packagé", "Téléverser un modèle (.pkl)"])
loaded_model = None

if model_source == "Modèle packagé":
    packaged_path = next((path for path in MODEL_PATHS if path.exists()), None)
    if packaged_path:
        st.sidebar.write(f"Modèle détecté : {packaged_path.name}")
        if st.sidebar.button("Charger le modèle packagé"):
            loaded_model = safe_load_model(packaged_path)
    else:
        st.sidebar.warning("Aucun modèle packagé trouvé dans models/.")
else:
    uploaded_model = st.sidebar.file_uploader("Téléverser model.pkl", type=["pkl", "joblib"])
    if uploaded_model is not None:
        if st.sidebar.button("Charger le modèle téléversé"):
            loaded_model = safe_load_model(uploaded_model)

if "model" not in st.session_state:
    st.session_state.model = None
if loaded_model is not None:
    st.session_state.model = loaded_model
if st.session_state.model is None:
    st.sidebar.error("Aucun modèle chargé. Téléversez un modèle .pkl valide ou placez-le dans models/.")

st.sidebar.markdown("---")
st.sidebar.markdown("### Structure du projet")
st.sidebar.markdown("- `models/` : placez votre `model.pkl`.  \n- `feature_names.json` : colonnes attendues.  \n- `images/` : visuels de performance.")

st.markdown("<div class='title-bar'><h1>Phishing Detection</h1><p>Interface Streamlit professionnelle pour charger un modèle, faire des prédictions réelles et visualiser des résultats.</p></div>", unsafe_allow_html=True)

if page == "Accueil":
    st.markdown("## Vue d'ensemble")
    st.markdown("<div class='card'><p class='muted'>Chargez un modèle pour activer la prédiction. Les champs sont générés automatiquement depuis `feature_names.json`.</p></div>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='metric'><h3>Modèle</h3><p>{st.session_state.model.__class__.__name__ if st.session_state.model else 'Aucun'}</p></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric'><h3>Colonnes</h3><p>{len(FEATURE_NAMES)}</p></div>", unsafe_allow_html=True)
    c3.markdown("<div class='metric'><h3>Statut</h3><p>Production</p></div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### Mode opératoire")
    st.write("Chargez un modèle, saisissez vos données ou importez un CSV, puis lancez la prédiction.")

elif page == "Prédiction":
    st.markdown("## Prédiction")
    if st.session_state.model is None:
        st.error("Chargez un modèle avant d'exécuter des prédictions.")
    else:
        st.markdown("<div class='card card-light'><p class='muted'>Utilisez la saisie individuelle pour tester une seule instance ou importez un CSV pour des prédictions en lot.</p></div>", unsafe_allow_html=True)
        values = {}
        binary_features = {"domain_in_ip", "server_client_domain", "tld_present_params", "email_in_url", "domain_spf", "tls_ssl_certificate", "url_google_index", "domain_google_index", "url_shortened"}
        with st.form("prediction_form"):
            st.markdown("### Saisie manuelle")
            cols = st.columns(2)
            for i, feature in enumerate(FEATURE_NAMES):
                col = cols[i % 2]
                if feature in binary_features:
                    values[feature] = col.selectbox(feature, options=[-1, 0, 1], key=f"select_{feature}")
                else:
                    values[feature] = col.number_input(feature, value=0.0, format="%.6f", key=f"num_{feature}")
            st.markdown("---")
            st.markdown("### Import CSV")
            uploaded_csv = st.file_uploader("Téléverser un CSV (colonnes attendues)", type=["csv"])
            submitted = st.form_submit_button("Exécuter la prédiction")

        if submitted:
            if uploaded_csv is not None:
                try:
                    batch_df = pd.read_csv(uploaded_csv)
                    predictions = st.session_state.model.predict(batch_df[FEATURE_NAMES])
                    result_df = batch_df.copy()
                    result_df["prediction"] = predictions
                    if hasattr(st.session_state.model, "predict_proba"):
                        result_df["confidence"] = st.session_state.model.predict_proba(batch_df[FEATURE_NAMES]).max(axis=1) * 100
                    st.success("Prédictions batch terminées.")
                    st.dataframe(result_df.head(20))
                except Exception as err:
                    st.error(f"Erreur de prédiction batch : {err}")
            else:
                try:
                    input_df = pd.DataFrame([[values[f] for f in FEATURE_NAMES]], columns=FEATURE_NAMES)
                    prediction = st.session_state.model.predict(input_df)[0]
                    confidence = 0.0
                    if hasattr(st.session_state.model, "predict_proba"):
                        confidence = st.session_state.model.predict_proba(input_df)[0].max() * 100
                    render_result_card(prediction, confidence)
                    history = st.session_state.get("history", [])
                    history.insert(0, {"timestamp": datetime.utcnow().isoformat(), "prediction": int(prediction), "confidence": float(confidence)})
                    st.session_state.history = history[:100]
                except Exception as err:
                    st.error(f"Erreur lors de la prédiction : {err}")

        if st.session_state.get("history"):
            st.markdown("---")
            st.subheader("Historique des prédictions")
            st.dataframe(pd.DataFrame(st.session_state.history))

elif page == "Performances":
    st.markdown("## Performances")
    st.markdown("<div class='card card-light'><p class='muted'>Placez vos visuels d'évaluation réels dans le dossier images/ pour visualiser la performance du modèle.</p></div>", unsafe_allow_html=True)
    image_files = sorted([p for p in IMAGE_DIR.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg"}])
    st.write("DEBUG IMAGE_DIR:", str(IMAGE_DIR))
    st.write("DEBUG FILES IN IMAGE_DIR:", [p.name for p in sorted(IMAGE_DIR.iterdir()) if p.is_file()])
    if image_files:
        for image_path in image_files:
            st.image(str(image_path), caption=image_path.name)
    else:
        st.markdown(f"<div class='card card-light'><p class='muted'>Aucun visuel de performance trouvé.</p><p class='muted'>Dossier recherché : {IMAGE_DIR}</p><p class='muted'>Fichiers détectés : {[p.name for p in IMAGE_DIR.iterdir() if p.is_file()]}</p></div>", unsafe_allow_html=True)

else:
    st.markdown("## À propos")
    st.write("Interface Streamlit prête pour production. Chargez un modèle `joblib`, alignez les colonnes et exécutez des prédictions avec des données réelles.")
