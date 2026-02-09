# intelligence/cp_urls.py
# URLs pour le module CP et exercices hors ligne

from django.urls import path
from . import cp_views

urlpatterns = [
    path('', cp_views.index_cp, name='cp_index'),
    path('exercise/<str:category>/', cp_views.get_exercise, name='cp_exercise'),
    path('emissions/', cp_views.get_emissions_list, name='cp_emissions_list'),
    path('answer/', cp_views.submit_answer, name='cp_answer'),
    path('progress/', cp_views.get_progress, name='cp_progress'),
    path('complete_lesson/', cp_views.complete_lesson, name='cp_complete_lesson'),
    
    # Interface d'exercices hors ligne pour tous niveaux
    path('exercises/', cp_views.index_exercises_offline, name='exercises_offline'),
    
    # API Exercices hors ligne pour tous niveaux
    path('offline/<str:level>/<str:category>/', cp_views.get_offline_exercise, name='offline_exercise'),
    path('offline/levels/', cp_views.get_all_levels_info, name='offline_levels_info'),
    path('offline/categories/<str:level>/', cp_views.get_level_categories, name='offline_categories'),
]

