# intelligence/management/commands/populate_challenges.py
"""
Commande Django pour créer des défis hebdomadaires de démonstration
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from intelligence.models import WeeklyChallenge, Subject


class Command(BaseCommand):
    help = "Crée des défis hebdomadaires de démonstration"

    def handle(self, *args, **options):
        self.stdout.write("Création des défis hebdomadaires...\n")
        
        today = timezone.now().date()
        week_start = today - timedelta(days=today.weekday())  # Lundi
        week_end = week_start + timedelta(days=6)  # Dimanche
        
        # Défis généraux
        challenges_data = [
            {
                "title": "🔥 Défi de la Semaine",
                "description": "Complète 20 exercices cette semaine dans n'importe quelle matière",
                "target_exercises": 20,
                "target_correct": 15,
                "reward_points": 100,
                "subject": None,
            },
            {
                "title": "🧮 Maître des Maths",
                "description": "Réponds correctement à 10 exercices de Mathématiques",
                "target_exercises": 10,
                "target_correct": 8,
                "reward_points": 75,
                "subject": "Mathematiques",
            },
            {
                "title": "📝 Champion de Français",
                "description": "Termine 10 exercices de Français avec au moins 7 bonnes réponses",
                "target_exercises": 10,
                "target_correct": 7,
                "reward_points": 75,
                "subject": "Francais",
            },
            {
                "title": "⚡ Sprint Express",
                "description": "Complète 5 exercices d'affilée sans erreur",
                "target_exercises": 5,
                "target_correct": 5,
                "reward_points": 50,
                "subject": None,
            },
        ]
        
        created_count = 0
        for data in challenges_data:
            subject = None
            if data["subject"]:
                subject = Subject.objects.filter(name=data["subject"]).first()
            
            challenge, created = WeeklyChallenge.objects.get_or_create(
                title=data["title"],
                start_date=week_start,
                defaults={
                    "description": data["description"],
                    "target_exercises": data["target_exercises"],
                    "target_correct": data["target_correct"],
                    "reward_points": data["reward_points"],
                    "subject": subject,
                    "end_date": week_end,
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(f"  ✓ {challenge.title} créé")
            else:
                self.stdout.write(f"  → {challenge.title} existe déjà")
        
        self.stdout.write(self.style.SUCCESS(f"\n{created_count} défis créés !"))
        self.stdout.write(f"Période: {week_start} au {week_end}")
