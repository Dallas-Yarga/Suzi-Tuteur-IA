# intelligence/views.py
# Vues Django pour le tuteur intelligent Suzi

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

from .brain_ai import suzi_repond_ai_first
from .knowledge.base import NIVEAUX, CLASSE_TO_NIVEAU


def index(request):
    """
    Page d'accueil - Interface de chat avec Suzi
    """
    context = {
        "niveaux": NIVEAUX,
        "classes": list(CLASSE_TO_NIVEAU.keys()),
    }
    return render(request, "index.html", context)


@csrf_exempt
@require_http_methods(["POST"])
def ask(request):
    """
    API endpoint pour poser une question à Suzi.
    
    Reçoit:
    - question: str (la question de l'élève)
    - classe: str (optionnel, la classe de l'élève)
    
    Retourne:
    - JSON avec la réponse de Suzi
    """
    try:
        data = json.loads(request.body)
        question = data.get("question", "").strip()
        classe = data.get("classe", None)
        
        if not question:
            return JsonResponse({
                "success": False,
                "error": "Veuillez poser une question."
            }, status=400)
        
        # Appeler le cerveau de Suzi (version AI-First)
        result = suzi_repond_ai_first(question, classe)
        
        return JsonResponse(result)
    
    except json.JSONDecodeError:
        return JsonResponse({
            "success": False,
            "error": "Format JSON invalide."
        }, status=400)
    except Exception as e:
        return JsonResponse({
            "success": False,
            "error": f"Erreur: {str(e)}"
        }, status=500)


def get_niveaux(request):
    """
    API endpoint pour obtenir la liste des niveaux disponibles.
    """
    return JsonResponse({
        "niveaux": NIVEAUX
    })


def get_subjects(request):
    """
    API endpoint pour obtenir la liste des matières disponibles.
    """
    subjects = get_available_subjects()
    return JsonResponse({
        "subjects": subjects
    })


def get_classes(request):
    """
    API endpoint pour obtenir la liste des classes disponibles.
    """
    return JsonResponse({
        "classes": CLASSE_TO_NIVEAU
    })


# Legacy endpoints pour la compatibilité
def get_concepts_list(request):
    """
    API endpoint pour obtenir la liste des concepts disponibles.
    Maintenu pour la compatibilité arrière.
    """
    from .knowledge import KNOWLEDGE_BASE
    
    all_concepts = {}
    for subject_key, subject_data in KNOWLEDGE_BASE.items():
        for concept_name, concept_data in subject_data["concepts"].items():
            all_concepts[f"{subject_key}.{concept_name}"] = {
                "nom": concept_data.get("nom", concept_name),
                "symbole": concept_data.get("symbole", ""),
                "keywords": concept_data.get("keywords", []),
                "categorie": concept_data.get("categorie", ""),
                "matiere": subject_data["nom"]
            }
    
    return JsonResponse({
        "concepts": all_concepts
    })


def api_test(request):
    """
    Page de test pour les API (Phases 1-5)
    """
    return render(request, "api_test.html")

