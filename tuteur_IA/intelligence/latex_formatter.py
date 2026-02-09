# intelligence/latex_formatter.py
# Formatter automatique pour les expressions mathématiques en LaTeX

"""
Module pour formatter automatiquement les expressions mathématiques
en notation LaTeX pour un rendu professionnel.
"""

import re
from typing import Optional


# ═══════════════════════════════════════════════════════════════════════════
# FORMATAGE DES OPÉRATIONS SIMPLES
# ═══════════════════════════════════════════════════════════════════════════

def format_simple_operation(expression: str, result: str) -> str:
    """
    Formate une opération simple en LaTeX.
    Ex: "5 + 6" -> "$5 + 6 = 11$"
    """
    # Nettoyer et normaliser l'expression
    expr_clean = expression.replace("*", "\\times").replace("/", "\\div")
    
    return f"${expr_clean} = {result}$"


def format_fraction(numerator: str, denominator: str) -> str:
    """
    Formate une fraction en LaTeX.
    Ex: format_fraction("3", "4") -> "$\\frac{3}{4}$"
    """
    return f"$\\frac{{{numerator}}}{{{denominator}}}$"


def format_power(base: str, exponent: str) -> str:
    """
    Formate une puissance en LaTeX.
    Ex: format_power("x", "2") -> "$x^{2}$"
    """
    return f"${base}^{{{exponent}}}$"


def format_square_root(value: str) -> str:
    """
    Formate une racine carrée en LaTeX.
    Ex: format_square_root("25") -> "$\\sqrt{25}$"
    """
    return f"$\\sqrt{{{value}}}$"


# ═══════════════════════════════════════════════════════════════════════════
# FORMATAGE AUTOMATIQUE DE TEXTE
# ═══════════════════════════════════════════════════════════════════════════

def auto_format_math_expressions(text: str) -> str:
    """
    Détecte et formate automatiquement les expressions mathématiques
    dans un texte en notation LaTeX.
    
    Exemples:
    - "2 + 3 = 5" -> "$2 + 3 = 5$"
    - "1/2" -> "$\\frac{1}{2}$"
    - "x^2" -> "$x^{2}$"
    """
    # Éviter de formatter ce qui est déjà en LaTeX
    if '$' in text or '$$' in text:
        return text
    
    result = text
    
    # 1. Formatter les fractions simples (ex: 1/2, 3/4)
    result = re.sub(
        r'\b(\d+)/(\d+)\b',
        lambda m: f"$\\\\frac{{{m.group(1)}}}{{{m.group(2)}}}$",
        result
    )
    
    # 2. Formatter les équations simples (ex: 2 + 3 = 5)
    result = re.sub(
        r'(\d+\s*[\+\-\×\*÷/]\s*\d+\s*=\s*\d+)',
        lambda m: f"${m.group(1).replace('×', '\\\\times').replace('÷', '\\\\div')}$",
        result
    )
    
    # 3. Formatter les puissances (ex: x^2)
    result = re.sub(
        r'([a-zA-Z])(\^)(\d+)',
        lambda m: f"${m.group(1)}^{{{m.group(3)}}}$",
        result
    )
    
    return result


# ═══════════════════════════════════════════════════════════════════════════
# FORMATAGE DE RÉPONSES COMPLÈTES
# ═══════════════════════════════════════════════════════════════════════════

def format_calculation_response(
    expression: str,
    result: str,
    steps: Optional[list] = None,
    explanation: Optional[str] = None
) -> str:
    """
    Formate une réponse de calcul complète avec LaTeX.
    
    Args:
        expression: L'expression à calculer
        result: Le résultat
        steps: Liste des étapes de calcul (optionnel)
        explanation: Explication textuelle (optionnel)
    
    Returns:
        Réponse formatée en Markdown avec LaTeX
    """
    # Normaliser les opérateurs pour LaTeX
    expr_latex = expression.replace("*", "\\times").replace("/", "\\div")
    
    response = f"**Calcul :** ${expr_latex} = {result}$\n\n"
    
    if steps:
        response += "**Étapes :**\n"
        for i, step in enumerate(steps, 1):
            step_latex = step.replace("*", "\\times").replace("/", "\\div")
            response += f"{i}. ${step_latex}$\n"
        response += "\n"
    
    if explanation:
        response += f"{explanation}\n"
    
    return response


def format_equation_solution(
    equation: str,
    solution: str,
    steps: Optional[list] = None
) -> str:
    """
    Formate la solution d'une équation avec LaTeX.
    
    Args:
        equation: L'équation à résoudre
        solution: La solution
        steps: Étapes de résolution (optionnel)
    
    Returns:
        Solution formatée
    """
    response = f"**Équation :** ${equation}$\n\n"
    
    if steps:
        response += "**Résolution :**\n"
        for step in steps:
            response += f"- ${step}$\n"
        response += "\n"
    
    response += f"**Solution :** ${solution}$\n"
    
    return response


# ═══════════════════════════════════════════════════════════════════════════
# FORMULES MATHÉMATIQUES COURANTES
# ═══════════════════════════════════════════════════════════════════════════

COMMON_FORMULAS = {
    "identite_remarquable_1": r"$$(a + b)^2 = a^2 + 2ab + b^2$$",
    "identite_remarquable_2": r"$$(a - b)^2 = a^2 - 2ab + b^2$$",
    "identite_remarquable_3": r"$$(a + b)(a - b) = a^2 - b^2$$",
    "pythagore": r"$$a^2 + b^2 = c^2$$",
    "aires": {
        "carre": r"$$A = c^2$$",
        "rectangle": r"$$A = L \times l$$",
        "triangle": r"$$A = \frac{b \times h}{2}$$",
        "cercle": r"$$A = \pi r^2$$"
    },
    "perimetres": {
        "carre": r"$$P = 4c$$",
        "rectangle": r"$$P = 2(L + l)$$",
        "cercle": r"$$P = 2\pi r$$"
    }
}


def get_formula(name: str) -> Optional[str]:
    """Récupère une formule mathématique courante."""
    return COMMON_FORMULAS.get(name)
