# intelligence/serializers.py
# Serializers pour l'API REST

from rest_framework import serializers
from .models import Student, Conversation, Message


class StudentSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Student"""
    password = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Student
        fields = [
            'id', 'username', 'email', 'password', 'first_name', 'last_name',
            'niveau_scolaire', 'classe_actuelle', 'date_naissance',
            'parent_email', 'parent_phone', 'avatar', 'avatar_image',
            'points', 'streak_days',
            'preferences', 'date_joined'
        ]
        read_only_fields = ['id', 'points', 'streak_days', 'date_joined']
    
    def create(self, validated_data):
        """Créer un nouvel étudiant avec mot de passe hashé"""
        password = validated_data.pop('password', None)
        student = Student(**validated_data)
        if password:
            student.set_password(password)
        student.save()
        return student

    def update(self, instance, validated_data):
        """Mettre à jour un étudiant avec gestion du mot de passe"""
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class PasswordResetSerializer(serializers.Serializer):
    """Serializer pour la demande de réinitialisation de mot de passe"""
    email = serializers.EmailField()


class DashboardSerializer(serializers.Serializer):
    """Serializer pour les données du dashboard"""
    # Ce serializer sert surtout à documenter la réponse, 
    # car les données sont construites manuellement dans la vue
    profile = serializers.DictField()
    recent_activities = serializers.ListField()
    recommendations = serializers.ListField()
    weak_topics = serializers.ListField()
    progress_cp = serializers.ListField(required=False)


class MessageSerializer(serializers.ModelSerializer):
    """Serializer  pour le modèle Message"""
    
    class Meta:
        model = Message
        fields = ['id', 'role', 'content', 'metadata', 'created_at']
        read_only_fields = ['id', 'created_at']


class ConversationSerializer(serializers.ModelSerializer):
    """Serializer pour le modèle Conversation"""
    messages = MessageSerializer(many=True, read_only=True)
    message_count = serializers.SerializerMethodField()
    last_message = serializers.SerializerMethodField()
    
    class Meta:
        model = Conversation
        fields = [
            'id', 'title', 'messages', 'message_count',
            'last_message', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_message_count(self, obj):
        """Nombre de messages dans la conversation"""
        return obj.messages.count()
    
    def get_last_message(self, obj):
        """Dernier message de la conversation"""
        last_msg = obj.messages.order_by('-created_at').first()
        if last_msg:
            return MessageSerializer(last_msg).data
        return None


class ConversationListSerializer(serializers.ModelSerializer):
    """Serializer léger pour la liste des conversations"""
    message_count = serializers.SerializerMethodField()
    last_message_preview = serializers.SerializerMethodField()
    
    class Meta:
        model = Conversation
        fields = [
            'id', 'title', 'message_count',
            'last_message_preview', 'updated_at'
        ]
    
    def get_message_count(self, obj):
        return obj.messages.count()
    
    def get_last_message_preview(self, obj):
        last_msg = obj.messages.order_by('-created_at').first()
        if last_msg:
            preview = last_msg.content[:100] + '...' if len(last_msg.content) > 100 else last_msg.content
            return {
                'role': last_msg.role,
                'preview': preview,
                'created_at': last_msg.created_at
            }
        return None
