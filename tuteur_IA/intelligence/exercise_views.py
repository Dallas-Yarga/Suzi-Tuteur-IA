# intelligence/exercise_views.py
"""
API ViewSet for Exercise module
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .exercise_service import (
    submit_exercise,
    get_exercises_by_filter,
    get_recommended_exercises,
    generate_exercise_with_ai,
    generate_exercise_batch
)
from .models import Exercise, StudentExerciseResult, Subject, SchoolLevel


class ExerciseViewSet(viewsets.ViewSet):
    """
    API pour gérer les exercices
    """
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """
        Liste des exercices avec filtres optionnels.
        Query params: level, subject, difficulty, type, limit
        """
        level_id = request.query_params.get('level')
        subject_id = request.query_params.get('subject')
        difficulty = request.query_params.get('difficulty')
        exercise_type = request.query_params.get('type')
        limit = int(request.query_params.get('limit', 10))
        
        exercises = get_exercises_by_filter(
            level_id=level_id,
            subject_id=subject_id,
            difficulty=difficulty,
            exercise_type=exercise_type,
            limit=limit
        )
        
        data = [
            {
                'id': ex.id,
                'type': ex.type,
                'type_display': ex.get_type_display(),
                'difficulty': ex.difficulty,
                'question': ex.question,
                'options': ex.options if ex.type == 'qcm' else None,
                'points': ex.points,
                'subject': ex.subject.name,
                'level': ex.level.name,
            }
            for ex in exercises
        ]
        
        return Response(data)
    
    def retrieve(self, request, pk=None):
        """
        Détail d'un exercice spécifique
        """
        try:
            exercise = Exercise.objects.select_related('subject', 'level').get(id=pk)
            data = {
                'id': exercise.id,
                'type': exercise.type,
                'type_display': exercise.get_type_display(),
                'difficulty': exercise.difficulty,
                'question': exercise.question,
                'options': exercise.options if exercise.type == 'qcm' else None,
                'points': exercise.points,
                'subject': exercise.subject.name,
                'level': exercise.level.name,
            }
            return Response(data)
        except Exercise.DoesNotExist:
            return Response({'error': 'Exercice introuvable'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'])
    def submit(self, request, pk=None):
        """
        Soumettre une réponse à un exercice.
        Body: { "answer": "...", "time_spent": 30 }
        """
        try:
            exercise = Exercise.objects.get(id=pk)
        except Exercise.DoesNotExist:
            return Response({'error': 'Exercice introuvable'}, status=status.HTTP_404_NOT_FOUND)
        
        answer = request.data.get('answer', '')
        time_spent = request.data.get('time_spent', 0)
        
        if not answer:
            return Response({'error': 'Réponse vide'}, status=status.HTTP_400_BAD_REQUEST)
        
        result = submit_exercise(request.user, exercise, answer, time_spent)
        
        # Mettre à jour la progression des défis
        from .gamification_service import update_challenge_progress
        update_challenge_progress(
            request.user, 
            exercises_done=1, 
            correct=1 if result.is_correct else 0,
            subject=exercise.subject
        )
        
        # Vérifier l'achèvement de la leçon (Déblocage de la suivante)
        if result.is_correct and exercise.lesson:
             from .lesson_service import check_lesson_completion
             check_lesson_completion(request.user, exercise.lesson)
             
        return Response({
            'is_correct': result.is_correct,
            'points_earned': result.points_earned,
            'correct_answer': exercise.correct_answer,
            'feedback': result.feedback,
            'total_points': request.user.points
        })
    
    @action(detail=False, methods=['get'])
    def recommended(self, request):
        """
        Exercices recommandés pour l'élève
        """
        limit = int(request.query_params.get('limit', 5))
        exercises = get_recommended_exercises(request.user, limit=limit)
        
        data = [
            {
                'id': ex.id,
                'type': ex.type,
                'type_display': ex.get_type_display(),
                'difficulty': ex.difficulty,
                'question': ex.question[:100] + '...' if len(ex.question) > 100 else ex.question,
                'points': ex.points,
                'subject': ex.subject.name,
            }
            for ex in exercises
        ]
        
        return Response(data)
    
    @action(detail=False, methods=['post'])
    def generate(self, request):
        """
        Générer de nouveaux exercices.
        Body: { "subject_id": 1, "level_id": 1 (optionnel), "count": 5 }
        """
        subject_id = request.data.get('subject_id')
        level_id = request.data.get('level_id')
        count = int(request.data.get('count', 5))
        
        # Si subject_id manque, on peut prendre une matière par défaut ou erreur
        if not subject_id and not request.data.get('subject_name'):
             # Tenter de trouver par nom
             pass

        try:
            if subject_id:
                subject = Subject.objects.get(id=subject_id)
            else:
                # Fallback: prendre Math
                subject = Subject.objects.filter(name__icontains="Math").first()
                if not subject:
                     return Response({'error': 'subject_id requis'}, status=status.HTTP_400_BAD_REQUEST)

            if level_id:
                level = SchoolLevel.objects.get(id=level_id)
            else:
                # Utiliser le niveau de l'élève
                level_name = request.user.classe_actuelle
                if not level_name:
                    return Response({'error': 'Niveau de l\'élève inconnu et level_id non fourni'}, status=status.HTTP_400_BAD_REQUEST)
                level = SchoolLevel.objects.get(name=level_name)
                
        except (Subject.DoesNotExist, SchoolLevel.DoesNotExist):
            return Response({'error': 'Sujet ou niveau introuvable'}, status=status.HTTP_404_NOT_FOUND)
        
        exercises = generate_exercise_batch(subject, level, count=count)
        
        data = [
            {
                'id': ex.id,
                'type': ex.type,
                'question': ex.question,
                'options': ex.options,
                'points': ex.points,
                'subject': ex.subject.name,
                'level': ex.level.name
            }
            for ex in exercises
        ]
        
        return Response(data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def history(self, request):
        """
        Historique des exercices complétés par l'élève
        """
        limit = int(request.query_params.get('limit', 20))
        results = StudentExerciseResult.objects.filter(
            student=request.user
        ).select_related('exercise__subject').order_by('-completed_at')[:limit]
        
        data = [
            {
                'exercise_id': r.exercise.id,
                'question': r.exercise.question[:50] + '...',
                'answer': r.answer,
                'is_correct': r.is_correct,
                'points_earned': r.points_earned,
                'time_spent': r.time_spent,
                'subject': r.exercise.subject.name,
                'completed_at': r.completed_at.isoformat()
            }
            for r in results
        ]
        
        return Response(data)
