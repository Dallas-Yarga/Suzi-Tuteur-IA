# intelligence/knowledge/base.py
# Structure de base et niveaux pédagogiques

NIVEAUX = {
    "decouverte": {
        "nom": "Découverte",
        "classes": ["CP", "CE1", "CE2"],
        "age_range": "6-8 ans",
        "description": "Explications concrètes avec des objets du quotidien",
        "style": "Très simple, utilise des emojis et des comparaisons concrètes"
    },
    "bases": {
        "nom": "Bases",
        "classes": ["CM1", "CM2", "6e"],
        "age_range": "9-11 ans",
        "description": "Introduction des termes techniques simples",
        "style": "Vocabulaire technique de base, exemples concrets"
    },
    "intermediaire": {
        "nom": "Intermédiaire",
        "classes": ["5e", "4e", "3e"],
        "age_range": "12-14 ans",
        "description": "Formalisation des concepts et premières formules",
        "style": "Formules, propriétés, raisonnement logique"
    },
    "avance": {
        "nom": "Avancé",
        "classes": ["2nde", "1ere", "Terminale"],
        "age_range": "15-18 ans",
        "description": "Définitions formelles et propriétés mathématiques",
        "style": "Rigueur mathématique, démonstrations, notations formelles"
    }
}

CLASSE_TO_NIVEAU = {
    "CP": "decouverte", "CE1": "decouverte", "CE2": "decouverte",
    "CM1": "bases", "CM2": "bases", "6e": "bases",
    "5e": "intermediaire", "4e": "intermediaire", "3e": "intermediaire",
    "2nde": "avance", "1ere": "avance", "Terminale": "avance"
}

# Types de réponses que Suzi peut générer
RESPONSE_TYPES = {
    "definition": "Explication du concept",
    "exemple": "Exemple concret ou illustratif",
    "exercice": "Exercice pratique à résoudre",
    "astuce": "Conseil ou méthode de mémorisation",
    "pourquoi": "Explication du raisonnement",
    "comment": "Méthode étape par étape"
}
