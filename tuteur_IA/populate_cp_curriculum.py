
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.models import Subject, SchoolLevel, Lesson, LessonExample

def populate_cp():
    print("Mise à jour du programme CP...")
    
    # 1. Récupérer les niveaux
    cp1 = SchoolLevel.objects.get(name='CP1')
    cp2 = SchoolLevel.objects.get(name='CP2')
    
    # 2. Supprimer les anciennes leçons pour repartir sur une base propre
    print("Suppression des anciennes leçons CP...")
    Lesson.objects.filter(level__in=[cp1, cp2]).delete()
    
    # 3. Créer les matières spécifiques
    # On garde les couleurs cohérentes avec Maths/Français/SVT
    calcul, _ = Subject.objects.get_or_create(
        name='Calcul', 
        defaults={'icon': '🔢', 'color': '#3B82F6', 'order': 1} # Bleu comme Maths
    )
    langage, _ = Subject.objects.get_or_create(
        name='Langage', 
        defaults={'icon': '🗣️', 'color': '#EF4444', 'order': 2} # Rouge comme Français
    )
    edd, _ = Subject.objects.get_or_create(
        name='EDD', 
        defaults={'icon': '🌿', 'color': '#10B981', 'order': 3} # Vert comme SVT
    )
    
    print(f"Matières créées/récupérées : {calcul}, {langage}, {edd}")
    
    # 4. Peupler les leçons
    
    # --- CP1 ---
    
    # Calcul CP1
    lessons_calcul_cp1 = [
        {'title': 'Compter jusqu\'à 10', 'chapter': 'Nombres', 'content': 'Apprenons à compter : 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 !'},
        {'title': 'Comparer les quantités', 'chapter': 'Nombres', 'content': 'Plus grand ou plus petit ? Il y a plus de pommes ou d\'oranges ?'},
        {'title': 'L\'addition simple', 'chapter': 'Calcul', 'content': '1 + 1 = 2. Ajouter, c\'est mettre ensemble.'},
        {'title': 'Les formes géométriques', 'chapter': 'Géométrie', 'content': 'Le carré, le rond, le triangle.'},
    ]
    
    for l in lessons_calcul_cp1:
        Lesson.objects.create(level=cp1, subject=calcul, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_calcul_cp1.index(l)+1)
        
    # Langage CP1
    lessons_langage_cp1 = [
        {'title': 'L\'alphabet', 'chapter': 'Lecture', 'content': 'A, B, C, D, E... Chantons l\'alphabet !'},
        {'title': 'Les voyelles (a, e, i, o, u, y)', 'chapter': 'Lecture', 'content': 'Les voyelles sont les lettres qui chantent.'},
        {'title': 'Les syllabes (ba, be, bi, bo, bu)', 'chapter': 'Lecture', 'content': 'B + A = BA. M + O = MO.'},
        {'title': 'Je me présente', 'chapter': 'Expression', 'content': 'Bonjour, je m\'appelle... J\'ai ... ans.'},
    ]
    
    for l in lessons_langage_cp1:
        Lesson.objects.create(level=cp1, subject=langage, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_langage_cp1.index(l)+1)

    # EDD CP1
    lessons_edd_cp1 = [
        {'title': 'La poubelle et le tri', 'chapter': 'Environnement', 'content': 'Les déchets vont à la poubelle. Le papier dans la poubelle jaune.'},
        {'title': 'L\'eau est précieuse', 'chapter': 'Environnement', 'content': 'Il ne faut pas laisser couler l\'eau quand on se lave les mains.'},
        {'title': 'Prendre soin des plantes', 'chapter': 'Nature', 'content': 'Les plantes ont besoin d\'eau et de soleil.'},
    ]
    
    for l in lessons_edd_cp1:
        Lesson.objects.create(level=cp1, subject=edd, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_edd_cp1.index(l)+1)


    # --- CP2 ---
    
    # Calcul CP2
    lessons_calcul_cp2 = [
        {'title': 'Compter jusqu\'à 100', 'chapter': 'Nombres', 'content': 'Après 10, il y a 11, 12... jusqu\'à 100 !'},
        {'title': 'L\'addition avec retenue', 'chapter': 'Calcul', 'content': 'Comment additionner des grands nombres ?'},
        {'title': 'La soustraction simple', 'chapter': 'Calcul', 'content': 'Enlever, c\'est soustraire. 5 - 2 = 3.'},
        {'title': 'Lire l\'heure', 'chapter': 'Mesures', 'content': 'La petite aiguille indique les heures.'},
    ]
    
    for l in lessons_calcul_cp2:
        Lesson.objects.create(level=cp2, subject=calcul, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_calcul_cp2.index(l)+1)

    # Langage CP2
    lessons_langage_cp2 = [
        {'title': 'Les sons complexes (ou, on, an)', 'chapter': 'Lecture', 'content': 'O + U = OU. O + N = ON.'},
        {'title': 'Lire une phrase', 'chapter': 'Lecture', 'content': 'Le chat dort sur le lit.'},
        {'title': 'Le nom et le verbe', 'chapter': 'Grammaire', 'content': 'Le nom désigne une chose, le verbe désigne une action.'},
        {'title': 'Raconter une histoire', 'chapter': 'Expression', 'content': 'Il était une fois...'},
    ]
    
    for l in lessons_langage_cp2:
        Lesson.objects.create(level=cp2, subject=langage, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_langage_cp2.index(l)+1)

    # EDD CP2
    lessons_edd_cp2 = [
        {'title': 'Les aliments locaux', 'chapter': 'Consommation', 'content': 'Manger des fruits et légumes d\'ici, c\'est bon pour la planète.'},
        {'title': 'Les animaux de la forêt', 'chapter': 'Nature', 'content': 'Le cerf, le sanglier, l\'écureuil habitent dans la forêt.'},
        {'title': 'Économiser l\'énergie', 'chapter': 'Environnement', 'content': 'Éteindre la lumière quand on sort d\'une pièce.'},
    ]
    
    for l in lessons_edd_cp2:
        Lesson.objects.create(level=cp2, subject=edd, title=l['title'], chapter=l['chapter'], explanation=l['content'], explanation_simplified=l['content'], order=lessons_edd_cp2.index(l)+1)
        
    print("Programme CP mis à jour avec succès !")

if __name__ == '__main__':
    populate_cp()
