# populate_curriculum.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.models import Subject, SchoolLevel, Lesson, LessonExample

def populate():
    print("Populating curriculum data...")
    
    # 1. School Levels
    levels_data = [
        # Primaire
        {'name': 'CP1', 'cycle': 'primaire', 'order': 1},
        {'name': 'CP2', 'cycle': 'primaire', 'order': 2},
        {'name': 'CE1', 'cycle': 'primaire', 'order': 3},
        {'name': 'CE2', 'cycle': 'primaire', 'order': 4},
        {'name': 'CM1', 'cycle': 'primaire', 'order': 5},
        {'name': 'CM2', 'cycle': 'primaire', 'order': 6},
        # Collège
        {'name': '6ème', 'cycle': 'college', 'order': 7},
        {'name': '5ème', 'cycle': 'college', 'order': 8},
        {'name': '4ème', 'cycle': 'college', 'order': 9},
        {'name': '3ème', 'cycle': 'college', 'order': 10},
        # Lycée
        {'name': '2nde', 'cycle': 'lycee', 'order': 11},
        {'name': '1ère', 'cycle': 'lycee', 'order': 12},
        {'name': 'Tle', 'cycle': 'lycee', 'order': 13},
    ]
    
    levels = {}
    for data in levels_data:
        lvl, created = SchoolLevel.objects.get_or_create(
            name=data['name'],
            defaults={'cycle': data['cycle'], 'order': data['order']}
        )
        levels[data['name']] = lvl
        print(f"Level: {lvl.name}")

    # 2. Subjects
    subjects_data = [
        {'name': 'Mathématiques', 'icon': '📐', 'color': '#3B82F6', 'order': 1},
        {'name': 'Français', 'icon': '📖', 'color': '#EF4444', 'order': 2},
        {'name': 'SVT', 'icon': '🌿', 'color': '#10B981', 'order': 3},
        {'name': 'Physique-Chimie', 'icon': '🧪', 'color': '#8B5CF6', 'order': 4},
        {'name': 'Anglais', 'icon': '🇬🇧', 'color': '#F59E0B', 'order': 5},
        {'name': 'Histoire-Géo', 'icon': '🌍', 'color': '#D97706', 'order': 6},
    ]
    
    subjects = {}
    for data in subjects_data:
        sub, created = Subject.objects.get_or_create(
            name=data['name'],
            defaults={'icon': data['icon'], 'color': data['color'], 'order': data['order']}
        )
        subjects[data['name']] = sub
        print(f"Subject: {sub.name}")

    # 3. Sample Lessons (CM2 Maths)
    cm2 = levels['CM2']
    maths = subjects['Mathématiques']
    
    lessons_data = [
        {
            'title': 'Les grands nombres',
            'chapter': 'Numération',
            'explanation': """
# Les grands nombres

Pour lire et écrire les grands nombres, on regroupe les chiffres par classe de 3 en partant de la droite :
- La classe des unités simples
- La classe des mille
- La classe des millions
- La classe des milliards

**Exemple :**
12 345 678 se lit : douze millions trois cent quarante-cinq mille six cent soixante-dix-huit.
            """,
            'simplified': "Les grands nombres s'écrivent par paquets de 3 chiffres.",
            'order': 1
        },
        {
            'title': 'Les fractions simples',
            'chapter': 'Numération',
            'explanation': """
# Les fractions

Une fraction représente une partie d'un tout partagé en parts égales.
Elle s'écrit avec un numérateur (en haut) et un dénominateur (en bas).

**Exemple :**
1/2 représente la moitié.
1/4 représente un quart.
            """,
            'simplified': "Une fraction c'est comme couper un gâteau en parts égales.",
            'order': 2
        }
    ]
    
    for data in lessons_data:
        lesson, created = Lesson.objects.get_or_create(
            title=data['title'],
            level=cm2,
            subject=maths,
            defaults={
                'chapter': data['chapter'],
                'explanation': data['explanation'],
                'explanation_simplified': data['simplified'],
                'order': data['order']
            }
        )
        print(f"Lesson: {lesson.title}")

    # 4. Sample Lessons (CM2 Français)
    francais = subjects['Français']
    
    fr_lessons = [
        {
            'title': 'Le sujet du verbe',
            'chapter': 'Grammaire',
            'explanation': """
# Le sujet

Le sujet indique qui fait l'action ou qui est dans l'état exprimé par le verbe.
Pour trouver le sujet, on pose la question "Qui est-ce qui ?" avant le verbe.

**Exemple :**
Le chat dort. -> Qui est-ce qui dort ? C'est le chat.
            """,
            'simplified': "Le sujet, c'est celui qui fait l'action.",
            'order': 1
        }
    ]
    
    for data in fr_lessons:
        lesson, created = Lesson.objects.get_or_create(
            title=data['title'],
            level=cm2,
            subject=francais,
            defaults={
                'chapter': data['chapter'],
                'explanation': data['explanation'],
                'explanation_simplified': data['simplified'],
                'order': data['order']
            }
        )
        print(f"Lesson: {lesson.title}")

    print("Curriculum populated successfully!")

if __name__ == '__main__':
    populate()
