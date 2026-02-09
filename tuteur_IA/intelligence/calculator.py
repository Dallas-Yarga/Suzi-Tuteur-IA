# intelligence/calculator.py
# Module de calcul mathématique pour Suzi

"""
Calculatrice intelligente de Suzi
Détecte et résout les opérations mathématiques simples.
"""

import re
from typing import Optional, Tuple


# ═══════════════════════════════════════════════════════════════════════════
# PATTERNS DE DÉTECTION DE CALCUL
# ═══════════════════════════════════════════════════════════════════════════

CALCULATION_PATTERNS = [
    # "combien font 5 + 6"
    r"combien\s+(?:font?|fait)\s+(.+)",
    # "calcule 12 × 3"
    r"calcule?\s+(.+)",
    # "5 + 6 = ?"
    r"(\d+\s*[\+\-\×\*\/÷x]\s*\d+)\s*(?:=|\?|font?|fait)?",
    # "quel est le résultat de 8 - 3"
    r"(?:quel(?:le)?)\s+(?:est|sont)\s+(?:le\s+)?r[eé]sultat\s+(?:de\s+)?(.+)",
    # "8 moins 3"
    r"(\d+)\s+(plus|moins|fois|divis[eé](?:\s+par)?|multipli[eé](?:\s+par)?)\s+(\d+)",
]


def detect_calculation(question: str) -> Optional[str]:
    """
    Détecte si la question contient une demande de calcul.
    Retourne l'expression à calculer ou None.
    """
    question_lower = question.lower().strip()
    original = question.strip()
    
    # Pattern "combien font X" - capture tout ce qui suit
    combien_match = re.search(r"combien\s+(?:font?|fait)\s+(.+?)(?:\?|$)", question_lower)
    if combien_match:
        expr = combien_match.group(1).strip()
        return normalize_expression(expr)
    
    # Pattern "que font X" ou "que fait X"
    que_match = re.search(r"que\s+(?:font?|fait)\s+(.+?)(?:\?|$)", question_lower)
    if que_match:
        expr = que_match.group(1).strip()
        return normalize_expression(expr)
    
    # Pattern "calcule X"
    calcule_match = re.search(r"calcule?\s+(.+?)(?:\?|$)", question_lower)
    if calcule_match:
        expr = calcule_match.group(1).strip()
        return normalize_expression(expr)
    
    # Pattern "quel est le résultat de X"
    resultat_match = re.search(r"r[eé]sultat\s+(?:de\s+)?(.+?)(?:\?|$)", question_lower)
    if resultat_match:
        expr = resultat_match.group(1).strip()
        return normalize_expression(expr)
    
    # Pattern avec opérateurs en mots (simple: "5 plus 6")
    word_match = re.search(r"(\d+)\s+(plus|moins|fois|divis[eé](?:\s+par)?)\s+(\d+)", question_lower)
    if word_match:
        num1 = word_match.group(1)
        op_word = word_match.group(2)
        num2 = word_match.group(3)
        op_map = {"plus": "+", "moins": "-", "fois": "*", "divisé par": "/", "divise par": "/"}
        op = op_map.get(op_word, "+")
        return f"{num1} {op} {num2}"
    
    # Pattern expression mathématique complète (ex: "57 + 12 - 20 / 2")
    # Capture tous les nombres et opérateurs consécutifs
    full_expr_match = re.search(r"([\d\s+\-×*\/÷x\.]+[\d\s+\-×*\/÷x\.]*)", original)
    if full_expr_match:
        expr = full_expr_match.group(1).strip()
        normalized = normalize_expression(expr)
        # Vérifier que c'est une vraie expression (au moins un opérateur)
        if re.search(r'[\+\-\*\/]', normalized) and re.search(r'\d', normalized):
            # Nettoyer les espaces excessifs
            normalized = re.sub(r'\s+', ' ', normalized).strip()
            return normalized
    
    return None


def normalize_operator(op: str) -> str:
    """Normalise les opérateurs mathématiques."""
    op_map = {
        "×": "*",
        "x": "*",
        "÷": "/",
        "+": "+",
        "-": "-",
        "*": "*",
        "/": "/"
    }
    return op_map.get(op, op)


def normalize_expression(expr: str) -> str:
    """Normalise une expression mathématique."""
    expr = expr.replace("×", "*").replace("x", "*").replace("÷", "/")
    expr = expr.replace("plus", "+").replace("moins", "-")
    expr = expr.replace("fois", "*").replace("divisé par", "/")
    # Nettoyer les espaces multiples
    expr = re.sub(r'\s+', ' ', expr).strip()
    return expr


# ═══════════════════════════════════════════════════════════════════════════
# CALCUL
# ═══════════════════════════════════════════════════════════════════════════

def calculate(expression: str) -> Tuple[bool, str, Optional[float]]:
    """
    Calcule une expression mathématique simple.
    
    Returns:
        (success, message, result)
    """
    try:
        # Sécurité : n'accepter que les chiffres et opérateurs de base
        safe_expr = re.sub(r'[^\d+\-*/().\s]', '', expression)
        
        if not safe_expr or not re.search(r'\d', safe_expr):
            return False, "Je n'ai pas compris le calcul.", None
        
        # Vérifier que l'expression est valide
        if not re.match(r'^[\d+\-*/().\s]+$', safe_expr):
            return False, "Expression invalide.", None
        
        result = eval(safe_expr)
        
        # Formater le résultat
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        
        return True, str(result), result
        
    except ZeroDivisionError:
        return False, "Oups ! On ne peut pas diviser par zéro ! 🚫", None
    except Exception as e:
        return False, f"Je n'ai pas réussi à calculer cette expression.", None


def format_calculation_response(expression: str, result: str, operation_type: str = None) -> str:
    """
    Formate la réponse de calcul de manière pédagogique avec LaTeX.
    """
    # Détecter le type d'opération pour personnaliser la réponse
    if "+" in expression:
        op_name = "l'addition"
        emoji = "➕"
    elif "-" in expression:
        op_name = "la soustraction"
        emoji = "➖"
    elif "*" in expression:
        op_name = "la multiplication"
        emoji = "✖️"
    elif "/" in expression:
        op_name = "la division"
        emoji = "➗"
    else:
        op_name = "le calcul"
        emoji = "🔢"
    
    # Formatter l'expression en LaTeX
    expr_latex = expression.replace("*", "\\times").replace("/", "\\div")
    
    # Construire la réponse avec LaTeX
    response = (
        f"{emoji} **Calcul**\n\n"
        f"$${expr_latex} = {result}$$\n\n"
        f"✅ C'est {op_name} !"
    )
    
    return response


# ═══════════════════════════════════════════════════════════════════════════
# FONCTION PRINCIPALE
# ═══════════════════════════════════════════════════════════════════════════

def try_calculate(question: str) -> Optional[dict]:
    """
    Tente de détecter et résoudre un calcul dans la question.
    Retourne un dict de réponse ou None si ce n'est pas un calcul.
    """
    expression = detect_calculation(question)
    
    if not expression:
        return None
    
    success, result_str, result_value = calculate(expression)
    
    if not success:
        return {
            "success": False,
            "reponse": result_str,
            "subject": "Mathématiques",
            "concept": "Calcul",
            "niveau": "Découverte",
            "intention": "calcul",
            "suggestions": [
                "Combien font 7 + 8 ?",
                "Calcule 12 × 5",
                "15 - 6 = ?"
            ]
        }
    
    response = format_calculation_response(expression, result_str)
    
    return {
        "success": True,
        "reponse": response,
        "subject": "Mathématiques",
        "concept": "Calcul",
        "niveau": "Découverte",
        "intention": "calcul",
        "result": result_value,
        "expression": expression,
        "suggestions": [
            "Combien font 7 + 8 ?",
            "Calcule 12 × 5",
            "C'est quoi l'addition ?"
        ]
    }
