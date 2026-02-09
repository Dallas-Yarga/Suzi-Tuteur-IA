# intelligence/gamification_service.py
"""
Service for Gamification module:
- Badge management
- Weekly challenges
- Leaderboards
- Points system
"""
from datetime import date, timedelta
from django.utils import timezone
from django.db.models import Sum, Count
from .models import (
    Student, Badge, StudentBadge, WeeklyChallenge, 
    StudentChallenge, StudentExerciseResult
)


def get_student_badges(student):
    """Récupère tous les badges d'un élève"""
    earned = StudentBadge.objects.filter(student=student).select_related('badge')
    return [
        {
            'id': sb.badge.id,
            'name': sb.badge.name,
            'description': sb.badge.description,
            'icon': sb.badge.icon,
            'category': sb.badge.category,
            'rarity': sb.badge.rarity,
            'earned_at': sb.earned_at.isoformat()
        }
        for sb in earned
    ]


def get_available_badges(student):
    """Récupère les badges non encore obtenus"""
    earned_ids = StudentBadge.objects.filter(student=student).values_list('badge_id', flat=True)
    available = Badge.objects.exclude(id__in=earned_ids)
    return [
        {
            'id': b.id,
            'name': b.name,
            'description': b.description,
            'icon': b.icon,
            'category': b.category,
            'rarity': b.rarity,
            'points_required': b.points_required
        }
        for b in available
    ]


def check_and_award_badges(student):
    """
    Vérifie si l'élève a débloqué de nouveaux badges.
    Retourne la liste des nouveaux badges gagnés.
    """
    new_badges = []
    earned_ids = set(StudentBadge.objects.filter(student=student).values_list('badge_id', flat=True))
    
    # Récupérer les stats de l'élève
    total_exercises = StudentExerciseResult.objects.filter(student=student).count()
    correct_exercises = StudentExerciseResult.objects.filter(student=student, is_correct=True).count()
    
    all_badges = Badge.objects.exclude(id__in=earned_ids)
    
    for badge in all_badges:
        should_award = False
        condition = badge.condition or {}
        
        # Vérifier les conditions
        if badge.category == 'streak':
            if student.streak_days >= condition.get('streak_days', 999):
                should_award = True
        elif badge.category == 'mastery':
            if correct_exercises >= condition.get('correct_exercises', 999):
                should_award = True
        elif badge.category == 'explorer':
            if total_exercises >= condition.get('total_exercises', 999):
                should_award = True
        
        # Vérifier les points minimum
        if badge.points_required > 0 and student.points >= badge.points_required:
            should_award = True
        
        if should_award:
            StudentBadge.objects.create(student=student, badge=badge)
            new_badges.append({
                'id': badge.id,
                'name': badge.name,
                'icon': badge.icon,
                'rarity': badge.rarity
            })
    
    return new_badges


def get_active_challenges():
    """Récupère les défis de la semaine en cours"""
    today = date.today()
    return WeeklyChallenge.objects.filter(
        start_date__lte=today,
        end_date__gte=today
    )


def get_student_challenges(student):
    """Récupère les défis et la progression de l'élève"""
    active = get_active_challenges()
    participations = {
        sc.challenge_id: sc 
        for sc in StudentChallenge.objects.filter(student=student, challenge__in=active)
    }
    
    challenges = []
    for challenge in active:
        participation = participations.get(challenge.id)
        challenges.append({
            'id': challenge.id,
            'title': challenge.title,
            'description': challenge.description,
            'subject': challenge.subject.name if challenge.subject else 'Toutes matières',
            'subject_id': challenge.subject.id if challenge.subject else None,
            'target_exercises': challenge.target_exercises,
            'target_correct': challenge.target_correct,
            'reward_points': challenge.reward_points,
            'start_date': challenge.start_date.isoformat(),
            'end_date': challenge.end_date.isoformat(),
            'joined': participation is not None,
            'exercises_completed': participation.exercises_completed if participation else 0,
            'exercises_correct': participation.exercises_correct if participation else 0,
            'is_completed': participation.is_completed if participation else False,
        })
    
    return challenges


def join_challenge(student, challenge_id):
    """Inscrit un élève à un défi"""
    try:
        challenge = WeeklyChallenge.objects.get(id=challenge_id)
    except WeeklyChallenge.DoesNotExist:
        return None
    
    participation, created = StudentChallenge.objects.get_or_create(
        student=student,
        challenge=challenge
    )
    return participation


def update_challenge_progress(student, exercises_done=1, correct=0, subject=None):
    """Met à jour la progression des défis en cours"""
    today = date.today()
    participations = StudentChallenge.objects.filter(
        student=student,
        challenge__end_date__gte=today,
        is_completed=False
    ).select_related('challenge')
    
    completed_challenges = []
    
    for p in participations:
        # Vérifier si le défi correspond à la matière de l'exercice
        if p.challenge.subject and subject and p.challenge.subject != subject:
            continue
            
        # Si le défi est spécifique à une matière et qu'on n'a pas fourni de matière, on ignore (sécurité)
        if p.challenge.subject and not subject:
            continue

        p.exercises_completed += exercises_done
        p.exercises_correct += correct
        
        # Vérifier si le défi est terminé
        if (p.exercises_completed >= p.challenge.target_exercises and 
            p.exercises_correct >= p.challenge.target_correct):
            p.is_completed = True
            p.completed_at = timezone.now()
            student.points += p.challenge.reward_points
            student.save()
            completed_challenges.append({
                'title': p.challenge.title,
                'reward_points': p.challenge.reward_points
            })
        
        p.save()
    
    return completed_challenges


def get_leaderboard(limit=10):
    """Récupère le classement des meilleurs élèves"""
    students = Student.objects.order_by('-points')[:limit]
    return [
        {
            'rank': i + 1,
            'username': s.username,
            'avatar': s.avatar,
            'avatar_image': s.avatar_image.url if s.avatar_image else None,
            'points': s.points,
            'streak_days': s.streak_days,
            'badge_count': s.badges.count()
        }
        for i, s in enumerate(students)
    ]


def get_student_rank(student):
    """Récupère le rang d'un élève"""
    rank = Student.objects.filter(points__gt=student.points).count() + 1
    total = Student.objects.count()
    return {
        'rank': rank,
        'total': total,
        'percentile': round((1 - rank / total) * 100, 1) if total > 0 else 0
    }


def auto_generate_weekly_challenges():
    """
    Génère automatiquement des défis variés pour la semaine.
    Appelé automatiquement si aucun défi actif n'existe.
    """
    import random
    from .models import Subject
    
    today = date.today()
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)
    
    # Vérifier s'il y a déjà des défis pour cette semaine
    existing = WeeklyChallenge.objects.filter(
        start_date__lte=today,
        end_date__gte=today
    ).count()
    
    if existing > 0:
        return []  # Défis déjà existants
    
    # Templates de défis variés
    challenge_templates = [
        {
            "title": "🔥 Défi de la Semaine",
            "description": "Complète {target} exercices cette semaine",
            "target_exercises": random.choice([15, 20, 25]),
            "target_correct": lambda t: int(t * 0.7),
            "reward_points": 100,
            "subject": None,
        },
        {
            "title": "⚡ Sprint Express",
            "description": "Complète {target} exercices parfaitement",
            "target_exercises": random.choice([5, 7, 10]),
            "target_correct": lambda t: t,
            "reward_points": 75,
            "subject": None,
        },
        {
            "title": "🎯 Précision",
            "description": "Atteins {correct}% de bonnes réponses sur {target} exercices",
            "target_exercises": 10,
            "target_correct": lambda t: 9,
            "reward_points": 60,
            "subject": None,
        },
    ]
    
    # Templates spécifiques par matière
    subject_templates = [
        ("🧮 Maître des {subject}", "Réussis {correct} exercices de {subject}", 10, 0.8, 75),
        ("📖 Expert en {subject}", "Complète {target} exercices de {subject}", 8, 0.7, 60),
        ("🏆 Champion de {subject}", "Fais {target} exercices parfaits en {subject}", 5, 1.0, 80),
    ]
    
    subjects = list(Subject.objects.all()[:5])  # Max 5 matières
    created_challenges = []
    
    # Créer les défis généraux (2-3)
    for template in random.sample(challenge_templates, min(2, len(challenge_templates))):
        target = template["target_exercises"]
        correct = template["target_correct"](target)
        
        challenge = WeeklyChallenge.objects.create(
            title=template["title"],
            description=template["description"].format(target=target, correct=int(correct/target*100)),
            target_exercises=target,
            target_correct=correct,
            reward_points=template["reward_points"],
            subject=None,
            start_date=week_start,
            end_date=week_end
        )
        created_challenges.append(challenge.title)
    
    # Créer 2-3 défis par matière (choix aléatoire)
    if subjects:
        selected_subjects = random.sample(subjects, min(3, len(subjects)))
        for subject in selected_subjects:
            template = random.choice(subject_templates)
            title_tpl, desc_tpl, target, correct_rate, points = template
            correct = int(target * correct_rate)
            
            challenge = WeeklyChallenge.objects.create(
                title=title_tpl.format(subject=subject.name),
                description=desc_tpl.format(subject=subject.name, target=target, correct=correct),
                target_exercises=target,
                target_correct=correct,
                reward_points=points,
                subject=subject,
                start_date=week_start,
                end_date=week_end
            )
            created_challenges.append(challenge.title)
    
    return created_challenges

