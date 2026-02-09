# intelligence/lesson_service.py
from .models import Lesson, Subject, SchoolLevel, Student

def get_curriculum_tree(student=None):
    """
    Récupère l'arborescence du programme scolaire.
    Si un étudiant est fourni, filtre par son niveau (classe_actuelle).
    Incorpore les statuts de déblocage.
    """
    tree = []
    subjects = Subject.objects.all().order_by('order')
    
    # Filtrer les niveaux selon l'élève
    if student and student.classe_actuelle:
        # Normaliser le nom de la classe pour la correspondance
        classe = student.classe_actuelle.upper().strip()
        levels = SchoolLevel.objects.filter(name__iexact=classe).order_by('order')
        
        # Si pas de correspondance exacte, essayer une recherche partielle
        if not levels.exists():
            levels = SchoolLevel.objects.filter(name__icontains=classe.replace(' ', '')).order_by('order')
        
        # Fallback: montrer tous les niveaux si toujours pas de match
        if not levels.exists():
            levels = SchoolLevel.objects.all().order_by('order')
    else:
        levels = SchoolLevel.objects.all().order_by('order')
    
    # Récupérer les leçons terminées par l'élève
    completed_lesson_ids = set()
    if student:
        completed_lesson_ids = set(
            student.completed_lessons.values_list('lesson_id', flat=True)
        )
    
    for level in levels:
        level_data = {
            'id': level.id,
            'name': level.name,
            'cycle': level.cycle,
            'subjects': []
        }
        
        for subject in subjects:
            # Récupérer les leçons pour ce niveau et cette matière
            lessons = Lesson.objects.filter(level=level, subject=subject).order_by('order')
            
            if lessons.exists():
                subject_lessons_data = []
                previous_lesson_completed = True # La première leçon est toujours débloquée
                
                for l in lessons:
                    is_completed = l.id in completed_lesson_ids
                    is_locked = not previous_lesson_completed
                    
                    # Cas particulier : Pour un nouvel utilisateur, la première leçon est débloquée
                    if not student: 
                        is_locked = False
                    elif not previous_lesson_completed:
                         # Si la précédente n'est pas finie, celle-ci est bloquée
                         is_locked = True
                    else:
                         # Sinon elle est débloquée
                         is_locked = False
                         
                    subject_lessons_data.append({
                        'id': l.id,
                        'title': l.title,
                        'chapter': l.chapter,
                        'is_completed': is_completed,
                        'is_locked': is_locked
                    })
                    
                    # Mettre à jour pour la prochaine itération
                    previous_lesson_completed = is_completed
                
                level_data['subjects'].append({
                    'id': subject.id,
                    'name': subject.name,
                    'icon': subject.icon,
                    'lessons': subject_lessons_data
                })
        
        # N'ajouter le niveau que s'il a des matières avec des leçons
        if level_data['subjects']:
            tree.append(level_data)
        
    return tree

from .models import StudentLesson

def check_lesson_completion(student, lesson):
    """
    Marque une leçon comme terminée si elle ne l'est pas déjà.
    Appelé après la réussite d'un exercice.
    """
    sl, created = StudentLesson.objects.get_or_create(
        student=student,
        lesson=lesson,
        defaults={'is_completed': True}
    )
    if not created and not sl.is_completed:
        sl.is_completed = True
        sl.save()

def get_lessons_by_level_and_subject(level_id, subject_id):
    """Récupère les leçons détaillées pour un niveau et une matière donnés"""
    return Lesson.objects.filter(
        level_id=level_id, 
        subject_id=subject_id
    ).prefetch_related('examples').order_by('order')

def get_lesson_detail(lesson_id, user_level=None):
    """
    Récupère le détail d'une leçon.
    Adapte le contenu (simplifié) si l'utilisateur est d'un petit niveau.
    """
    try:
        lesson = Lesson.objects.prefetch_related('examples').get(id=lesson_id)
        
        # Logique simplifiée pour déterminer si on montre la version simple ou complète
        # Par défaut complèt, sauf si demandé explicitement ou petit niveau détecté
        is_simple_mode = False
        if user_level in ['prescolaire', 'primaire'] and lesson.explanation_simplified:
             is_simple_mode = True
             
        return {
            'id': lesson.id,
            'title': lesson.title,
            'chapter': lesson.chapter,
            'content': lesson.explanation_simplified if is_simple_mode else lesson.explanation,
            'is_simplified': is_simple_mode,
            'has_audio': bool(lesson.audio_url),
            'audio_url': lesson.audio_url,
            'examples': [
                {
                    'content': ex.content,
                    'image': ex.image_url
                } for ex in lesson.examples.all()
            ]
        }
    except Lesson.DoesNotExist:
        return None
