import os
import django
import sys

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.models import Lesson, Subject, SchoolLevel, Exercise

def populate_ce1():
    print("Populating CE1 Curriculum...")
    
    # 1. Get or Create CE1 Level
    ce1_level, _ = SchoolLevel.objects.get_or_create(
        name="CE1", 
        defaults={'cycle': 'primaire', 'order': 2}
    )
    
    # 2. Define Subjects & Lessons
    curriculum = {
        "Mathématiques": {
            "icon": "📐",
            "color": "#3B82F6",
            "lessons": [
                {
                    "title": "Comptage jusqu'à 100",
                    "explanation": "Apprendre à compter de 1 à 100.",
                    "examples": "10, 20, 30... 99, 100!"
                },
                {
                    "title": "Tables de Multiplication",
                    "explanation": "Apprendre les tables de multiplication de 2, 3, 4, 5 et 10.",
                    "examples": "2 x 2 = 4, 3 x 3 = 9"
                },
                {
                    "title": "Addition et Soustraction",
                    "explanation": "Calculer avec des nombres plus grands.",
                    "examples": "25 + 10 = 35"
                },
                {
                    "title": "Géométrie : Les formes",
                    "explanation": "Reconnaître les carrés, rectangles, triangles.",
                    "examples": "Ceci est un carré."
                }
            ]
        },
        "Français": {
            "icon": "📚",
            "color": "#EF4444",
            "lessons": [
                {
                    "title": "Lecture fluide",
                    "explanation": "Lire des phrases complètes.",
                    "examples": "Le chat dort sur le lit."
                },
                {
                    "title": "Grammaire : Le verbe",
                    "explanation": "Identifier le verbe dans une phrase.",
                    "examples": "Il *mange* une pomme."
                },
                {
                    "title": "Conjugaison : Présent",
                    "explanation": "Verbes du 1er groupe au présent.",
                    "examples": "Je chante, tu chantes."
                }
            ]
        },
        "Découverte du Monde": {
            "icon": "🌍",
            "color": "#10B981",
            "lessons": [
                {
                    "title": "Le vivant",
                    "explanation": "Les animaux et les plantes.",
                    "examples": "Les mammifères, les oiseaux."
                },
                {
                    "title": "Le temps qui passe",
                    "explanation": "Les jours, les mois, les saisons.",
                    "examples": "Lundi, Mardi..."
                }
            ]
        }
    }
    
    # 3. Create Data
    for subj_name, data in curriculum.items():
        subject, _ = Subject.objects.get_or_create(
            name=subj_name,
            defaults={'icon': data['icon'], 'color': data['color']}
        )
        
        # Clear existing CE1 lessons for this subject to avoid duplicates/mess
        Lesson.objects.filter(level=ce1_level, subject=subject).delete()
        
        for i, lesson_data in enumerate(data['lessons']):
            Lesson.objects.create(
                subject=subject,
                level=ce1_level,
                title=lesson_data['title'],
                explanation=lesson_data['explanation'],
                order=i + 1
            )
            print(f"Created lesson: {lesson_data['title']} ({subj_name})")

    print("CE1 Curriculum Populated Successfully! ✅")

if __name__ == "__main__":
    populate_ce1()
