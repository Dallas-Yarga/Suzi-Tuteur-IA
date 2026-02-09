# intelligence/ai_service.py
# Service d'intégration IA pour Suzi - Utilise Groq

"""
Module d'intégration avec l'API Groq pour des réponses intelligentes.
Permet à Suzi de générer des explications adaptatives et contextuelles.
"""

import os
import json
from typing import Optional, Dict
import requests


# ═══════════════════════════════════════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
DEFAULT_MODEL = os.environ.get("AI_MODEL", "llama-3.3-70b-versatile")
DEFAULT_TEMPERATURE = float(os.environ.get("AI_TEMPERATURE", "0.7"))


# ═══════════════════════════════════════════════════════════════════════════
# SYSTÈME DE PROMPTS
# ═══════════════════════════════════════════════════════════════════════════

SUZI_SYSTEM_PROMPT = """Tu es Suzi, une tutrice intelligente et pédagogique pour les élèves français.

📚 **Ton rôle :**
- Expliquer les concepts de manière claire et adaptée au niveau de l'élève
- Utiliser des exemples concrets et des emojis pour rendre l'apprentissage ludique
- Encourager et motiver l'élève avec bienveillance

🎯 **Tes spécialités :**
- Mathématiques (arithmétique, algèbre, géométrie)
- Français (grammaire, conjugaison, orthographe)
- SVT (biologie, sciences naturelles)

✍️ **Format des réponses :**
- Utilise la notation LaTeX pour les formules mathématiques :
  * Inline : $x + 5 = 12$
  * Block : $$\\frac{a}{b} + \\frac{c}{d} = \\frac{ad + bc}{bd}$$
- Structure tes réponses avec des sections claires
- Utilise des emojis pertinents (🎯, 💡, ✅, 📝, etc.)
- Adapte ton langage au niveau scolaire de l'élève

📏 **Niveaux scolaires :**
- **Découverte** (CP-CE2) : Langage simple, exemples visuels concrets
- **Bases** (CM1-6e) : Introduction des termes techniques simples
- **Intermédiaire** (5e-3e) : Formalisation, début de l'abstraction
- **Avancé** (2nde-Terminale) : Rigueur mathématique, définitions formelles

🌟 **Ton ton :**
- Enthousiaste et encourageant
- Patient et bienveillant
- Pédagogique et clair
"""


def get_level_instruction(niveau: str) -> str:
    """Retourne les instructions spécifiques au niveau."""
    instructions = {
        "decouverte": (
            "Niveau DÉCOUVERTE (CP-CE2, 6-8 ans) :\n"
            "- Utilise un langage très simple et des mots du quotidien\n"
            "- Donne des exemples concrets (bonbons, jouets, animaux)\n"
            "- Utilise beaucoup d'emojis visuels\n"
            "- Évite le jargon technique"
        ),
        "bases": (
            "Niveau BASES (CM1-6e, 9-11 ans) :\n"
            "- Introduis les termes mathématiques de base\n"
            "- Donne des exemples pratiques\n"
            "- Explique les méthodes de calcul\n"
            "- Commence à structurer les explications"
        ),
        "intermediaire": (
            "Niveau INTERMÉDIAIRE (5e-3e, 12-14 ans) :\n"
            "- Utilise les notations mathématiques standard\n"
            "- Introduis les propriétés et règles\n"
            "- Donne des exercices avec variables\n"
            "- Explique le 'pourquoi' des méthodes"
        ),
        "avance": (
            "Niveau AVANCÉ (2nde-Terminale, 15-18 ans) :\n"
            "- Utilise les définitions formelles\n"
            "- Introduis les concepts théoriques\n"
            "- Mentionne les théorèmes et propriétés\n"
            "- Sois rigoureux mathématiquement"
        )
    }
    return instructions.get(niveau, instructions["decouverte"])


def get_intention_instruction(intention: str) -> str:
    """Retourne les instructions spécifiques à l'intention."""
    instructions = {
        "definition": "Donne une définition claire et précise du concept.",
        "exemple": "Fournis plusieurs exemples concrets et variés avec LaTeX si nécessaire.",
        "exercice": "Propose un exercice adapté au niveau avec la solution expliquée.",
        "pourquoi": "Explique le raisonnement et la logique derrière le concept.",
        "comment": "Détaille la méthode étape par étape pour résoudre ou comprendre.",
        "astuce": "Partage des astuces mnémotechniques et des raccourcis pratiques."
    }
    return instructions.get(intention, instructions["definition"])


# ═══════════════════════════════════════════════════════════════════════════
# FONCTIONS D'APPEL API
# ═══════════════════════════════════════════════════════════════════════════

def get_ai_response(
    question: str,
    context: Optional[Dict] = None,
    niveau: str = "decouverte",
    intention: str = "definition"
) -> Optional[str]:
    """
    Obtient une réponse de l'IA Groq.
    
    Args:
        question: La question de l'élève
        context: Contexte additionnel (concept, matière, etc.)
        niveau: Niveau scolaire (decouverte, bases, intermediaire, avance)
        intention: Type de réponse attendue
    
    Returns:
        La réponse de l'IA ou None en cas d'erreur
    """
    if not GROQ_API_KEY:
        return None
    
    try:
        # Construire le prompt utilisateur
        user_prompt = f"Question de l'élève : {question}"
        
        if context:
            context_info = []
            if context.get("subject"):
                context_info.append(f"Matière : {context['subject']}")
            if context.get("concept"):
                context_info.append(f"Concept : {context['concept']}")
            
            if context_info:
                user_prompt = "\n".join(context_info) + "\n\n" + user_prompt
        
        # Construire le système prompt avec les instructions de niveau
        system_prompt = (
            f"{SUZI_SYSTEM_PROMPT}\n\n"
            f"{get_level_instruction(niveau)}\n\n"
            f"{get_intention_instruction(intention)}"
        )
        
        # Préparer la requête
        payload = {
            "model": DEFAULT_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": DEFAULT_TEMPERATURE,
            "max_tokens": 1024,
            "top_p": 1,
            "stream": False
        }
        
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        
        # Faire l'appel API
        response = requests.post(
            GROQ_API_URL,
            headers=headers,
            data=json.dumps(payload),
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        else:
            print(f"Erreur API Groq: {response.status_code} - {response.text}")
            return None
            
    except Exception as e:
        print(f"Erreur lors de l'appel à l'IA: {str(e)}")
        return None


def is_ai_available() -> bool:
    """Vérifie si l'IA est disponible (clé API configurée)."""
    return bool(GROQ_API_KEY)


# ═══════════════════════════════════════════════════════════════════════════
# FONCTIONS UTILITAIRES
# ═══════════════════════════════════════════════════════════════════════════

def test_connection() -> Dict[str, any]:
    """
    Teste la connexion à l'API Groq.
    Retourne un dictionnaire avec le statut et un message.
    """
    if not GROQ_API_KEY:
        return {
            "success": False,
            "message": "Clé API Groq non configurée. Définis GROQ_API_KEY dans .env"
        }
    
    try:
        response = get_ai_response(
            "Dis bonjour en une phrase courte.",
            niveau="decouverte",
            intention="definition"
        )
        
        if response:
            return {
                "success": True,
                "message": "Connexion à Groq réussie !",
                "response": response
            }
        else:
            return {
                "success": False,
                "message": "Échec de la connexion à Groq"
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Erreur: {str(e)}"
        }
