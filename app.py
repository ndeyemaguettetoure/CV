import streamlit as st

# Configuration de la page
st.set_page_config(page_title="CV - Ndeye Maguette Touré", page_icon="🌍", layout="wide")

# --- STYLE CSS PERSONNALISÉ ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stTitle {
        color: #1E3A5F;
        font-size: 42px !important;
        margin-bottom: -20px;
    }
    .stHeader {
        color: #2E4053;
        border-bottom: 2px solid #1E3A5F;
        padding-bottom: 5px;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER / CONTACT ---
st.title("Ndeye Maguette Touré")
st.subheader("Étudiante en 2ème année de Géomatique | Développeuse Python Junior")

col_info1, col_info2, col_info3 = st.columns([1, 1, 1])
with col_info1:
    st.write("📍 **Sénégal**")
with col_info2:
    st.write("📧 [ndeyemaguettetoure52@gmail.com](mailto:ndeyemaguettetoure52@gmail.com)")
with col_info3:
    st.write("💼 **Statut :** Recherche de Stage / Projets")

st.divider()

# --- SECTION PROFIL ---
st.header("👤 Profil Professionnel")
st.write("""
Étudiante en **deuxième année de Géomatique** particulièrement motivée par l'innovation numérique et la gestion 
intelligente du territoire. Je combine une solide base académique en analyse spatiale avec un apprentissage 
autodidacte rigoureux du langage **Python**. Ma curiosité d'esprit et ma volonté de progresser me poussent à 
rechercher des défis techniques où je peux allier cartographie et programmation. Dynamique et organisée, 
je suis prête à m'investir pleinement dans des projets concrets pour contribuer au développement territorial.
""")

st.divider()

# --- CORPS DU CV ---
left_column, right_column = st.columns([2, 1], gap="large")

with left_column:
    st.header("📚 Expériences & Stages")
    
    # Expérience Mairie
    st.write("**Stagiaire en Géomatique** | Mairie de Mbacké")
    st.caption("Novembre 2025")
    st.write("""
    - Appui technique à la gestion du territoire et de l'urbanisme.
    - Manipulation et mise à jour de bases de données spatiales.
    - Observation et analyse des enjeux fonciers locaux.
    """)

    st.header("🎓 Parcours Académique")
    st.write("**2024 - Présent :** 2ème année de Licence en Géomatique")
    st.write("**2024 :** Baccalauréat")
    st.write("**2020 :** Brevet de Fin d'Études Moyennes (BFEM)")

    st.header("✊ Engagement & Séminaires")
    st.write("**Participation aux Séminaires Féministes**")
    st.write("""
    - Sensibilisation aux droits des femmes et à l'égalité des chances.
    - Participation active aux débats et ateliers de plaidoyer.
    """)

with right_column:
    st.header("🛠 Compétences")
    st.write("**Outils Géospatiaux**")
    st.write("- QGIS / ArcGIS")
    st.write("- Collecte de données terrain")
    st.write("- Analyse spatiale")

    st.write("**Développement**")
    st.progress(65, text="Python")
    st.progress(75, text="Streamlit")
    
    st.header("🌍 Langues")
    st.write("- Français (Courant)")
    st.write("- Wolof (Maternel)")

# --- FOOTER ---
st.divider()
