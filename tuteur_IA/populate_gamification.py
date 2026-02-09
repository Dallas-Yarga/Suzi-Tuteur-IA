# populate_gamification.py
import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.models import Badge, WeeklyChallenge, Subject

def populate():
    print("Populating gamification data...")
    
    # 1. Badges
    badges_data = [
        # Streak badges
        {'name': 'Premier pas', 'description': 'Première connexion', 'icon': '👣', 'category': 'streak', 'rarity': 'common', 'condition': {'streak_days': 1}},
        {'name': 'Une semaine !', 'description': '7 jours consécutifs', 'icon': '🔥', 'category': 'streak', 'rarity': 'rare', 'condition': {'streak_days': 7}},
        {'name': 'Régulier', 'description': '30 jours consécutifs', 'icon': '💪', 'category': 'streak', 'rarity': 'epic', 'condition': {'streak_days': 30}},
        
        # Mastery badges
        {'name': 'Débutant', 'description': '10 bonnes réponses', 'icon': '⭐', 'category': 'mastery', 'rarity': 'common', 'condition': {'correct_exercises': 10}},
        {'name': 'Bon élève', 'description': '50 bonnes réponses', 'icon': '🌟', 'category': 'mastery', 'rarity': 'rare', 'condition': {'correct_exercises': 50}},
        {'name': 'Expert', 'description': '200 bonnes réponses', 'icon': '💫', 'category': 'mastery', 'rarity': 'epic', 'condition': {'correct_exercises': 200}},
        {'name': 'Maître', 'description': '500 bonnes réponses', 'icon': '👑', 'category': 'mastery', 'rarity': 'legendary', 'condition': {'correct_exercises': 500}},
        
        # Explorer badges
        {'name': 'Curieux', 'description': '20 exercices tentés', 'icon': '🔍', 'category': 'explorer', 'rarity': 'common', 'condition': {'total_exercises': 20}},
        {'name': 'Explorateur', 'description': '100 exercices tentés', 'icon': '🧭', 'category': 'explorer', 'rarity': 'rare', 'condition': {'total_exercises': 100}},
        
        # Points badges
        {'name': 'Collectionneur', 'description': '100 points', 'icon': '💎', 'category': 'mastery', 'rarity': 'common', 'points_required': 100},
        {'name': 'Riche', 'description': '500 points', 'icon': '💰', 'category': 'mastery', 'rarity': 'rare', 'points_required': 500},
        {'name': 'Millionnaire', 'description': '1000 points', 'icon': '🏦', 'category': 'mastery', 'rarity': 'epic', 'points_required': 1000},
    ]
    
    for data in badges_data:
        badge, created = Badge.objects.get_or_create(
            name=data['name'],
            defaults={
                'description': data['description'],
                'icon': data['icon'],
                'category': data['category'],
                'rarity': data['rarity'],
                'condition': data.get('condition', {}),
                'points_required': data.get('points_required', 0)
            }
        )
        print(f"{'Created' if created else 'Exists'}: Badge {badge.icon} {badge.name}")
    
    # 2. Weekly Challenges
    today = date.today()
    monday = today - timedelta(days=today.weekday())  # Début de la semaine
    sunday = monday + timedelta(days=6)  # Fin de la semaine
    
    # Get a subject if available
    maths = Subject.objects.filter(name='Mathématiques').first()
    
    challenges_data = [
        {
            'title': 'Champion de la semaine',
            'description': 'Complete 15 exercices avec au moins 10 bonnes réponses pour gagner 150 points!',
            'target_exercises': 15,
            'target_correct': 10,
            'reward_points': 150,
            'subject': None
        },
        {
            'title': 'Maître des maths',
            'description': 'Fais 10 exercices de maths avec 7 bonnes réponses minimum!',
            'target_exercises': 10,
            'target_correct': 7,
            'reward_points': 100,
            'subject': maths
        }
    ]
    
    for data in challenges_data:
        challenge, created = WeeklyChallenge.objects.get_or_create(
            title=data['title'],
            start_date=monday,
            end_date=sunday,
            defaults={
                'description': data['description'],
                'target_exercises': data['target_exercises'],
                'target_correct': data['target_correct'],
                'reward_points': data['reward_points'],
                'subject': data['subject']
            }
        )
        print(f"{'Created' if created else 'Exists'}: Challenge {challenge.title}")
    
    print(f"\nTotal badges: {Badge.objects.count()}")
    print(f"Total challenges: {WeeklyChallenge.objects.count()}")
    print("Gamification data populated!")

if __name__ == '__main__':
    populate()
