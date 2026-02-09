# intelligence/knowledge/exercise_generators.py
"""
Générateurs d'exercices pour tous les niveaux scolaires
Permet l'apprentissage hors ligne avec des exercices pré-définis
"""

import random

# ============================================
# CE2 - CM1 - CM2 (Primaire avancé)
# ============================================

def get_ce2_math_exercise(category='multiplication'):
    """Exercices de maths CE2"""
    
    if category == 'multiplication':
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        correct = a * b
        options = generate_options(correct, range_val=10)
        return {
            'type': 'qcm',
            'question': f"Combien font {a} × {b} ?",
            'visual': f"{a} × {b} = ?",
            'options': options,
            'correct': correct,
            'explanation': f"{a} × {b} = {correct}"
        }
    
    elif category == 'division':
        b = random.randint(2, 9)
        correct = random.randint(2, 10)
        a = b * correct
        options = generate_options(correct, range_val=5)
        return {
            'type': 'qcm',
            'question': f"Combien font {a} ÷ {b} ?",
            'visual': f"{a} ÷ {b} = ?",
            'options': options,
            'correct': correct,
            'explanation': f"{a} ÷ {b} = {correct}"
        }
    
    elif category == 'probleme':
        scenarios = [
            ("Marie a {a} bonbons. Elle en donne {b} à son ami. Combien lui reste-t-il ?", 
             lambda a, b: a - b, "soustraction"),
            ("Tom a {a} billes. Il en gagne {b} de plus. Combien en a-t-il maintenant ?",
             lambda a, b: a + b, "addition"),
            ("Il y a {a} rangées de {b} chaises. Combien de chaises au total ?",
             lambda a, b: a * b, "multiplication"),
        ]
        scenario, operation, op_type = random.choice(scenarios)
        a = random.randint(5, 20)
        b = random.randint(2, min(a-1, 10)) if op_type == "soustraction" else random.randint(2, 8)
        correct = operation(a, b)
        
        return {
            'type': 'qcm',
            'question': scenario.format(a=a, b=b),
            'visual': '📝',
            'options': generate_options(correct, range_val=5),
            'correct': correct,
            'explanation': f"La réponse est {correct}"
        }


def get_cm_math_exercise(level='CM1', category='fractions'):
    """Exercices de maths CM1/CM2"""
    
    if category == 'fractions':
        denominators = [2, 4, 5, 10]
        denom = random.choice(denominators)
        num1 = random.randint(1, denom - 1)
        num2 = random.randint(1, denom - num1)
        correct = num1 + num2
        
        return {
            'type': 'qcm',
            'question': f"Combien font {num1}/{denom} + {num2}/{denom} ?",
            'visual': f"\\frac{{{num1}}}{{{denom}}} + \\frac{{{num2}}}{{{denom}}} = ?",
            'options': [f"{opt}/{denom}" for opt in generate_options(correct, range_val=3)],
            'correct': f"{correct}/{denom}",
            'explanation': f"{num1}/{denom} + {num2}/{denom} = {correct}/{denom}"
        }
    
    elif category == 'decimaux':
        a = round(random.uniform(1, 10), 1)
        b = round(random.uniform(1, 10), 1)
        correct = round(a + b, 1)
        options = [str(round(correct + random.uniform(-2, 2), 1)) for _ in range(3)]
        options.append(str(correct))
        random.shuffle(options)
        
        return {
            'type': 'qcm',
            'question': f"Combien font {a} + {b} ?",
            'visual': f"{a} + {b} = ?",
            'options': options,
            'correct': str(correct),
            'explanation': f"{a} + {b} = {correct}"
        }


# ============================================
# COLLEGE (6ème - 3ème)
# ============================================

def get_college_math_exercise(level='6eme', category='equations'):
    """Exercices de maths collège"""
    
    if category == 'equations' or category == 'algebra':
        # Équation simple: ax + b = c
        a = random.randint(2, 5)
        x_correct = random.randint(1, 10)
        b = random.randint(1, 10)
        c = a * x_correct + b
        
        return {
            'type': 'qcm',
            'question': f"Résoudre : {a}x + {b} = {c}",
            'visual': f"{a}x + {b} = {c}",
            'options': generate_options(x_correct, range_val=3),
            'correct': x_correct,
            'explanation': f"{a}x = {c} - {b} = {c-b}\nx = {c-b}/{a} = {x_correct}"
        }
    
    elif category == 'proportionnalite':
        # Tableau de proportionnalité
        coef = random.randint(2, 5)
        x1 = random.randint(2, 10)
        y1 = x1 * coef
        x2 = random.randint(2, 10)
        correct = x2 * coef
        
        return {
            'type': 'qcm',
            'question': f"Si {x1} correspond à {y1}, alors {x2} correspond à ?",
            'visual': f"{x1} → {y1}\n{x2} → ?",
            'options': generate_options(correct, range_val=10),
            'correct': correct,
            'explanation': f"Coefficient = {y1}/{x1} = {coef}\n{x2} × {coef} = {correct}"
        }
    
    elif category == 'geometrie':
        # Théorème de Pythagore pour 4ème-3ème
        pythagorean_triples = [(3,4,5), (5,12,13), (6,8,10), (8,15,17)]
        a, b, c = random.choice(pythagorean_triples)
        
        return {
            'type': 'qcm',
            'question': f"Dans un triangle rectangle, si les côtés de l'angle droit mesurent {a} cm et {b} cm, combien mesure l'hypoténuse ?",
            'visual': f"a² + b² = c²\n{a}² + {b}² = ?",
            'options': generate_options(c, range_val=3),
            'correct': c,
            'explanation': f"{a}² + {b}² = {a*a} + {b*b} = {a*a + b*b} = {c}²\nDonc c = {c} cm"
        }
    
    elif category == 'puissances':
        base = random.randint(2, 5)
        exp = random.randint(2, 4)
        correct = base ** exp
        
        return {
            'type': 'qcm',
            'question': f"Combien font {base}^{exp} ?",
            'visual': f"{base}^{exp} = ?",
            'options': generate_options(correct, range_val=20),
            'correct': correct,
            'explanation': f"{base}^{exp} = {'×'.join([str(base)]*exp)} = {correct}"
        }


# ============================================
# LYCEE (2nde - Terminale)
# ============================================

def get_lycee_math_exercise(level='2nde', category='fonctions'):
    """Exercices de maths lycée"""
    
    if category == 'fonctions':
        # Image d'une fonction affine
        a = random.randint(-3, 3)
        b = random.randint(-5, 5)
        x = random.randint(-5, 5)
        correct = a * x + b
        
        sign_b = '+' if b >= 0 else ''
        
        return {
            'type': 'qcm',
            'question': f"Soit f(x) = {a}x {sign_b}{b}. Calculer f({x}).",
            'visual': f"f(x) = {a}x {sign_b}{b}\nf({x}) = ?",
            'options': generate_options(correct, range_val=5),
            'correct': correct,
            'explanation': f"f({x}) = {a}×({x}) {sign_b}{b} = {a*x} {sign_b}{b} = {correct}"
        }
    
    elif category == 'derivees':
        # Dérivée d'un polynôme simple
        a = random.randint(1, 4)
        b = random.randint(-5, 5)
        # f(x) = ax² + bx
        # f'(x) = 2ax + b
        
        sign_b = '+' if b >= 0 else ''
        
        correct_a = 2 * a
        sign_b2 = '+' if b >= 0 else ''
        
        return {
            'type': 'qcm',
            'question': f"Calculer la dérivée de f(x) = {a}x² {sign_b}{b}x",
            'visual': f"f(x) = {a}x² {sign_b}{b}x\nf'(x) = ?",
            'options': [
                f"{correct_a}x {sign_b2}{b}",
                f"{a}x {sign_b2}{b}",
                f"{correct_a}x² {sign_b2}{b}",
                f"{2*a}x"
            ],
            'correct': f"{correct_a}x {sign_b2}{b}",
            'explanation': f"On dérive terme à terme:\n(ax²)' = 2ax\n(bx)' = b\nDonc f'(x) = {correct_a}x {sign_b2}{b}"
        }
    
    elif category == 'probabilites':
        # Probabilité simple
        total = random.randint(10, 20)
        favorable = random.randint(1, total - 1)
        
        return {
            'type': 'qcm',
            'question': f"Dans un sac de {total} billes, {favorable} sont rouges. Quelle est la probabilité de tirer une bille rouge ?",
            'visual': f"P = cas favorables / cas possibles",
            'options': [
                f"{favorable}/{total}",
                f"{total}/{favorable}",
                f"{favorable}/{total - favorable}",
                f"{total - favorable}/{total}"
            ],
            'correct': f"{favorable}/{total}",
            'explanation': f"P(rouge) = {favorable}/{total}"
        }
    
    elif category == 'suites':
        # Suite arithmétique
        u0 = random.randint(1, 10)
        r = random.randint(1, 5)
        n = random.randint(3, 7)
        correct = u0 + n * r
        
        return {
            'type': 'qcm',
            'question': f"Suite arithmétique (uₙ) avec u₀ = {u0} et raison r = {r}. Calculer u{n}.",
            'visual': f"uₙ = u₀ + n×r\nu{n} = ?",
            'options': generate_options(correct, range_val=5),
            'correct': correct,
            'explanation': f"u{n} = {u0} + {n}×{r} = {u0} + {n*r} = {correct}"
        }


# ============================================
# FRANÇAIS (tous niveaux)
# ============================================

def get_french_exercise(level='CE2', category='conjugaison'):
    """Exercices de français"""
    
    if category == 'conjugaison':
        verbs_data = {
            'CE2': [
                ('manger', 'je', 'présent', 'mange'),
                ('finir', 'tu', 'présent', 'finis'),
                ('avoir', 'nous', 'présent', 'avons'),
                ('être', 'ils', 'présent', 'sont'),
            ],
            'CM': [
                ('manger', 'je', 'imparfait', 'mangeais'),
                ('finir', 'nous', 'imparfait', 'finissions'),
                ('aller', 'je', 'futur', 'irai'),
                ('faire', 'ils', 'futur', 'feront'),
            ],
            'college': [
                ('vouloir', 'je', 'conditionnel', 'voudrais'),
                ('pouvoir', 'nous', 'subjonctif', 'puissions'),
                ('savoir', 'je', 'passé simple', 'sus'),
                ('voir', 'ils', 'passé simple', 'virent'),
            ],
            'lycee': [
                ('acquérir', 'je', 'passé simple', 'acquis'),
                ('mourir', 'il', 'subjonctif', 'meure'),
                ('s\'asseoir', 'nous', 'conditionnel', 'nous assiérions'),
            ]
        }
        
        level_key = 'CE2' if level in ['CE2'] else 'CM' if level in ['CM1', 'CM2'] else 'college' if level in ['6eme', '5eme', '4eme', '3eme'] else 'lycee'
        verbe, pronom, temps, correct = random.choice(verbs_data.get(level_key, verbs_data['CE2']))
        
        wrong_forms = [correct + 's', correct[:-1] + 'ent', correct + 'ons', correct.replace('ai', 'a')]
        options = [correct] + random.sample([w for w in wrong_forms if w != correct], min(3, len(wrong_forms)))
        random.shuffle(options)
        
        return {
            'type': 'qcm',
            'question': f"Conjugue '{verbe}' à la {pronom} personne au {temps}.",
            'visual': f"{verbe.upper()} ({temps})\n{pronom} ...",
            'options': options if len(options) == 4 else options + ['forme incorrecte'][:4-len(options)],
            'correct': correct,
            'explanation': f"{pronom} {correct}"
        }
    
    elif category == 'grammaire':
        questions = [
            {
                'question': "Dans 'Le chat noir dort', quel est le sujet ?",
                'options': ['Le chat noir', 'chat', 'dort', 'noir'],
                'correct': 'Le chat noir',
                'explanation': "Le groupe nominal sujet est 'Le chat noir'"
            },
            {
                'question': "Quel est le COD dans 'Marie mange une pomme' ?",
                'options': ['une pomme', 'Marie', 'mange', 'une'],
                'correct': 'une pomme',
                'explanation': "Marie mange QUOI ? → une pomme (COD)"
            },
            {
                'question': "Quelle est la nature de 'rapidement' ?",
                'options': ['Adverbe', 'Adjectif', 'Nom', 'Verbe'],
                'correct': 'Adverbe',
                'explanation': "Les mots en -ment sont généralement des adverbes"
            }
        ]
        return random.choice(questions)
    
    elif category == 'vocabulaire':
        synonyms = [
            ('beau', ['joli', 'magnifique', 'laid', 'grand'], 'joli'),
            ('content', ['heureux', 'triste', 'fatigué', 'rapide'], 'heureux'),
            ('rapide', ['vite', 'lent', 'grand', 'petit'], 'vite'),
        ]
        word, options, correct = random.choice(synonyms)
        random.shuffle(options)
        
        return {
            'type': 'qcm',
            'question': f"Quel est le synonyme de '{word}' ?",
            'visual': f"🔤 {word.upper()}",
            'options': options,
            'correct': correct,
            'explanation': f"'{correct}' est synonyme de '{word}'"
        }


# ============================================
# UTILITAIRES
# ============================================

def generate_options(correct, range_val=5, count=4):
    """Génère des options de réponse incluant la bonne réponse"""
    options = [correct]
    while len(options) < count:
        wrong = correct + random.randint(-range_val, range_val)
        if wrong != correct and wrong not in options and wrong > 0:
            options.append(wrong)
    random.shuffle(options)
    return options


def get_exercise_by_level_and_category(level, category):
    """Point d'entrée principal pour obtenir un exercice"""
    
    level = level.upper().replace(' ', '')
    
    # Primaire
    if level in ['CE2']:
        return get_ce2_math_exercise(category)
    elif level in ['CM1', 'CM2']:
        return get_cm_math_exercise(level, category)
    
    # Collège
    elif level in ['6EME', '6ÈME', '5EME', '5ÈME', '4EME', '4ÈME', '3EME', '3ÈME']:
        return get_college_math_exercise(level, category)
    
    # Lycée
    elif level in ['2NDE', 'SECONDE', '1ERE', '1ÈRE', 'PREMIERE', 'TLE', 'TERMINALE']:
        return get_lycee_math_exercise(level, category)
    
    # Français (tous niveaux)
    elif category in ['conjugaison', 'grammaire', 'vocabulaire']:
        return get_french_exercise(level, category)
    
    # Par défaut
    return get_ce2_math_exercise('multiplication')


# Liste des catégories disponibles par niveau
LEVEL_CATEGORIES = {
    'CE2': {
        'maths': ['multiplication', 'division', 'probleme'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    'CM1': {
        'maths': ['fractions', 'decimaux', 'probleme'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    'CM2': {
        'maths': ['fractions', 'decimaux', 'probleme'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '6eme': {
        'maths': ['equations', 'proportionnalite', 'geometrie'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '5eme': {
        'maths': ['equations', 'proportionnalite', 'geometrie'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '4eme': {
        'maths': ['equations', 'puissances', 'geometrie'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '3eme': {
        'maths': ['equations', 'puissances', 'geometrie'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '2nde': {
        'maths': ['fonctions', 'probabilites', 'equations'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    '1ere': {
        'maths': ['fonctions', 'derivees', 'probabilites'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    },
    'Tle': {
        'maths': ['derivees', 'suites', 'probabilites'],
        'francais': ['conjugaison', 'grammaire', 'vocabulaire']
    }
}
