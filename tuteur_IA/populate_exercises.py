# populate_exercises.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.models import Exercise, Subject, SchoolLevel

def populate():
    print("Populating exercises...")
    
    # Get CM2 level and Maths subject
    try:
        cm2 = SchoolLevel.objects.get(name='CM2')
        maths = Subject.objects.get(name='Mathématiques')
        francais = Subject.objects.get(name='Français')
    except (SchoolLevel.DoesNotExist, Subject.DoesNotExist) as e:
        print(f"Error: {e}. Run populate_curriculum.py first.")
        return
    
    # Math QCM exercises
    math_exercises = [
        {
            'type': 'qcm',
            'difficulty': 'easy',
            'question': "Combien font 12 + 8 ?",
            'options': ["18", "20", "22", "19"],
            'correct_answer': "20",
            'explanation': "12 + 8 = 20. On additionne les unités (2+8=10), puis on ajoute la dizaine.",
            'points': 5
        },
        {
            'type': 'qcm',
            'difficulty': 'medium',
            'question': "Quelle fraction est équivalente à 1/2 ?",
            'options': ["2/3", "3/6", "4/5", "1/3"],
            'correct_answer': "3/6",
            'explanation': "1/2 = 3/6 car 1×3 = 3 et 2×3 = 6",
            'points': 10
        },
        {
            'type': 'true_false',
            'difficulty': 'easy',
            'question': "Le carré a 4 côtés égaux.",
            'correct_answer': "vrai",
            'explanation': "Un carré est un quadrilatère avec 4 côtés de même longueur et 4 angles droits.",
            'points': 5
        },
        {
            'type': 'short_answer',
            'difficulty': 'medium',
            'question': "Quel est le résultat de 15 × 4 ?",
            'correct_answer': "60",
            'explanation': "15 × 4 = 60. On peut calculer 15×4 = (10×4) + (5×4) = 40 + 20 = 60",
            'points': 10
        },
        {
            'type': 'problem',
            'difficulty': 'hard',
            'question': "Un fermier a 48 poules. Il en vend 12. Combien lui en reste-t-il ?",
            'correct_answer': "36",
            'explanation': "48 - 12 = 36 poules restantes.",
            'points': 15
        }
    ]
    
    for data in math_exercises:
        ex, created = Exercise.objects.get_or_create(
            question=data['question'],
            subject=maths,
            level=cm2,
            defaults={
                'type': data['type'],
                'difficulty': data['difficulty'],
                'options': data.get('options', []),
                'correct_answer': data['correct_answer'],
                'explanation': data['explanation'],
                'points': data['points']
            }
        )
        print(f"{'Created' if created else 'Exists'}: {data['type']} - {data['question'][:40]}...")
    
    # French exercises
    fr_exercises = [
        {
            'type': 'qcm',
            'difficulty': 'easy',
            'question': "Quel est le sujet dans la phrase : 'Le chat dort sur le canapé.' ?",
            'options': ["dort", "Le chat", "le canapé", "sur"],
            'correct_answer': "Le chat",
            'explanation': "Le sujet est 'Le chat' car c'est lui qui fait l'action de dormir.",
            'points': 5
        },
        {
            'type': 'true_false',
            'difficulty': 'medium',
            'question': "Le mot 'rapidement' est un adverbe.",
            'correct_answer': "vrai",
            'explanation': "'Rapidement' est un adverbe de manière qui modifie un verbe.",
            'points': 10
        },
        {
            'type': 'short_answer',
            'difficulty': 'easy',
            'question': "Conjuguez le verbe 'manger' à la 1ère personne du singulier au présent.",
            'correct_answer': "je mange|mange",
            'explanation': "Au présent, 'manger' à la 1ère personne du singulier donne 'je mange'.",
            'points': 5
        }
    ]
    
    for data in fr_exercises:
        ex, created = Exercise.objects.get_or_create(
            question=data['question'],
            subject=francais,
            level=cm2,
            defaults={
                'type': data['type'],
                'difficulty': data['difficulty'],
                'options': data.get('options', []),
                'correct_answer': data['correct_answer'],
                'explanation': data['explanation'],
                'points': data['points']
            }
        )
        print(f"{'Created' if created else 'Exists'}: {data['type']} - {data['question'][:40]}...")
    
    print(f"\nTotal exercises: {Exercise.objects.count()}")
    print("Exercise population complete!")

if __name__ == '__main__':
    populate()
