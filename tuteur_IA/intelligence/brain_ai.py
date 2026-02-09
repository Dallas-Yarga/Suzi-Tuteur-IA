# intelligence/brain_ai.py
# Version AI-First du cerveau de Suzi

"""
Suzi - Tuteur Intelligent Mode AI-First
L'IA Groq gère toutes les questions, les règles sont en fallback.
"""

import random
from .knowledge import search_concept, get_all_subjects, KNOWLEDGE_BASE
from .knowledge.base import NIVEAUX, CLASSE_TO_NIVEAU
from .calculator import try_calculate
from .ai_service import get_ai_response, is_ai_available
from .latex_formatter import auto_format_math_expressions


def detect_level_from_classe(classe: str) -> str:
    """Détermine le niveau à partir de la classe."""
    return CLASSE_TO_NIVEAU.get(classe, "decouverte")


def suzi_repond_ai_first(question: str, classe: str = None) -> dict:
    """
    Version AI-First : L'IA gère tout si disponible.
    """
    
    if not is_ai_available():
        # Si pas d'IA, retour message d'erreur
        return {
            "success": False,
            "reponse": (
                "⚠️ Suzi a besoin d'une clé API Groq pour fonctionner.\n\n"
                "Configure ta clé dans le fichier `.env` puis redémarre le serveur.\n\n"
                "Obtiens une clé gratuite sur https://console.groq.com"
            ),
            "subject": None,
            "concept": None,
            "niveau": None,
            "intention": None,
            "suggestions": []
        }
    
    # Détecter le niveau
    if classe:
        niveau = detect_level_from_classe(classe)
    else:
        niveau = "decouverte"  # Par défaut
    
    niveau_info = NIVEAUX.get(niveau, NIVEAUX["decouverte"])
    
    # Détecter la matière/sujet de manière basique pour contexte
    subject_name = None
    concept_name = None
    
    # Recherche dans la base de connaissances pour enrichir le contexte
    search_result = search_concept(question)
    if search_result:
        subject_name = search_result["subject_name"]
        concept_name = search_result["concept"].get("nom", search_result["concept_key"])
    else:
        # Détecter la matière de manière générale
        q_lower = question.lower()
        if any(kw in q_lower for kw in ["add", "soustr", "multi", "divis", "calcul", "nombre", "équation", "fraction", "plus", "moins", "fois"]):
            subject_name = "Mathématiques"
        elif any(kw in q_lower for kw in ["verbe", "grammaire", "conjugai", "orthographe", "phrase", "mot"]):
            subject_name = "Français"
        elif any(kw in q_lower for kw in ["cellule", "respiration", "vivant", "plante", "animal", "corps"]):
            subject_name = "SVT"
    
    # Préparer le contexte pour l'IA
    context = {
        "subject": subject_name,
        "concept": concept_name
    }
    
    # Détecter l'intention
    intention = "definition"
    if "exemple" in question.lower():
        intention = "exemple"
    elif "exercice" in question.lower() or "entraîn" in question.lower():
        intention = "exercice"
    elif "pourquoi" in question.lower():
        intention = "pourquoi"
    elif "comment" in question.lower():
        intention = "comment"
    
    # Obtenir la réponse de l'IA
    ai_response = get_ai_response(question, context, niveau, intention)
    
    if not ai_response:
        return {
            "success": False,
            "reponse": "❌ Erreur de connexion à l'IA. Vérifie ta clé API Groq.",
            "subject": None,
            "concept": None,
            "niveau": None,
            "intention": None,
            "suggestions": []
        }
    
    # Formatter automatiquement les expressions mathématiques en LaTeX
    formatted_response = auto_format_math_expressions(ai_response)
    
    # Ajouter l'en-tête si on a un sujet/concept
    header_parts = []
    if subject_name:
        header_parts.append(f"📚 **{subject_name}**")
    if concept_name:
        header_parts.append(f"📌 **{concept_name}**")
    
    if header_parts:
        header = " • ".join(header_parts)
        formatted_response = f"{header}\n\n{formatted_response}"
    
    # Générer des suggestions contextuelles
    suggestions = [
        "Donne-moi un exemple",
        "Explique plus simplement",
        "Un exercice sur ce sujet",
        "Pourquoi ?"
    ]
    
    return {
        "success": True,
        "reponse": formatted_response,
        "subject": subject_name,
        "concept": concept_name,
        "niveau": niveau_info.get("nom", niveau),
        "niveau_key": niveau,
        "intention": intention,
        "suggestions": suggestions
    }
