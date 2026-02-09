# intelligence/student_service.py
from datetime import timedelta
from django.utils import timezone
from .models import Student, Conversation, ProgressionCP

def get_dashboard_data(student):
    """
    Récupère les données pour le tableau de bord de l'élève
    """
    update_streak(student)
    
    return {
        'profile': {
            'username': student.username,
            'first_name': student.first_name,
            'last_name': student.last_name,
            'avatar': student.avatar,
            'niveau': student.niveau_scolaire,
            'classe': student.classe_actuelle,
            'points': student.points,
            'streak': student.streak_days,
        },
        'recent_activities': get_recent_activities(student),
        'recommendations': get_recommendations(student),
        'weak_topics': get_weak_topics(student),
        'progress_cp': get_cp_progress(student) if student.classe_actuelle in ['CP', 'CP1', 'CP2'] else None
    }

def get_recent_activities(student):
    """Récupère les dernières activités (conversations, exercices)"""
    activities = []
    
    # Conversations récentes
    conversations = Conversation.objects.filter(student=student).order_by('-updated_at')[:5]
    for conv in conversations:
        activities.append({
            'type': 'conversation',
            'title': conv.title,
            'date': conv.updated_at,
            'id': conv.id
        })
        
    # TODO: Ajouter exercices récents quand le modèle Exercise sera prêt
    
    return sorted(activities, key=lambda x: x['date'], reverse=True)[:5]

def get_recommendations(student):
    """Génère des recommandations basées sur le niveau et les performances"""
    # À implémenter avec l'IA plus tard
    recommendations = []
    
    if student.classe_actuelle in ['CP', 'CP1', 'CP2']:
        recommendations.append({
            'type': 'lesson',
            'title': 'Apprends à compter jusqu\'à 10',
            'subject': 'Mathématiques',
            'difficulty': 'facile'
        })
    else:
        recommendations.append({
            'type': 'revision',
            'title': 'Révision : Les verbes du 1er groupe',
            'subject': 'Français',
            'description': 'Une petite révision rapide ?'
        })
        
    return recommendations

def get_weak_topics(student):
    """Identifie les sujets où l'élève a des difficultés"""
    # Placeholder pour le moment
    return [
        {'subject': 'Maths', 'topic': 'Fractions', 'score': 45},
        {'subject': 'Français', 'topic': 'Orthographe', 'score': 55}
    ]

def get_cp_progress(student):
    """Récupère la progression spécifique CP"""
    progress = ProgressionCP.objects.filter(student=student)
    return [
        {
            'category': p.get_category_display(),
            'stars': p.stars,
            'exercises': p.exercises_completed
        } for p in progress
    ]

def update_streak(student):
    """Met à jour les jours consécutifs de connexion"""
    now = timezone.now()
    
    if not student.last_activity:
        student.streak_days = 1
    else:
        last_date = student.last_activity.date()
        current_date = now.date()
        
        if last_date == current_date:
            pass  # Déjà compté aujourd'hui
        elif last_date == current_date - timedelta(days=1):
            student.streak_days += 1
        else:
            student.streak_days = 1  # Streak brisé
            
    student.last_activity = now
    student.save()
