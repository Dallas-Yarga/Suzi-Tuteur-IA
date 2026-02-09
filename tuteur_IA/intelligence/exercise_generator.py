# intelligence/exercise_generator.py
import random
from .models import Exercise, Subject, SchoolLevel

class ExerciseGenerator:
    """
    Générateur d'exercices dynamiques pour différentes matières et niveaux.
    """
    
    @staticmethod
    def generate(subject_name, level_name, count=5):
        """
        Génère une liste d'exercices pour une matière et un niveau donnés.
        """
        if "Math" in subject_name:
            return ExerciseGenerator.generate_math(level_name, count)
        elif "Français" in subject_name or "Francais" in subject_name:
            return ExerciseGenerator.generate_french(level_name, count)
        elif "Anglais" in subject_name:
            return ExerciseGenerator.generate_english(level_name, count)
        else:
            return []

    # ================= MATHÉMATIQUES =================
    @staticmethod
    def generate_math(level_name, count):
        exercises = []
        is_primary = level_name in ['CP1', 'CP2', 'CE1', 'CE2', 'CM1', 'CM2']
        is_college = level_name in ['6ème', '5ème', '4ème', '3ème']
        
        for _ in range(count):
            if is_primary:
                ex = ExerciseGenerator._math_primary(level_name)
            elif is_college:
                ex = ExerciseGenerator._math_college(level_name)
            else: # Lycée
                ex = ExerciseGenerator._math_lycee(level_name)
            
            if ex:
                exercises.append(ex)
        return exercises

    @staticmethod
    def _math_primary(level):
        op = random.choice(['+', '-', 'x'])
        if level in ['CP1', 'CP2']:
            a, b = random.randint(1, 10), random.randint(1, 10)
            op = '+'
        elif level in ['CE1', 'CE2']:
            a, b = random.randint(10, 50), random.randint(5, 20)
            op = random.choice(['+', '-'])
        else: # CM1, CM2
            a, b = random.randint(20, 100), random.randint(10, 50)
        
        question = f"Combien font {a} {op} {b} ?"
        if op == '+': ans = a + b
        elif op == '-': ans = a - b
        else: ans = a * b
        
        # Générer options pour QCM
        options = [str(ans), str(ans+random.randint(1,5)), str(ans-random.randint(1,5)), str(ans+10)]
        random.shuffle(options)
        
        return {
            'type': 'qcm',
            'question': question,
            'options': options,
            'correct_answer': str(ans),
            'explanation': f"Calcul : {a} {op} {b} = {ans}",
            'points': 5
        }

    @staticmethod
    def _math_college(level):
        topic = random.choice(['equation', 'fraction', 'puissance'])
        
        if topic == 'equation':
            x = random.randint(2, 12)
            a = random.randint(2, 10)
            b = random.randint(1, 20)
            res = a * x + b
            return {
                'type': 'short_answer',
                'question': f"Résous l'équation : {a}x + {b} = {res}",
                'correct_answer': str(x),
                'explanation': f"{a}x = {res} - {b} = {res-b} → x = {res-b}/{a} = {x}",
                'points': 10
            }
        elif topic == 'fraction':
            num = random.randint(1, 5)
            den = random.randint(2, 6)
            mult = random.randint(2, 5)
            return {
                'type': 'qcm',
                'question': f"Simplifie ou trouve l'équivalent : {num*mult}/{den*mult}",
                'options': [f"{num}/{den}", f"{num+1}/{den}", f"{num}/{den+1}", f"{num*2}/{den*2+1}"],
                'correct_answer': f"{num}/{den}",
                'explanation': f"On divise numérateur et dénominateur par {mult}.",
                'points': 10
            }
        return None

    @staticmethod
    def _math_lycee(level):
        # Discriminant simple pour 2nde/1ère
        x1 = random.randint(-5, 5)
        x2 = random.randint(-5, 5)
        # (x - x1)(x - x2) = x² - (x1+x2)x + x1x2
        b = -(x1 + x2)
        c = x1 * x2
        
        return {
            'type': 'short_answer',
            'question': f"Quelles sont les solutions de x² {'+' if b>=0 else ''}{b}x {'+' if c>=0 else ''}{c} = 0 ? (séparées par une virgule, ordre croissant)",
            'correct_answer': f"{min(x1,x2)},{max(x1,x2)}",
            'explanation': f"Discriminant ou factorisation : (x - {x1})(x - {x2}) = 0. Solutions : {x1} et {x2}.",
            'points': 15
        }

    # ================= FRANÇAIS =================
    @staticmethod
    def generate_french(level_name, count):
        exercises = []
        for _ in range(count):
            ex = ExerciseGenerator._french_grammar(level_name)
            if ex: exercises.append(ex)
        return exercises

    @staticmethod
    def _french_grammar(level):
        templates = [
            {
                "q": "Quel est le sujet dans : '{sujet} {verbe} {complement}' ?",
                "sujet": ["Le chat", "Mon ami", "La voiture", "L'enfant"],
                "verbe": ["mange", "regarde", "conduit", "dessine"],
                "complement": ["une pomme", "la télé", "vite", "un soleil"],
                "type": "qcm"
            },
            {
                "q": "Conjugue '{verbe}' au {temps} ({personne})",
                "verbe": ["chanter", "finir", "aller", "être"],
                "temps": ["présent", "futur"],
                "personne": ["je", "tu", "nous", "ils"],
                "reponses": {
                    "chanter_présent_je": "chante", "finir_présent_tu": "finis", 
                    "aller_futur_nous": "irons", "être_présent_ils": "sont"
                },
                "type": "short_answer"
            }
        ]
        
        t = random.choice(templates)
        
        if "sujet" in t:
            s, v, c = random.choice(t['sujet']), random.choice(t['verbe']), random.choice(t['complement'])
            question = t['q'].format(sujet=s, verbe=v, complement=c)
            return {
                'type': 'qcm',
                'question': question,
                'options': [s, v, c, "Aucun"],
                'correct_answer': s,
                'explanation': f"Le sujet est '{s}' car c'est lui qui fait l'action.",
                'points': 5
            }
        elif "reponses" in t:
            v, temps, pers = random.choice(list(t['reponses'].keys())).split('_')
            question = t['q'].format(verbe=v, temps=temps, personne=pers)
            ans = t['reponses'][f"{v}_{temps}_{pers}"]
            return {
                'type': 'short_answer',
                'question': question,
                'correct_answer': ans,
                'explanation': f"La conjugaison correcte est '{ans}'.",
                'points': 8
            }
        return None
    
    @staticmethod
    def generate_english(level_name, count):
        # Placeholder simple
        vocab = {"dog": "chien", "cat": "chat", "house": "maison", "red": "rouge"}
        word = random.choice(list(vocab.keys()))
        return {
            'type': 'short_answer',
            'question': f"Translate '{word}' to French.",
            'correct_answer': vocab[word],
            'explanation': f"'{word}' means '{vocab[word]}'.",
            'points': 5
        }
