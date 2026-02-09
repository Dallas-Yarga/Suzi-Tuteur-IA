# intelligence/revision_service.py
"""
Service for Smart Revision module:
- Student analytics computation
- AI-powered revision session generation
- Weak topics detection
"""
from datetime import timedelta
from django.utils import timezone
from django.db import models as db_models
from django.db.models import Count, Avg, Q
from .models import (
    Student, StudentAnalytics, StudentExerciseResult, 
    RevisionSession, Exercise, Subject
)


def get_or_create_analytics(student):
    """Récupère ou crée les analytics d'un élève"""
    analytics, created = StudentAnalytics.objects.get_or_create(student=student)
    return analytics


def update_student_analytics(student):
    """
    Met à jour les statistiques de l'élève basé sur ses résultats récents.
    Appelé après chaque exercice complété.
    """
    analytics = get_or_create_analytics(student)
    
    # Récupérer tous les résultats
    results = StudentExerciseResult.objects.filter(student=student)
    
    # Stats globales
    total = results.count()
    correct = results.filter(is_correct=True).count()
    avg_time = results.aggregate(avg=Avg('time_spent'))['avg'] or 0
    
    # Taux de réussite
    correct_rate = (correct / total * 100) if total > 0 else 0
    
    # Identifier les sujets faibles (taux de réussite < 60%)
    subject_stats = results.values('exercise__subject__name').annotate(
        total=Count('id'),
        correct=Count('id', filter=Q(is_correct=True))
    )
    
    weak_topics = []
    strong_topics = []
    
    for stat in subject_stats:
        if stat['total'] >= 3:  # Minimum 3 exercices pour évaluer
            rate = (stat['correct'] / stat['total']) * 100
            topic = stat['exercise__subject__name']
            if rate < 60:
                weak_topics.append({'topic': topic, 'rate': round(rate, 1)})
            elif rate >= 80:
                strong_topics.append({'topic': topic, 'rate': round(rate, 1)})
    
    # Mettre à jour
    analytics.total_exercises = total
    analytics.correct_exercises = correct
    analytics.correct_rate = round(correct_rate, 1)
    analytics.average_response_time = round(avg_time, 1)
    analytics.weak_topics = weak_topics
    analytics.strong_topics = strong_topics
    analytics.save()
    
    return analytics


def get_student_stats(student):
    """Récupère les stats formatées pour l'API"""
    analytics = get_or_create_analytics(student)
    update_student_analytics(student)  # Actualiser
    
    return {
        'total_exercises': analytics.total_exercises,
        'correct_exercises': analytics.correct_exercises,
        'correct_rate': analytics.correct_rate,
        'average_response_time': analytics.average_response_time,
        'weak_topics': analytics.weak_topics,
        'strong_topics': analytics.strong_topics,
        'total_points': student.points,
        'streak_days': student.streak_days,
    }


def generate_revision_session(student, topic=None, subject_id=None):
    """
    Génère une session de révision personnalisée.
    Priorité : sujets faibles de l'élève.
    """
    analytics = get_or_create_analytics(student)
    update_student_analytics(student)
    
    # Déterminer le sujet
    subject = None
    if subject_id:
        try:
            subject = Subject.objects.get(id=subject_id)
        except Subject.DoesNotExist:
            pass
    
    # Si pas de sujet spécifié, prendre le sujet le plus faible
    if not subject and analytics.weak_topics:
        weak_topic_name = analytics.weak_topics[0]['topic']
        subject = Subject.objects.filter(name=weak_topic_name).first()
    
    # Déterminer le topic
    if not topic:
        topic = subject.name if subject else "Révision générale"
    
    # Sélectionner des exercices non encore résolus ou ratés
    completed_exercise_ids = StudentExerciseResult.objects.filter(
        student=student, is_correct=True
    ).values_list('exercise_id', flat=True)
    
    # Exercices à réviser : jamais faits + exercices ratés
    failed_exercise_ids = StudentExerciseResult.objects.filter(
        student=student, is_correct=False
    ).values_list('exercise_id', flat=True)
    
    queryset = Exercise.objects.exclude(id__in=completed_exercise_ids)
    if subject:
        queryset = queryset.filter(subject=subject)
    
    # Mixer exercices nouveaux et exercices ratés
    new_exercises = list(queryset[:5])
    retry_exercises = list(Exercise.objects.filter(id__in=failed_exercise_ids)[:3])
    
    # Créer le résumé IA (placeholder)
    summary = f"""
## Session de révision : {topic}

Cette session contient {len(new_exercises) + len(retry_exercises)} exercices adaptés à ton niveau.

### Points à réviser :
- Concentre-toi sur les exercices que tu as ratés
- Prends ton temps pour bien comprendre chaque question
- N'hésite pas à revoir la leçon si besoin

Bonne révision ! 💪
    """.strip()
    
    # Créer la session
    session = RevisionSession.objects.create(
        student=student,
        topic=topic,
        subject=subject,
        summary=summary,
        scheduled_for=timezone.now().date()
    )
    
    # Ajouter les exercices
    all_exercises = new_exercises + retry_exercises
    session.exercises.set(all_exercises)
    
    return session


def get_pending_revisions(student):
    """Récupère les sessions de révision en attente ou en cours"""
    return RevisionSession.objects.filter(
        student=student,
        status__in=['pending', 'in_progress']
    ).select_related('subject')


def complete_revision_session(session, exercises_completed, exercises_correct):
    """Marque une session de révision comme terminée"""
    session.status = 'completed'
    session.exercises_completed = exercises_completed
    session.exercises_correct = exercises_correct
    session.completed_at = timezone.now()
    session.save()
    return session
