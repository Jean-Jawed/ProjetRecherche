import streamlit as st
import requests
import json
from datetime import datetime
import time

# Configuration de la page
st.set_page_config(
    page_title="Projet de Recherche - Générateur IA",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour l'esthétique
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sub-header {
        font-size: 1.5rem;
        color: #666;
        text-align: center;
        margin-bottom: 3rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
    .stTextArea > div > div > textarea {
        font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
    }
</style>
""", unsafe_allow_html=True)

# Configuration API DeepSeek
API_URL = "https://api.deepseek.com/v1/chat/completions"

def test_api_connection(api_key):
    """Test de la connexion à l'API DeepSeek"""
    try:
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": "Hello"}],
            "max_tokens": 10
        }
        
        response = requests.post(API_URL, headers=headers, json=data, timeout=15)
        return response.status_code == 200, response.status_code
    except Exception as e:
        return False, str(e)

def generate_research_project(job_offer, api_key):
    """Génération du projet de recherche via l'API DeepSeek"""
    prompt = f"""En tant qu'expert en recherche scientifique, analysez cette offre d'emploi et créez un projet de recherche innovant et pertinent.

OFFRE D'EMPLOI:
{job_offer}

Générez un projet de recherche structuré qui inclut:

1. **TITRE DU PROJET** (accrocheur et précis)

2. **CONTEXTE ET ENJEUX**
   - Problématique scientifique actuelle
   - Importance sociétale/économique
   - Lacunes dans la littérature

3. **OBJECTIFS**
   - Objectif principal (ambitieux mais réalisable)
   - Objectifs secondaires (2-3 objectifs spécifiques)

4. **APPROCHE MÉTHODOLOGIQUE**
   - Méthodes innovantes proposées
   - Technologies/outils à utiliser
   - Plan expérimental détaillé

5. **INNOVATION ET ORIGINALITÉ**
   - Aspects novateurs du projet
   - Avancées scientifiques attendues
   - Potentiel de brevetabilité

6. **IMPACT ATTENDU**
   - Retombées scientifiques
   - Applications pratiques
   - Bénéfices sociétaux

7. **COLLABORATION ET PARTENARIATS**
   - Équipes/laboratoires partenaires suggérés
   - Expertises complémentaires nécessaires

8. **PLANNING ET JALONS** (sur 3 ans)
   - Phases principales du projet
   - Livrables intermédiaires
   - Indicateurs de succès

9. **BUDGET ESTIMATIF**
   - Principales catégories de dépenses
   - Justification des coûts

Le projet doit être:
- Scientifiquement rigoureux et ambitieux
- Aligné avec les exigences de l'offre
- Innovant et différenciant
- Réalisable dans le contexte donné
- Susceptible d'obtenir des financements

Rédigez en français avec un style professionnel et engageant."""

    try:
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        data = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 4000,
            "temperature": 0.7,
            "top_p": 0.9
        }
        
        response = requests.post(API_URL, headers=headers, json=data, timeout=90)
        
        if response.status_code == 200:
            result = response.json()
            generated_text = result['choices'][0]['message']['content']
            return True, generated_text
        else:
            return False, f"Erreur API: {response.status_code} - {response.text}"
            
    except Exception as e:
        return False, f"Erreur lors de la génération: {str(e)}"

def format_research_project(text):
    """Formatage du projet de recherche"""
    timestamp = datetime.now().strftime("%d/%m/%Y à %H:%M")
    header = f"🔬 **PROJET DE RECHERCHE GÉNÉRÉ**\n\n📅 *Généré le {timestamp}*\n\n---\n\n"
    return header + text

# Interface principale
def main():
    # En-tête
    st.markdown('<h1 class="main-header">🔬 Générateur de Projets de Recherche</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Transformez vos offres d\'emploi en projets de recherche innovants grâce à l\'IA</p>', unsafe_allow_html=True)
    
    # Sidebar pour la configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Configuration API
        st.subheader("🔑 API DeepSeek")
        api_key = st.text_input(
            "Clé API DeepSeek",
            type="password",
            placeholder="sk-...",
            help="Obtenez votre clé sur le site DeepSeek"
        )
        
        # Test de connexion
        if api_key:
            if st.button("🧪 Tester la connexion API"):
                with st.spinner("Test en cours..."):
                    success, message = test_api_connection(api_key)
                    if success:
                        st.success("✅ Connexion réussie !")
                    else:
                        st.error(f"❌ Échec: {message}")
        
        st.divider()
        
        # Informations
        st.subheader("ℹ️ Informations")
        st.info("""
        **Comment utiliser :**
        1. Configurez votre clé API
        2. Collez l'offre d'emploi
        3. Cliquez sur Générer
        4. Téléchargez le résultat
        """)
        
        # Statistiques de session
        if 'generated_projects' not in st.session_state:
            st.session_state.generated_projects = 0
            
        st.metric("Projets générés", st.session_state.generated_projects)
    
    # Interface principale
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📋 Offre d'Emploi")
        
        job_offer = st.text_area(
            "Collez ici l'offre d'emploi de recherche",
            height=400,
            placeholder="""Exemple d'offre d'emploi :

Titre: Chercheur en Intelligence Artificielle
Domaine: Machine Learning, NLP
Compétences: Python, TensorFlow, PyTorch
Objectifs: Développer des algorithmes innovants
Méthodologies: Deep Learning, Reinforcement Learning
Budget: 200k€ sur 3 ans
...""",
            help="Plus l'offre est détaillée, plus le projet sera précis"
        )
        
        # Exemples prédéfinis
        st.subheader("💡 Exemples rapides")
        example_cols = st.columns(3)
        
        with example_cols[0]:
            if st.button("🤖 IA & Santé"):
                st.session_state.example_job = """Chercheur en Intelligence Artificielle pour la Santé
Domaine: IA médicale, diagnostic automatisé
Compétences: Deep Learning, Computer Vision, Python
Objectifs: Développer des outils de diagnostic précoce
Méthodologies: CNN, Transformers, Federated Learning
Partenaires: Hôpitaux, laboratoires pharmaceutiques"""
        
        with example_cols[1]:
            if st.button("🌍 Climat & Énergie"):
                st.session_state.example_job = """Scientifique en Énergies Renouvelables
Domaine: Transition énergétique, modélisation climatique
Compétences: Physique, Mathématiques appliquées, Simulation
Objectifs: Optimiser les réseaux électriques intelligents
Méthodologies: Modélisation numérique, IoT, Big Data
Budget: 300k€ sur 4 ans"""
        
        with example_cols[2]:
            if st.button("🧬 Biotechnologie"):
                st.session_state.example_job = """Chercheur en Biotechnologie Médicale
Domaine: Thérapie génique, CRISPR
Compétences: Biologie moléculaire, Bioinformatique
Objectifs: Développer de nouveaux traitements
Méthodologies: Édition génique, Culture cellulaire
Applications: Maladies rares, Cancer"""
        
        # Application des exemples
        if 'example_job' in st.session_state:
            job_offer = st.session_state.example_job
            del st.session_state.example_job
            st.rerun()
    
    with col2:
        st.header("🚀 Projet de Recherche Généré")
        
        if 'generated_project' not in st.session_state:
            st.session_state.generated_project = ""
        
        # Zone de résultat
        result_container = st.container()
        
        with result_container:
            if st.session_state.generated_project:
                st.markdown(st.session_state.generated_project)
                
                # Boutons d'action
                col_action1, col_action2, col_action3 = st.columns(3)
                
                with col_action1:
                    st.download_button(
                        label="💾 Télécharger",
                        data=st.session_state.generated_project,
                        file_name=f"projet_recherche_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                        mime="text/plain"
                    )
                
                with col_action2:
                    if st.button("📋 Copier"):
                        st.success("Copié ! (Ctrl+C pour copier manuellement)")
                
                with col_action3:
                    if st.button("🔄 Nouveau projet"):
                        st.session_state.generated_project = ""
                        st.rerun()
            else:
                st.info("🎯 Le projet de recherche apparaîtra ici après génération")
    
    # Bouton de génération principal
    st.divider()
    
    col_gen1, col_gen2, col_gen3 = st.columns([2, 1, 2])
    
    with col_gen2:
        generate_btn = st.button(
            "🚀 Générer le Projet",
            type="primary",
            use_container_width=True,
            disabled=not (api_key and job_offer.strip())
        )
    
    # Génération du projet
    if generate_btn:
        if not api_key:
            st.error("❌ Veuillez configurer votre clé API DeepSeek")
        elif not job_offer.strip():
            st.error("❌ Veuillez saisir une offre d'emploi")
        else:
            with st.spinner("🧠 Génération du projet en cours... Cela peut prendre 30-60 secondes"):
                progress_bar = st.progress(0)
                
                # Simulation de progression
                for i in range(20):
                    time.sleep(0.1)
                    progress_bar.progress(min(i * 5, 90))
                
                success, result = generate_research_project(job_offer, api_key)
                
                progress_bar.progress(100)
                
                if success:
                    formatted_result = format_research_project(result)
                    st.session_state.generated_project = formatted_result
                    st.session_state.generated_projects += 1
                    st.success("✅ Projet généré avec succès !")
                    st.rerun()
                else:
                    st.error(f"❌ Erreur lors de la génération: {result}")
                    
                progress_bar.empty()

# Footer
def show_footer():
    st.divider()
    st.markdown("""
    <div style='text-align: center; color: #666; margin-top: 2rem;'>
        <p>🔬 <strong>Générateur de Projets de Recherche</strong> | Propulsé par DeepSeek AI</p>
        <p>Transformez vos idées en projets scientifiques innovants</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
    show_footer()