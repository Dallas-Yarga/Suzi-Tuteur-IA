# intelligence/brain.py
# Cerveau intelligent de Suzi - Moteur de réponse adaptatif

"""
Suzi - Tuteur Intelligent Multi-Matières

Ce module gère l'intelligence de Suzi :
1. Détection du contexte (matière, concept, niveau, intention)
2. Génération de réponses adaptées au niveau de l'élève
3. Personnalisation du ton et du style pédagogique
4. Gestion des salutations et demandes générales
"""

import random
from .knowledge import search_concept, get_all_subjects, KNOWLEDGE_BASE
from .knowledge.base import NIVEAUX, CLASSE_TO_NIVEAU, RESPONSE_TYPES
from .calculator import try_calculate
from .ai_service import get_ai_response, is_ai_available
from .latex_formatter import auto_format_math_expressions


# ═══════════════════════════════════════════════════════════════════════════
# PERSONNALITÉ DE SUZI
# ═══════════════════════════════════════════════════════════════════════════

SUZI_GREETINGS = {
    "patterns": ["salut", "bonjour", "hello", "coucou", "hey", "bonsoir", "hi"],
    "responses": [
        "👋 Salut ! Je suis **Suzi**, ta tutrice intelligente !\n\n"
        "Je peux t'aider en **Maths**, **Français** et **SVT**.\n\n"
        "💡 Pose-moi une question comme :\n"
        "• « C'est quoi l'addition ? »\n"
        "• « Explique-moi le verbe »\n"
        "• « Comment fonctionne la respiration ? »",
        
        "🌟 Coucou ! Suzi à ton service !\n\n"
        "Je suis là pour t'aider à apprendre. Que veux-tu savoir ?\n\n"
        "📚 **Mes spécialités :**\n"
        "• 🔢 Mathématiques\n"
        "• 📖 Français\n"
        "• 🌿 SVT",
    ]
}

# Détection des demandes générales par matière
SUBJECT_PATTERNS = {
    "maths": {
        "patterns": ["apprendre les maths", "maths", "mathématiques", "mathematiques"],
        "emoji": "🔢",
        "nom": "Mathématiques"
    },
    "francais": {
        "patterns": ["apprendre le français", "français", "francais", "grammaire", "conjugaison", "orthographe"],
        "emoji": "📖",
        "nom": "Français"
    },
    "svt": {
        "patterns": ["apprendre la svt", "svt", "sciences", "biologie", "nature"],
        "emoji": "🌿",
        "nom": "SVT"
    }
}


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION SPÉCIALE (Salutations, demandes générales)
# ═══════════════════════════════════════════════════════════════════════════

def detect_greeting(question: str) -> bool:
    """Détecte si le message est une salutation."""
    question_lower = question.lower().strip()
    # Vérifie si c'est principalement une salutation (message court)
    words = question_lower.split()
    if len(words) <= 3:
        for pattern in SUZI_GREETINGS["patterns"]:
            if pattern in question_lower:
                return True
    return False


def detect_subject_request(question: str) -> dict | None:
    """
    Détecte si l'élève demande à apprendre une matière en général.
    Retourne les infos de la matière ou None.
    """
    question_lower = question.lower()
    
    # Phrases qui indiquent une demande générale
    general_phrases = ["je veux apprendre", "apprends-moi", "enseigne-moi", "aide-moi avec"]
    is_general_request = any(phrase in question_lower for phrase in general_phrases)
    
    for subject_key, subject_info in SUBJECT_PATTERNS.items():
        for pattern in subject_info["patterns"]:
            if pattern in question_lower:
                # Si c'est une demande générale OU le mot seul, retourner la matière
                if is_general_request or question_lower.strip() in subject_info["patterns"]:
                    return {
                        "key": subject_key,
                        "nom": subject_info["nom"],
                        "emoji": subject_info["emoji"]
                    }
    return None


def get_subject_menu(subject_key: str, subject_name: str, emoji: str) -> dict:
    """Génère un menu de concepts pour une matière."""
    concepts = KNOWLEDGE_BASE.get(subject_key, {}).get("concepts", {})
    
    concept_list = []
    for name, data in concepts.items():
        concept_list.append(f"• **{data.get('nom', name)}** : {data.get('levels', {}).get('decouverte', {}).get('definition', '')[:60]}...")
    
    response = (
        f"{emoji} **{subject_name}** - Voici ce que je peux t'enseigner :\n\n" +
        "\n".join(concept_list[:6]) +
        f"\n\n💡 Pose une question précise, par exemple :\n"
        f"• « C'est quoi l'addition ? »\n"
        f"• « Donne-moi un exercice de fractions »"
    )
    
    suggestions = [f"C'est quoi {data.get('nom', name).lower()} ?" 
                   for name, data in list(concepts.items())[:4]]
    
    return {
        "success": True,
        "reponse": response,
        "subject": subject_name,
        "concept": None,
        "niveau": None,
        "intention": "menu",
        "suggestions": suggestions
    }


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION D'INTENTION
# ═══════════════════════════════════════════════════════════════════════════

INTENTION_PATTERNS = {
    "definition": [
        "c'est quoi", "qu'est-ce que", "qu'est-ce qu'", "définition",
        "definition", "signifie", "veut dire", "ça veut dire", "c est quoi",
        "explique", "expliquer"
    ],
    "exemple": [
        "exemple", "exemples", "montre", "montrer", "illustre"
    ],
    "exercice": [
        "exercice", "exercices", "calcule", "calcul", "résous", "trouve",
        "combien fait", "quel est", "quelle est", "donne-moi un exercice",
        "entraîner", "pratiquer"
    ],
    "pourquoi": [
        "pourquoi", "raison", "cause", "comment ça se fait"
    ],
    "comment": [
        "comment faire", "comment on fait", "méthode", "étapes", "procédure", "façon de"
    ],
    "astuce": [
        "astuce", "conseil", "truc", "technique", "raccourci", "mémoriser"
    ]
}


def detect_intention(question: str) -> str:
    """Détecte l'intention de l'élève dans sa question."""
    question_lower = question.lower()
    
    for intention, patterns in INTENTION_PATTERNS.items():
        if any(pattern in question_lower for pattern in patterns):
            return intention
    
    return "definition"


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION DU NIVEAU
# ═══════════════════════════════════════════════════════════════════════════

LEVEL_KEYWORDS = {
    "avance": [
        "théorème", "démontrer", "preuve", "axiome", "morphisme",
        "intégrale", "dérivée", "limite", "complexe", "vecteur", "matrice",
        "ensemble", "formel", "ℝ", "ℕ", "ℤ", "ℂ"
    ],
    "intermediaire": [
        "équation", "relatif", "négatif", "variable",
        "développer", "factoriser", "simplifier", "puissance", "racine",
        "subjonctif", "complément", "proposition"
    ],
    "bases": [
        "retenue", "colonne", "dizaine", "centaine", "poser", "opération",
        "terminaison", "pluriel", "singulier"
    ]
}


def detect_level_from_question(question: str) -> str:
    """Détecte le niveau d'abstraction."""
    question_lower = question.lower()
    
    for level, keywords in LEVEL_KEYWORDS.items():
        if any(kw in question_lower for kw in keywords):
            return level
    
    return "decouverte"


def detect_level_from_classe(classe: str) -> str:
    """Détermine le niveau à partir de la classe."""
    return CLASSE_TO_NIVEAU.get(classe, "decouverte")


# ═══════════════════════════════════════════════════════════════════════════
# GÉNÉRATION DE RÉPONSE
# ═══════════════════════════════════════════════════════════════════════════

def build_response(concept_data: dict, level: str, intention: str, subject_name: str = None) -> str:
    """Construit une réponse adaptée au niveau et à l'intention (pour fallback)."""
    # Utiliser les templates
    levels = concept_data.get("levels", {})
    level_data = levels.get(level, levels.get("decouverte", {}))
    
    response_content = level_data.get(intention)
    if not response_content:
        response_content = level_data.get("definition", "Je n'ai pas d'information sur ce sujet.")
    
    return auto_format_math_expressions(response_content)


def format_response(content: str, concept_name: str, subject_name: str) -> str:
    """Formate la réponse avec un en-tête contextuel."""
    header_parts = []
    if subject_name:
        header_parts.append(f"📚 **{subject_name}**")
    if concept_name:
        header_parts.append(f"📌 **{concept_name}**")
    
    header = " • ".join(header_parts) if header_parts else ""
    
    if header:
        return f"{header}\n\n{content}"
    return content


# ═══════════════════════════════════════════════════════════════════════════
# FONCTION PRINCIPALE - LE CERVEAU DE SUZI
# ═══════════════════════════════════════════════════════════════════════════

def suzi_repond(question: str, classe: str = None) -> dict:
    """
    Fonction principale du tuteur Suzi.
    Analyse la question et génère une réponse adaptée.
    """
    # 0. Vérifier si c'est une salutation
    if detect_greeting(question):
        return {
            "success": True,
            "reponse": random.choice(SUZI_GREETINGS["responses"]),
            "subject": None,
            "concept": None,
            "niveau": None,
            "intention": "greeting",
            "suggestions": [
                "C'est quoi l'addition ?",
                "Explique-moi le verbe",
                "Comment fonctionne la respiration ?"
            ]
        }
    
    # 0.5. Vérifier si c'est un calcul (ex: "5 + 6 = ?", "combien font 12 × 3")
    calc_result = try_calculate(question)
    if calc_result:
        return calc_result
    
    # 1. Vérifier si c'est une demande générale de matière
    subject_request = detect_subject_request(question)
    if subject_request:
        return get_subject_menu(
            subject_request["key"],
            subject_request["nom"],
            subject_request["emoji"]
        )
    
    # 2. Rechercher le concept dans la base de connaissances
    search_result = search_concept(question)
    
    if not search_result:
        subjects = get_all_subjects()
        subjects_list = [f"{v['emoji']} {v['nom']}" for v in subjects.values()]
        
        return {
            "success": False,
            "reponse": (
                "🤔 Je n'ai pas compris ta question.\n\n"
                "**Essaie de me demander :**\n"
                "• « C'est quoi l'addition ? »\n"
                "• « Explique-moi le verbe »\n"
                "• « Qu'est-ce que la cellule ? »\n\n"
                "**Matières disponibles :**\n" +
                "\n".join(f"• {s}" for s in subjects_list)
            ),
            "subject": None,
            "concept": None,
            "niveau": None,
            "intention": None,
            "suggestions": [
                "C'est quoi l'addition ?",
                "Explique-moi le verbe",
                "Qu'est-ce que la cellule ?"
            ]
        }
    
    # 3. Extraire les données du concept trouvé
    subject_key = search_result["subject"]
    subject_name = search_result["subject_name"]
    concept_data = search_result["concept"]
    concept_name = concept_data.get("nom", search_result["concept_key"])
    
    # 4. Détecter le niveau
    if classe:
        niveau = detect_level_from_classe(classe)
    else:
        niveau = detect_level_from_question(question)
    
    niveau_info = NIVEAUX.get(niveau, NIVEAUX["decouverte"])
    
    # 5. Détecter l'intention
    intention = detect_intention(question)
    
    # 6. Construire et formater la réponse
    content = build_response(concept_data, niveau, intention, subject_name)
    reponse = format_response(content, concept_name, subject_name)
    
    # 7. Générer des suggestions
    suggestions = generate_suggestions(concept_data, niveau)
    
    return {
        "success": True,
        "reponse": reponse,
        "subject": subject_name,
        "subject_key": subject_key,
        "concept": concept_name,
        "niveau": niveau_info.get("nom", niveau),
        "niveau_key": niveau,
        "intention": intention,
        "suggestions": suggestions
    }


def generate_suggestions(concept_data: dict, niveau: str) -> list:
    """Génère des suggestions de questions."""
    concept_name = concept_data.get("nom", "ce concept").lower()
    
    suggestions = [
        f"C'est quoi {concept_name} ?",
        f"Donne-moi un exemple de {concept_name}",
        f"Un exercice sur {concept_name}"
    ]
    
    if niveau in ["intermediaire", "avance"]:
        suggestions.append(f"Comment faire {concept_name} ?")
    
    return suggestions[:4]


# ═══════════════════════════════════════════════════════════════════════════
# FONCTIONS UTILITAIRES
# ═══════════════════════════════════════════════════════════════════════════

def get_available_subjects() -> dict:
    """Retourne les matières disponibles."""
    return get_all_subjects()


def get_niveau_info(niveau: str) -> dict:
    """Retourne les informations sur un niveau."""
    return NIVEAUX.get(niveau, NIVEAUX["decouverte"])


def get_classes_for_niveau(niveau: str) -> list:
    """Retourne les classes correspondant à un niveau."""
    niveau_data = NIVEAUX.get(niveau)
    if niveau_data:
        return niveau_data.get("classes", [])
    return []
