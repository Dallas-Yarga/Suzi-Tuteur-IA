# intelligence/gamification_views.py
"""
API ViewSet for Gamification module
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .gamification_service import (
    get_student_badges,
    get_available_badges,
    check_and_award_badges,
    get_student_challenges,
    join_challenge,
    get_leaderboard,
    get_student_rank,
    auto_generate_weekly_challenges
)


class GamificationViewSet(viewsets.ViewSet):
    """
    API pour la gamification (badges, défis, classement)
    """
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def badges(self, request):
        """
        Liste des badges de l'élève connecté
        """
        earned = get_student_badges(request.user)
        available = get_available_badges(request.user)
        
        return Response({
            'earned': earned,
            'available': available,
            'total_earned': len(earned),
            'total_available': len(available)
        })
    
    @action(detail=False, methods=['post'])
    def check_badges(self, request):
        """
        Vérifie et attribue les nouveaux badges gagnés
        """
        new_badges = check_and_award_badges(request.user)
        
        return Response({
            'new_badges': new_badges,
            'count': len(new_badges)
        })
    
    @action(detail=False, methods=['get'])
    def challenges(self, request):
        """
        Liste des défis de la semaine et progression.
        Génère automatiquement des défis s'il n'en existe pas.
        """
        challenges = get_student_challenges(request.user)
        
        # Si aucun défi actif, en générer automatiquement
        if not challenges:
            auto_generate_weekly_challenges()
            challenges = get_student_challenges(request.user)
        
        return Response({'active': challenges})
    
    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        """
        Rejoindre un défi
        """
        participation = join_challenge(request.user, pk)
        
        if not participation:
            return Response(
                {'error': 'Défi introuvable'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        return Response({
            'status': 'Inscrit au défi',
            'challenge_id': pk
        })
    
    @action(detail=False, methods=['get'])
    def leaderboard(self, request):
        """
        Classement des meilleurs élèves
        """
        limit = int(request.query_params.get('limit', 10))
        leaderboard = get_leaderboard(limit=limit)
        my_rank = get_student_rank(request.user)
        
        return Response({
            'leaderboard': leaderboard,
            'my_rank': my_rank
        })
    
    @action(detail=False, methods=['get'])
    def profile(self, request):
        """
        Profil gamification complet de l'élève
        """
        user = request.user
        badges = get_student_badges(user)
        rank = get_student_rank(user)
        
        return Response({
            'username': user.username,
            'avatar': user.avatar,
            'avatar_image': request.build_absolute_uri(user.avatar_image.url) if user.avatar_image else None,
            'points': user.points,
            'streak_days': user.streak_days,
            'badge_count': len(badges),
            'recent_badges': badges[:5],
            'rank': rank
        })
