# tuteur_IA/api_urls.py
# Routes pour l'API REST

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from intelligence.api_views import StudentViewSet, ConversationViewSet, CurriculumViewSet
from intelligence.exercise_views import ExerciseViewSet
from intelligence.revision_views import RevisionViewSet
from intelligence.gamification_views import GamificationViewSet

# Router pour les viewsets
router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')
router.register(r'conversations', ConversationViewSet, basename='conversation')
router.register(r'curriculum', CurriculumViewSet, basename='curriculum')
router.register(r'exercises', ExerciseViewSet, basename='exercise')
router.register(r'revisions', RevisionViewSet, basename='revision')
router.register(r'gamification', GamificationViewSet, basename='gamification')

urlpatterns = [
    # Authentification JWT
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Routes des viewsets
    path('', include(router.urls)),
]
