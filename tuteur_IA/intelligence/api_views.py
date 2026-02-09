# intelligence/api_views.py
# ViewSets pour l'API REST

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Student, Conversation, Message
from .serializers import (
    StudentSerializer,
    ConversationSerializer,
    ConversationListSerializer,
    MessageSerializer,
    PasswordResetSerializer,
    DashboardSerializer
)
from .student_service import get_dashboard_data
from .lesson_service import get_curriculum_tree, get_lesson_detail
from .brain_ai import suzi_repond_ai_first


class StudentViewSet(viewsets.ModelViewSet):
    """API pour gérer les étudiants"""
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get_permissions(self):
        # Permettre la création de compte et reset mdp sans auth
        if self.action in ['create', 'password_reset']:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get', 'patch', 'put'])
    def me(self, request):
        """Obtenir ou modifier le profil de l'utilisateur connecté"""
        if request.method in ['PATCH', 'PUT']:
            try:
                # Debug print
                print(f"PATCH/PUT Profile data: {request.data}")
                serializer = self.get_serializer(request.user, data=request.data, partial=(request.method == 'PATCH'))
                if not serializer.is_valid():
                    print(f"Serializer errors: {serializer.errors}")
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
                
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                print(f"Exception in me update: {e}")
                import traceback
                traceback.print_exc()
                return Response({'detail': f'Erreur serveur: {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        """Obtenir les données du tableau de bord"""
        dashboard_data = get_dashboard_data(request.user)
        # On utilise le serializer juste pour valider la structure si besoin,
        # ou on retourne directement les données
        return Response(dashboard_data)
        
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def password_reset(self, request):
        """Demande de réinitialisation de mot de passe"""
        serializer = PasswordResetSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            # TODO: Implémenter l'envoi d'email réel
            # Pour l'instant on simule le succès
            return Response({
                'status': 'success', 
                'message': f'Un lien de réinitialisation a été envoyé à {email}'
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ConversationViewSet(viewsets.ModelViewSet):
    """API pour gérer les conversations"""
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ConversationListSerializer
        return ConversationSerializer
    
    def get_queryset(self):
        """Retourner uniquement les conversations de l'utilisateur"""
        return Conversation.objects.filter(student=self.request.user)
    
    def perform_create(self, serializer):
        """Associer l'utilisateur connecté à la conversation"""
        serializer.save(student=self.request.user)
    
    @action(detail=True, methods=['post'])
    def ask(self, request, pk=None):
        """Poser une question à Suzi dans cette conversation"""
        conversation = self.get_object()
        question = request.data.get('question', '')
        
        if not question:
            return Response(
                {'error': 'Question vide'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Sauvegarder le message utilisateur
        user_message = Message.objects.create(
            conversation=conversation,
            role='user',
            content=question
        )
        
        # Obtenir réponse de Suzi (IA)
        classe = request.user.classe_actuelle
        response_data = suzi_repond_ai_first(question, classe)
        
        # Sauvegarder la réponse
        assistant_message = Message.objects.create(
            conversation=conversation,
            role='assistant',
            content=response_data.get('reponse', ''),
            metadata=response_data
        )
        
        # Mettre à jour le titre de la conversation si c'est le premier message
        if conversation.messages.count() == 2:  # user + assistant
            # Titre basé sur la première question
            title = question[:50] + '...' if len(question) > 50 else question
            conversation.title = title
            conversation.save()
        
        return Response({
            'user_message': MessageSerializer(user_message).data,
            'assistant_message': MessageSerializer(assistant_message).data,
            'conversation': ConversationSerializer(conversation).data
        })
    
    @action(detail=True, methods=['delete'])
    def clear(self, request, pk=None):
        """Effacer tous les messages d'une conversation"""
        conversation = self.get_object()
        conversation.messages.all().delete()
        return Response({'status': 'Messages effacés'})


class CurriculumViewSet(viewsets.ViewSet):
    """
    API pour consulter le programme scolaire.
    En lecture seule pour les étudiants.
    """
    permission_classes = [IsAuthenticated] # Ou AllowAny si on veut que ce soit public
    
    @action(detail=False, methods=['get'])
    def tree(self, request):
        """Récupérer l'arborescence complète"""
        tree = get_curriculum_tree(student=request.user)
        return Response(tree)
        
    @action(detail=True, methods=['get'])
    def lesson(self, request, pk=None):
        """Détail d'une leçon spécifique"""
        lesson = get_lesson_detail(pk, user_level=request.user.niveau_scolaire)
        if not lesson:
             return Response({'error': 'Leçon introuvable'}, status=status.HTTP_404_NOT_FOUND)
             
        return Response(lesson)
