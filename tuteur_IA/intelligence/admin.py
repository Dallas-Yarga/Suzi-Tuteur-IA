# intelligence/admin.py
# Configuration de l'interface d'administration Django

from django.contrib import admin
from .models import Student, Conversation, Message


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'niveau_scolaire', 'classe_actuelle', 'date_joined']
    list_filter = ['niveau_scolaire', 'classe_actuelle']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['title', 'student', 'created_at', 'updated_at']
    list_filter = ['created_at']
    search_fields = ['title', 'student__username']
    
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['conversation', 'role', 'content_preview', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['content']
    
    def content_preview(self, obj):
        return obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
    content_preview.short_description = 'Contenu'
