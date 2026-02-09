# intelligence/knowledge/__init__.py
# Module de base de connaissances multi-matières

from .maths import MATHS_CONCEPTS
from .francais import FRANCAIS_CONCEPTS
from .svt import SVT_CONCEPTS

# Regroupement de toutes les matières
KNOWLEDGE_BASE = {
    "maths": {
        "nom": "Mathématiques",
        "emoji": "🔢",
        "concepts": MATHS_CONCEPTS
    },
    "francais": {
        "nom": "Français",
        "emoji": "📖",
        "concepts": FRANCAIS_CONCEPTS
    },
    "svt": {
        "nom": "SVT",
        "emoji": "🌿",
        "concepts": SVT_CONCEPTS
    }
}

def get_all_subjects():
    """Retourne toutes les matières disponibles"""
    return {k: {"nom": v["nom"], "emoji": v["emoji"]} for k, v in KNOWLEDGE_BASE.items()}

def get_concept(subject: str, concept_name: str):
    """Récupère un concept d'une matière donnée"""
    subject_data = KNOWLEDGE_BASE.get(subject)
    if subject_data:
        return subject_data["concepts"].get(concept_name)
    return None

def search_concept(query: str):
    """Recherche un concept dans toutes les matières par mots-clés"""
    query_lower = query.lower()
    
    for subject_key, subject_data in KNOWLEDGE_BASE.items():
        for concept_name, concept_data in subject_data["concepts"].items():
            keywords = concept_data.get("keywords", [])
            if any(kw.lower() in query_lower for kw in keywords):
                return {
                    "subject": subject_key,
                    "subject_name": subject_data["nom"],
                    "concept_key": concept_name,
                    "concept": concept_data
                }
    return None
