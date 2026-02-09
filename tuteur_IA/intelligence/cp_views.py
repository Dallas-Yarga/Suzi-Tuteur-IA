# intelligence/cp_views.py
# Vues pour le module CP

from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
import json

from . import cp_service
from rest_framework.decorators import api_view
from rest_framework.response import Response

@ensure_csrf_cookie
def index_cp(request):
    """Page d'accueil du module CP (Kids Interface)"""
    return render(request, "cp_kids.html")

@ensure_csrf_cookie
def index_exercises_offline(request):
    """Page d'exercices hors ligne pour tous niveaux"""
    return render(request, "exercises_offline.html")

@api_view(['GET'])
def get_exercise(request, category):
    """
    API endpoint to get a random exercise for a category
    """
    emission_id = request.GET.get('id')
    
    if emission_id:
        exercise_data = cp_service.get_exercise_by_category_with_params(category, {'emission_id': emission_id})
    else:
        exercise_data = cp_service.get_exercise_by_category(category)
    
    if exercise_data:
        return Response(exercise_data)
    else:
        return Response({'error': 'Invalid category'}, status=400)

@api_view(['GET'])
def get_emissions_list(request):
    """
    API to get list of available emissions
    """
    emissions = cp_service.get_emissions_list_meta()
    return Response(emissions)

@require_http_methods(["POST"])
def submit_answer(request):
    """API pour valider une réponse"""
    try:
        data = json.loads(request.body)
        category = data.get('category')
        user_answer = data.get('answer')
        exercise_data = data.get('exercise_data') # On renvoie les données pour validation simple (sans état serveur complexe pour l'instant)
        
        # Note: Pour une sécurité maximale, on devrait stocker l'exercice en session ou cache
        # Mais pour des exercices CP aléatoires simples, on peut valider avec les données renvoyées
        
        result = cp_service.check_answer(request.user, category, exercise_data, user_answer)
        return JsonResponse(result)
        
    except json.JSONDecodeError:
        return JsonResponse({"error": "JSON invalide"}, status=400)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@require_http_methods(["GET"])
def get_progress(request):
    """API pour la progression"""
    progress = cp_service.get_student_progress(request.user)
    return JsonResponse({"progress": progress})

@require_http_methods(["POST"])
def complete_lesson(request):
    """API pour marquer une leçon comme terminée"""
    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"complete_lesson called. User: {request.user}, Authenticated: {request.user.is_authenticated}")
    
    if not request.user.is_authenticated:
        logger.warning("User not authenticated for complete_lesson")
        return JsonResponse({"error": "Non authentifié"}, status=401)
        
    try:
        data = json.loads(request.body)
        lesson_id = data.get('lesson_id')
        logger.info(f"Completing lesson_id: {lesson_id} for user: {request.user}")
        
        if not lesson_id:
            return JsonResponse({"error": "lesson_id requis"}, status=400)
            
        from .lesson_service import check_lesson_completion
        from .models import Lesson
        
        lesson = Lesson.objects.get(id=lesson_id)
        check_lesson_completion(request.user, lesson)
        logger.info(f"Lesson {lesson_id} marked as complete for {request.user}")
        
        return JsonResponse({"success": True, "message": "Leçon terminée !"})
        
    except Lesson.DoesNotExist:
        logger.error(f"Lesson {lesson_id} not found")
        return JsonResponse({"error": "Leçon introuvable"}, status=404)
    except Exception as e:
        logger.error(f"Error completing lesson: {e}")
        return JsonResponse({"error": str(e)}, status=500)


@api_view(['GET'])
def get_offline_exercise(request, level, category):
    """
    API pour obtenir un exercice hors ligne pour n'importe quel niveau
    Supporte CE2 -> Terminale
    """
    try:
        from .knowledge.exercise_generators import get_exercise_by_level_and_category, LEVEL_CATEGORIES
        
        exercise = get_exercise_by_level_and_category(level, category)
        return Response({
            'success': True,
            'exercise': exercise,
            'level': level,
            'category': category
        })
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=400)


@api_view(['GET'])
def get_level_categories(request, level):
    """
    API pour obtenir les catégories d'exercices disponibles pour un niveau
    """
    from .knowledge.exercise_generators import LEVEL_CATEGORIES
    
    categories = LEVEL_CATEGORIES.get(level, LEVEL_CATEGORIES.get('CE2'))
    return Response({
        'level': level,
        'categories': categories
    })


@api_view(['GET'])
def get_all_levels_info(request):
    """
    API pour obtenir les informations sur tous les niveaux et catégories
    """
    from .knowledge.exercise_generators import LEVEL_CATEGORIES
    
    return Response({
        'levels': LEVEL_CATEGORIES
    })

