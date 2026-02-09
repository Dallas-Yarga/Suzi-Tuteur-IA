# intelligence/exercise_service.py
"""
Service for exercise management:
- Automatic correction
- AI-based exercise generation
- Personalized feedback
"""
import re
from .models import Exercise, StudentExerciseResult, Subject, SchoolLevel, Student

def check_answer(exercise, student_answer):
    """
    Vérifie la réponse d'un élève et retourne le résultat.
    Adapté selon le type d'exercice.
    """
    correct_answer = exercise.correct_answer.strip().lower()
    student_answer_clean = student_answer.strip().lower()
    
    is_correct = False
    
    if exercise.type == 'qcm':
        # Pour QCM, on compare la lettre/option choisie
        is_correct = student_answer_clean == correct_answer
        
    elif exercise.type == 'true_false':
        # Pour Vrai/Faux, on accepte plusieurs variantes
        true_variants = ['vrai', 'v', 'true', '1', 'oui']
        false_variants = ['faux', 'f', 'false', '0', 'non']
        
        student_is_true = student_answer_clean in true_variants
        student_is_false = student_answer_clean in false_variants
        correct_is_true = correct_answer in true_variants
        
        if correct_is_true:
            is_correct = student_is_true
        else:
            is_correct = student_is_false
            
    elif exercise.type == 'short_answer':
        # Pour réponses courtes, on compare en ignorant accents et casse
        # On peut aussi accepter des variantes multiples séparées par |
        correct_variants = [v.strip().lower() for v in correct_answer.split('|')]
        
        # Vérification exacte
        if student_answer_clean in correct_variants:
            is_correct = True
        else:
            # Vérification "contient" pour les cas comme "ils sont" quand on attend "sont"
            # On vérifie si une des variantes correctes est incluse dans la réponse de l'élève
            # (en s'assurant que ce sont des mots entiers pour éviter les faux positifs)
            for variant in correct_variants:
                # Regex pour trouver le mot exact (ex: "sont" dans "ils sont", mais pas "son" dans "sont")
                if re.search(r'\b' + re.escape(variant) + r'\b', student_answer_clean):
                    is_correct = True
                    break
        
    elif exercise.type == 'problem':
        # Pour les problèmes, on extrait les nombres et compare
        # Extraction basique des nombres
        student_numbers = re.findall(r'-?\d+(?:\.\d+)?', student_answer_clean)
        correct_numbers = re.findall(r'-?\d+(?:\.\d+)?', correct_answer)
        
        if student_numbers and correct_numbers:
            # Compare le dernier nombre (généralement le résultat)
            try:
                is_correct = float(student_numbers[-1]) == float(correct_numbers[-1])
            except:
                is_correct = student_answer_clean == correct_answer
        else:
            is_correct = student_answer_clean == correct_answer
    
    return is_correct


def submit_exercise(student, exercise, answer, time_spent=0):
    """
    Soumet une réponse à un exercice et enregistre le résultat.
    """
    is_correct = check_answer(exercise, answer)
    points_earned = exercise.points if is_correct else 0
    
    # Générer le feedback
    if is_correct:
        feedback = f"Bravo ! C'est la bonne réponse. {exercise.explanation}" if exercise.explanation else "Bravo ! C'est correct !"
    else:
        feedback = f"Ce n'est pas la bonne réponse. La réponse correcte était : {exercise.correct_answer}"
        if exercise.explanation:
            feedback += f"\n\nExplication : {exercise.explanation}"
    
    # Enregistrer le résultat
    result = StudentExerciseResult.objects.create(
        student=student,
        exercise=exercise,
        answer=answer,
        is_correct=is_correct,
        time_spent=time_spent,
        points_earned=points_earned,
        feedback=feedback
    )
    
    # Mettre à jour les points de l'élève
    if is_correct:
        student.points += points_earned
        student.save()
    
    # Mettre à jour la progression des défis
    from .gamification_service import update_challenge_progress
    update_challenge_progress(
        student, 
        exercises_done=1, 
        correct=1 if is_correct else 0,
        subject=exercise.subject
    )
    
    return result


def get_exercises_by_filter(level_id=None, subject_id=None, difficulty=None, exercise_type=None, limit=10):
    """
    Récupère des exercices selon les filtres spécifiés.
    """
    queryset = Exercise.objects.all()
    
    if level_id:
        queryset = queryset.filter(level_id=level_id)
    if subject_id:
        queryset = queryset.filter(subject_id=subject_id)
    if difficulty:
        queryset = queryset.filter(difficulty=difficulty)
    if exercise_type:
        queryset = queryset.filter(type=exercise_type)
    
    return queryset[:limit]


def get_recommended_exercises(student, limit=5):
    """
    Recommande des exercices basés sur les performances passées de l'élève.
    Priorise les sujets où l'élève a eu des difficultés.
    """
    # Récupérer les exercices ratés récemment
    failed_results = StudentExerciseResult.objects.filter(
        student=student,
        is_correct=False
    ).select_related('exercise__subject', 'exercise__level').order_by('-completed_at')[:20]
    
    # Identifier les sujets difficiles
    weak_subjects = {}
    for result in failed_results:
        subj_id = result.exercise.subject_id
        weak_subjects[subj_id] = weak_subjects.get(subj_id, 0) + 1
    
    # Trier par nombre d'échecs
    sorted_subjects = sorted(weak_subjects.items(), key=lambda x: x[1], reverse=True)
    
    # Récupérer des exercices de ces sujets que l'élève n'a pas encore faits
    completed_ids = StudentExerciseResult.objects.filter(student=student).values_list('exercise_id', flat=True)
    
    recommendations = []
    for subj_id, _ in sorted_subjects[:3]:
        exercises = Exercise.objects.filter(
            subject_id=subj_id
        ).exclude(id__in=completed_ids)[:limit//3 + 1]
        recommendations.extend(exercises)
    
    # Si pas assez de recommandations, compléter avec des exercices du niveau de l'élève
    if len(recommendations) < limit:
        # Trouver le niveau de l'élève
        try:
            level = SchoolLevel.objects.get(name=student.classe_actuelle)
            extra = Exercise.objects.filter(level=level).exclude(id__in=completed_ids).exclude(id__in=[e.id for e in recommendations])[:limit - len(recommendations)]
            recommendations.extend(extra)
        except SchoolLevel.DoesNotExist:
            pass
    
    return recommendations[:limit]


from .exercise_generator import ExerciseGenerator

def generate_exercise_with_ai(subject_id, level_id, exercise_type='qcm', topic=None):
    """
    Génère un exercice unique via ExerciseGenerator.
    """
    try:
        subject = Subject.objects.get(id=subject_id)
        level = SchoolLevel.objects.get(id=level_id)
    except (Subject.DoesNotExist, SchoolLevel.DoesNotExist):
        return None
    
    # Générer 1 exercice
    generated_list = ExerciseGenerator.generate(subject.name, level.name, count=1)
    
    if not generated_list:
        return None
    
    data = generated_list[0]
    
    # Créer en base
    exercise = Exercise.objects.create(
        subject=subject,
        level=level,
        type=data['type'],
        question=data['question'],
        options=data.get('options', []),
        correct_answer=data['correct_answer'],
        explanation=data.get('explanation', ''),
        points=data.get('points', 10),
        # is_ai_generated=True  # Champ à ajouter au modèle si nécessaire
    )
    
    return exercise


def generate_exercise_batch(subject, level, count=5):
    """
    Génère un lot d'exercices pour un sujet et niveau donnés.
    """
    generated_list = ExerciseGenerator.generate(subject.name, level.name, count=count)
    created_exercises = []
    
    for data in generated_list:
        exercise = Exercise.objects.create(
            subject=subject,
            level=level,
            type=data['type'],
            question=data['question'],
            options=data.get('options', []),
            correct_answer=data['correct_answer'],
            explanation=data.get('explanation', ''),
            points=data.get('points', 10)
        )
        created_exercises.append(exercise)
        
    return created_exercises
