# intelligence/engine.py
# Moteur de réponse intelligent du tuteur mathématique

from .concepts import CONCEPTS, CLASSE_TO_NIVEAU, get_niveau_info


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION DU CONCEPT
# ═══════════════════════════════════════════════════════════════════════════

def detect_concept(question: str) -> str | None:
    """
    Détecte le concept mathématique abordé dans la question.
    Retourne le nom du concept ou None si non trouvé.
    """
    question_lower = question.lower()
    
    for concept_name, concept_data in CONCEPTS.items():
        for keyword in concept_data["keywords"]:
            if keyword.lower() in question_lower:
                return concept_name
    
    return None


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION DU NIVEAU
# ═══════════════════════════════════════════════════════════════════════════

def detect_level_from_question(question: str) -> str:
    """
    Détecte le niveau d'abstraction à partir de mots-clés dans la question.
    """
    question_lower = question.lower()
    
    # Détection explicite de classes
    for classe, niveau in CLASSE_TO_NIVEAU.items():
        if classe.lower() in question_lower:
            return niveau
    
    # Mots-clés avancés → niveau avancé
    advanced_keywords = [
        "axiome", "peano", "groupe", "anneau", "corps", "morphisme",
        "bijection", "ensemble", "formel", "démontre", "preuve",
        "théorème", "proposition", "complexe", "vecteur", "matrice",
        "suite", "limite", "dérivée", "intégrale", "ℝ", "ℕ", "ℤ"
    ]
    if any(kw in question_lower for kw in advanced_keywords):
        return "avance"
    
    # Mots-clés intermédiaires
    intermediate_keywords = [
        "relatif", "négatif", "fraction", "équation", "expression",
        "développer", "factoriser", "simplifier", "variable", "x",
        "algébrique", "puissance", "racine"
    ]
    if any(kw in question_lower for kw in intermediate_keywords):
        return "intermediaire"
    
    # Mots-clés niveau bases
    bases_keywords = [
        "retenue", "colonne", "dizaine", "centaine", "millier",
        "décimal", "virgule", "grand nombre"
    ]
    if any(kw in question_lower for kw in bases_keywords):
        return "bases"
    
    # Par défaut: découverte (le plus accessible)
    return "decouverte"


def detect_level_from_classe(classe: str) -> str:
    """
    Détermine le niveau à partir de la classe de l'élève.
    """
    return CLASSE_TO_NIVEAU.get(classe, "decouverte")


# ═══════════════════════════════════════════════════════════════════════════
# DÉTECTION DE L'INTENTION
# ═══════════════════════════════════════════════════════════════════════════

def detect_intention(question: str) -> str:
    """
    Détecte l'intention de l'élève dans sa question.
    Retourne: 'pourquoi', 'comment', 'definition', 'exercice', 'exemple', 'astuce', 'autre'
    """
    question_lower = question.lower()
    
    # Pourquoi
    if question_lower.startswith("pourquoi") or "pourquoi" in question_lower:
        return "pourquoi"
    
    # Comment
    if question_lower.startswith("comment") or "comment" in question_lower:
        return "comment"
    
    # Définition
    definition_keywords = [
        "c'est quoi", "qu'est-ce que", "qu'est-ce qu'", "définition",
        "definition", "signifie", "veut dire", "ça veut dire"
    ]
    if any(kw in question_lower for kw in definition_keywords):
        return "definition"
    
    # Exercice
    exercice_keywords = [
        "exercice", "calcule", "résous", "trouve", "combien fait",
        "quel est", "quelle est", "donne-moi un exercice"
    ]
    if any(kw in question_lower for kw in exercice_keywords):
        return "exercice"
    
    # Exemple
    if "exemple" in question_lower:
        return "exemple"
    
    # Astuce
    astuce_keywords = ["astuce", "conseil", "truc", "méthode", "technique"]
    if any(kw in question_lower for kw in astuce_keywords):
        return "astuce"
    
    return "autre"


# ═══════════════════════════════════════════════════════════════════════════
# GÉNÉRATION DE RÉPONSE
# ═══════════════════════════════════════════════════════════════════════════

def build_response(concept_data: dict, level: str, intention: str) -> str:
    """
    Construit une réponse adaptée au niveau et à l'intention.
    """
    level_data = concept_data["levels"].get(level, concept_data["levels"]["decouverte"])
    
    # Mapper l'intention vers la clé dans les données
    intention_mapping = {
        "definition": "definition",
        "exemple": "exemple",
        "exercice": "exercice",
        "astuce": "astuce",
        "pourquoi": "pourquoi",
        "comment": "comment",
        "autre": "definition"  # Par défaut, on donne la définition
    }
    
    key = intention_mapping.get(intention, "definition")
    
    # Récupérer le contenu correspondant
    if key in level_data:
        return level_data[key]
    
    # Fallback: retourner la définition
    return level_data.get("definition", "Je n'ai pas d'information sur ce sujet.")


def tuteur_repond(question: str, classe: str = None) -> dict:
    """
    Fonction principale du tuteur.
    Analyse la question et génère une réponse adaptée.
    
    Args:
        question: La question de l'élève
        classe: La classe de l'élève (optionnel)
    
    Returns:
        Un dictionnaire contenant:
        - success: bool
        - reponse: str (la réponse du tuteur)
        - concept: str (le concept détecté)
        - niveau: str (le niveau utilisé)
        - intention: str (l'intention détectée)
        - niveau_info: dict (informations sur le niveau)
    """
    # 1. Détecter le concept
    concept_name = detect_concept(question)
    
    if not concept_name:
        return {
            "success": False,
            "reponse": (
                "🤔 Je n'ai pas encore appris cette notion.\n\n"
                "Pour l'instant, je peux t'aider avec :\n"
                "• L'addition (+)\n\n"
                "Pose-moi une question sur ces sujets !"
            ),
            "concept": None,
            "niveau": None,
            "intention": None,
            "niveau_info": None
        }
    
    concept_data = CONCEPTS[concept_name]
    
    # 2. Détecter le niveau
    if classe:
        niveau = detect_level_from_classe(classe)
    else:
        niveau = detect_level_from_question(question)
    
    # 3. Détecter l'intention
    intention = detect_intention(question)
    
    # 4. Construire la réponse
    reponse = build_response(concept_data, niveau, intention)
    
    # 5. Ajouter le contexte du niveau
    niveau_info = get_niveau_info(niveau)
    
    return {
        "success": True,
        "reponse": reponse,
        "concept": concept_data.get("nom", concept_name),
        "niveau": niveau_info.get("nom", niveau),
        "intention": intention,
        "niveau_info": niveau_info
    }


# ═══════════════════════════════════════════════════════════════════════════
# ASSISTANT - SUGGESTIONS
# ═══════════════════════════════════════════════════════════════════════════

def get_suggestions(concept_name: str, niveau: str) -> list:
    """
    Retourne des suggestions de questions pour un concept et niveau donnés.
    """
    suggestions = {
        "addition": {
            "decouverte": [
                "C'est quoi l'addition ?",
                "Pourquoi 2 + 3 = 5 ?",
                "Donne-moi un exercice d'addition",
            ],
            "bases": [
                "Comment faire une addition à retenue ?",
                "Exemple d'addition avec des grands nombres",
                "Quelle est la définition de la somme ?",
            ],
            "intermediaire": [
                "Comment additionner des nombres négatifs ?",
                "Comment additionner des fractions ?",
                "Pourquoi (-3) + (+5) = 2 ?",
            ],
            "avance": [
                "Pourquoi (ℝ, +) est un groupe abélien ?",
                "Donne la définition axiomatique de l'addition",
                "Comment additionner des nombres complexes ?",
            ]
        }
    }
    
    return suggestions.get(concept_name, {}).get(niveau, [])
