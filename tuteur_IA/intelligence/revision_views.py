# intelligence/revision_views.py
"""
API ViewSet for Smart Revision module
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import RevisionSession
from .revision_service import (
    get_student_stats,
    generate_revision_session,
    get_pending_revisions,
    complete_revision_session
)


class RevisionViewSet(viewsets.ViewSet):
    """
    API pour les révisions intelligentes
    """
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Statistiques détaillées de l'élève.
        Inclut sujets faibles, sujets forts, taux de réussite, etc.
        """
        stats = get_student_stats(request.user)
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        """
        Sessions de révision en attente ou en cours
        """
        sessions = get_pending_revisions(request.user)
        data = [
            {
                'id': s.id,
                'topic': s.topic,
                'subject': s.subject.name if s.subject else None,
                'status': s.status,
                'exercise_count': s.exercises.count(),
                'scheduled_for': s.scheduled_for.isoformat() if s.scheduled_for else None,
                'created_at': s.created_at.isoformat()
            }
            for s in sessions
        ]
        return Response(data)
    
    @action(detail=False, methods=['post'])
    def generate(self, request):
        """
        Génère une nouvelle session de révision personnalisée.
        Body optionnel: { "subject_id": 1, "topic": "Fractions" }
        """
        subject_id = request.data.get('subject_id')
        topic = request.data.get('topic')
        
        session = generate_revision_session(request.user, topic=topic, subject_id=subject_id)
        
        return Response({
            'id': session.id,
            'topic': session.topic,
            'subject': session.subject.name if session.subject else None,
            'summary': session.summary,
            'exercise_count': session.exercises.count(),
            'exercises': [
                {
                    'id': ex.id,
                    'type': ex.type,
                    'question': ex.question[:100] + '...' if len(ex.question) > 100 else ex.question,
                    'difficulty': ex.difficulty
                }
                for ex in session.exercises.all()
            ]
        }, status=status.HTTP_201_CREATED)
    
    def retrieve(self, request, pk=None):
        """
        Détail d'une session de révision
        """
        try:
            session = RevisionSession.objects.prefetch_related('exercises', 'subject').get(
                id=pk, student=request.user
            )
        except RevisionSession.DoesNotExist:
            return Response({'error': 'Session introuvable'}, status=status.HTTP_404_NOT_FOUND)
        
        return Response({
            'id': session.id,
            'topic': session.topic,
            'subject': session.subject.name if session.subject else None,
            'summary': session.summary,
            'status': session.status,
            'exercises_completed': session.exercises_completed,
            'exercises_correct': session.exercises_correct,
            'scheduled_for': session.scheduled_for.isoformat() if session.scheduled_for else None,
            'created_at': session.created_at.isoformat(),
            'completed_at': session.completed_at.isoformat() if session.completed_at else None,
            'exercises': [
                {
                    'id': ex.id,
                    'type': ex.type,
                    'type_display': ex.get_type_display(),
                    'question': ex.question,
                    'options': ex.options if ex.type == 'qcm' else None,
                    'difficulty': ex.difficulty,
                    'points': ex.points
                }
                for ex in session.exercises.all()
            ]
        })
    
    @action(detail=True, methods=['post'])
    def start(self, request, pk=None):
        """Démarrer une session de révision"""
        try:
            session = RevisionSession.objects.get(id=pk, student=request.user)
        except RevisionSession.DoesNotExist:
            return Response({'error': 'Session introuvable'}, status=status.HTTP_404_NOT_FOUND)
        
        session.status = 'in_progress'
        session.save()
        
        return Response({'status': 'Session démarrée', 'session_id': session.id})
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """
        Marquer une session comme terminée.
        Body: { "exercises_completed": 5, "exercises_correct": 4 }
        """
        try:
            session = RevisionSession.objects.get(id=pk, student=request.user)
        except RevisionSession.DoesNotExist:
            return Response({'error': 'Session introuvable'}, status=status.HTTP_404_NOT_FOUND)
        
        exercises_completed = request.data.get('exercises_completed', 0)
        exercises_correct = request.data.get('exercises_correct', 0)
        
        session = complete_revision_session(session, exercises_completed, exercises_correct)
        
        return Response({
            'status': 'Session terminée',
            'session_id': session.id,
            'exercises_completed': session.exercises_completed,
            'exercises_correct': session.exercises_correct,
            'success_rate': round((exercises_correct / exercises_completed * 100), 1) if exercises_completed > 0 else 0
        })
