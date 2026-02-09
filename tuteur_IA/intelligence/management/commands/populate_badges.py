# intelligence/management/commands/populate_badges.py
"""
Commande Django pour créer les badges de base
"""
from django.core.management.base import BaseCommand
from intelligence.models import Badge


class Command(BaseCommand):
    help = "Crée les badges de gamification"

    def handle(self, *args, **options):
        self.stdout.write("Création des badges...\n")
        
        badges_data = [
            # Régularité (streak)
            {
                "name": "Premier Pas",
                "description": "Connecte-toi pour la première fois",
                "icon": "🎯",
                "category": "streak",
                "points_required": 0,
                "rarity": "common",
                "condition": {"type": "first_login"}
            },
            {
                "name": "Habitué",
                "description": "7 jours consécutifs d'apprentissage",
                "icon": "🔥",
                "category": "streak",
                "points_required": 100,
                "rarity": "rare",
                "condition": {"type": "streak", "days": 7}
            },
            {
                "name": "Marathonien",
                "description": "30 jours consécutifs d'apprentissage",
                "icon": "🏃",
                "category": "streak",
                "points_required": 500,
                "rarity": "epic",
                "condition": {"type": "streak", "days": 30}
            },
            {
                "name": "Incassable",
                "description": "100 jours consécutifs d'apprentissage",
                "icon": "💎",
                "category": "streak",
                "points_required": 2000,
                "rarity": "legendary",
                "condition": {"type": "streak", "days": 100}
            },
            
            # Maîtrise (mastery)
            {
                "name": "Apprenti",
                "description": "Complète 10 exercices avec succès",
                "icon": "📚",
                "category": "mastery",
                "points_required": 50,
                "rarity": "common",
                "condition": {"type": "exercises_correct", "count": 10}
            },
            {
                "name": "Érudit",
                "description": "Complète 50 exercices avec succès",
                "icon": "🎓",
                "category": "mastery",
                "points_required": 250,
                "rarity": "rare",
                "condition": {"type": "exercises_correct", "count": 50}
            },
            {
                "name": "Génie",
                "description": "Complète 200 exercices avec succès",
                "icon": "🧠",
                "category": "mastery",
                "points_required": 1000,
                "rarity": "epic",
                "condition": {"type": "exercises_correct", "count": 200}
            },
            {
                "name": "Maître Suprême",
                "description": "Complète 500 exercices avec succès",
                "icon": "👑",
                "category": "mastery",
                "points_required": 3000,
                "rarity": "legendary",
                "condition": {"type": "exercises_correct", "count": 500}
            },
            
            # Exploration (explorer)
            {
                "name": "Curieux",
                "description": "Explore 5 matières différentes",
                "icon": "🔍",
                "category": "explorer",
                "points_required": 30,
                "rarity": "common",
                "condition": {"type": "subjects_explored", "count": 5}
            },
            {
                "name": "Aventurier",
                "description": "Termine des leçons dans toutes les matières",
                "icon": "🗺️",
                "category": "explorer",
                "points_required": 200,
                "rarity": "rare",
                "condition": {"type": "all_subjects"}
            },
            {
                "name": "Polymathe",
                "description": "Atteins 80% de réussite dans 5 matières",
                "icon": "🌟",
                "category": "explorer",
                "points_required": 800,
                "rarity": "epic",
                "condition": {"type": "mastery_multiple", "subjects": 5, "rate": 80}
            },
            
            # Rapidité (speed)
            {
                "name": "Éclair",
                "description": "Réponds correctement en moins de 10 secondes",
                "icon": "⚡",
                "category": "speed",
                "points_required": 20,
                "rarity": "common",
                "condition": {"type": "fast_answer", "seconds": 10}
            },
            {
                "name": "Fulgurant",
                "description": "10 bonnes réponses rapides d'affilée",
                "icon": "🚀",
                "category": "speed",
                "points_required": 150,
                "rarity": "rare",
                "condition": {"type": "fast_streak", "count": 10, "seconds": 15}
            },
            
            # Points
            {
                "name": "Collectionneur",
                "description": "Accumule 1000 points",
                "icon": "💰",
                "category": "mastery",
                "points_required": 1000,
                "rarity": "rare",
                "condition": {"type": "points", "amount": 1000}
            },
            {
                "name": "Millionnaire",
                "description": "Accumule 10000 points",
                "icon": "💎",
                "category": "mastery",
                "points_required": 10000,
                "rarity": "legendary",
                "condition": {"type": "points", "amount": 10000}
            },
        ]
        
        created_count = 0
        for badge_data in badges_data:
            badge, created = Badge.objects.get_or_create(
                name=badge_data["name"],
                defaults=badge_data
            )
            if created:
                created_count += 1
                self.stdout.write(f"  {badge.icon} {badge.name} créé")
            else:
                self.stdout.write(f"  {badge.icon} {badge.name} existant")
        
        self.stdout.write(self.style.SUCCESS(f"\n{created_count} badges créés !"))
        self.stdout.write(f"Total : {Badge.objects.count()} badges en base")
