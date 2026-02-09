# intelligence/cp_service.py
# Logique métier pour le module CP

from .knowledge import cp_content
from .models import ProgressionCP, Student

def get_exercise_by_category(category):
    """
    Récupère un exercice aléatoire pour une catégorie donnée.
    """
    if category == 'counting':
        return cp_content.get_counting_exercise()
    elif category == 'addition':
        return cp_content.get_addition_exercise()
    elif category == 'subtraction':
        return cp_content.get_subtraction_exercise()
    elif category == 'letter':
        return cp_content.get_letter_exercise()
    elif category == 'vowel':
        return cp_content.get_vowel_exercise()
    elif category == 'syllable':
        return cp_content.get_syllable_exercise()
    elif category == 'family':
        return cp_content.get_family_exercise()
    elif category == 'word':
        return cp_content.get_word_exercise()
    elif category == 'story':
        return cp_content.get_story_exercise()
    elif category == 'emission':
        return cp_content.get_emission_exercise()
    # CE1 EXTENSION
    elif category == 'counting_100':
        return cp_content.get_counting_100_exercise()
    elif category == 'multiplication':
        return cp_content.get_multiplication_exercise()
    elif category == 'addition_100':
        return cp_content.get_addition_100_exercise()
    else:
        return None

def get_exercise_by_category_with_params(category, params=None):
    if category == 'emission' and params and params.get('emission_id'):
        return cp_content.get_emission_exercise(params.get('emission_id'))
    return get_exercise_by_category(category)

def get_emissions_list_meta():
    return cp_content.get_emissions_list()

def check_answer(user, category, exercise_data, answer_value):
    """
    Vérifie la réponse et met à jour la progression si l'utilisateur est connecté.
    """
    is_correct = str(answer_value) == str(exercise_data.get('correct_value'))
    
    stars_earned = 0
    new_total_stars = 0
    
    if is_correct:
        stars_earned = 1
        # Mise à jour DB si utilisateur connecté
        if user.is_authenticated:
            progression, created = ProgressionCP.objects.get_or_create(
                student=user,
                category=category
            )
            progression.stars += stars_earned
            progression.exercises_completed += 1
            progression.save()
            new_total_stars = progression.stars
    
    return {
        "correct": is_correct,
        "correct_value": exercise_data.get('correct_value'),
        "message": exercise_data.get('success_message') if is_correct else "Essaie encore ! Tu vas y arriver ! 💪",
        "stars_earned": stars_earned,
        "total_stars": new_total_stars
    }

def get_student_progress(user):
    """
    Récupère le résumé de la progression pour l'élève.
    """
    if not user.is_authenticated:
        return {}
    
    progress = ProgressionCP.objects.filter(student=user)
    return {p.category: p.stars for p in progress}
