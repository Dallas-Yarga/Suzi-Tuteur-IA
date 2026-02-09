# intelligence/models.py
# Modèles de données pour Suzi API

from django.contrib.auth.models import AbstractUser
from django.db import models


class Student(AbstractUser):
    """
    Étudiant étendu avec informations scolaires
    """
    first_name = models.CharField(max_length=150, blank=True, verbose_name="Prénom")
    last_name = models.CharField(max_length=150, blank=True, verbose_name="Nom")
    
    niveau_scolaire = models.CharField(
        max_length=20,
        default='decouverte',
        help_text="Niveau d'abstraction: decouverte, bases, intermediaire, avance"
    )
    classe_actuelle = models.CharField(
        max_length=50,
        blank=True,
        help_text="Classe actuelle (CP, CE1, 6ème, etc.)"
    )
    date_naissance = models.DateField(null=True, blank=True)
    
    # Infos Parent / Tuteur
    parent_email = models.EmailField(blank=True, null=True, help_text="Email du parent/tuteur")
    parent_phone = models.CharField(max_length=20, blank=True, help_text="Téléphone du parent/tuteur")
    
    # Gamification & Suivi
    avatar = models.CharField(max_length=50, default='default', help_text="Avatar de l'élève (emoji ou url)")
    avatar_image = models.ImageField(upload_to='avatars/', null=True, blank=True, help_text="Image personnalisée")
    points = models.IntegerField(default=0, help_text="Points d'apprentissage")
    streak_days = models.IntegerField(default=0, help_text="Jours consécutifs d'apprentissage")
    last_activity = models.DateTimeField(null=True, blank=True)
    
    preferences = models.JSONField(
        default=dict,
        help_text="Préférences utilisateur (thème, notifications, etc.)"
    )
    
    class Meta:
        db_table = 'students'
        verbose_name = 'Étudiant'
        verbose_name_plural = 'Étudiants'
    
    def __str__(self):
        return f"{self.username} ({self.classe_actuelle or 'Niveau non défini'})"


class Conversation(models.Model):
    """
    Conversation entre un étudiant et Suzi
    """
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='conversations',
        verbose_name='Étudiant'
    )
    title = models.CharField(
        max_length=200,
        default="Nouvelle conversation",
        help_text="Titre de la conversation"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'conversations'
        ordering = ['-updated_at']
        verbose_name = 'Conversation'
        verbose_name_plural = 'Conversations'
    
    def __str__(self):
        return f"{self.title} - {self.student.username}"


class Message(models.Model):
    """
    Message dans une conversation
    """
    ROLE_CHOICES = [
        ('user', 'Utilisateur'),
        ('assistant', 'Assistant'),
    ]
    
    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages',
        verbose_name='Conversation'
    )
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        help_text="Rôle de l'émetteur du message"
    )
    content = models.TextField(verbose_name='Contenu')
    metadata = models.JSONField(
        default=dict,
        help_text="Métadonnées (niveau, sujet, concept, etc.)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'messages'
        ordering = ['created_at']
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
    
    def __str__(self):
        preview = self.content[:50] + '...' if len(self.content) > 50 else self.content
        return f"[{self.role}] {preview}"


class ProgressionCP(models.Model):
    """
    Progression spécifique pour le module CP (Gamification)
    """
    CATEGORY_CHOICES = [
        ('counting', 'Comptage 🔢'),
        ('addition', 'Addition ➕'),
        ('subtraction', 'Soustraction ➖'),
        ('letter', 'Lettres 🔤'),
        ('word', 'Mots 📖'),
        ('story', 'Histoires 📚'),
        ('story', 'Histoires 📚'),
        ('emission', 'Émission 🎙️'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='progression_cp',
        verbose_name='Élève'
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        verbose_name='Catégorie'
    )
    stars = models.IntegerField(
        default=0,
        verbose_name='Étoiles ⭐'
    )
    exercises_completed = models.IntegerField(
        default=0,
        verbose_name='Exercices terminés'
    )
    last_played = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'progression_cp'
        unique_together = ('student', 'category')
        verbose_name = 'Progression CP'
        verbose_name_plural = 'Progressions CP'

    def __str__(self):
        return f"{self.student.username} - {self.category}: {self.stars}⭐"


class Subject(models.Model):
    """Matière scolaire (Maths, Français, etc.)"""
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, default='📚')
    color = models.CharField(max_length=7, default='#3B82F6')
    order = models.IntegerField(default=0)

    class Meta:
        db_table = 'subjects'
        ordering = ['order', 'name']
        verbose_name = 'Matière'

    def __str__(self):
        return self.name


class SchoolLevel(models.Model):
    """Niveau scolaire (CP1, CM2, 6ème, etc.)"""
    CYCLE_CHOICES = [
        ('prescolaire', 'Préscolaire'),
        ('primaire', 'Primaire'),
        ('college', 'Collège'),
        ('lycee', 'Lycée'),
    ]
    name = models.CharField(max_length=50)
    cycle = models.CharField(max_length=20, choices=CYCLE_CHOICES)
    order = models.IntegerField(default=0)

    class Meta:
        db_table = 'school_levels'
        ordering = ['order']
        verbose_name = 'Niveau Scolaire'

    def __str__(self):
        return f"{self.name} ({self.get_cycle_display()})"


class Lesson(models.Model):
    """Leçon du programme officiel"""
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='lessons')
    level = models.ForeignKey(SchoolLevel, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    chapter = models.CharField(max_length=200, blank=True)
    explanation = models.TextField(help_text="Contenu principal de la leçon")
    explanation_simplified = models.TextField(blank=True, help_text="Version simplifiée pour petits niveaux")
    audio_url = models.URLField(blank=True, help_text="Lien vers le fichier audio TTS")
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'lessons'
        ordering = ['order', 'title']
        verbose_name = 'Leçon'

    def __str__(self):
        return f"{self.title} ({self.level.name})"


class LessonExample(models.Model):
    """Exemple illustratif pour une leçon"""
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='examples')
    content = models.TextField()
    image_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        db_table = 'lesson_examples'
        ordering = ['order']
        verbose_name = 'Exemple de leçon'

    def __str__(self):
        return f"Exemple pour {self.lesson.title}"


class StudentLesson(models.Model):
    """
    Suivi de la progression par leçon.
    Une leçon est considérée comme "terminée" si l'élève a réussi au moins un exercice.
    """
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='completed_lessons')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='students_completed')
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'student_lessons'
        unique_together = ('student', 'lesson')
        verbose_name = 'Leçon terminée'
        verbose_name_plural = 'Leçons terminées'

    def __str__(self):
        return f"{self.student.username} - {self.lesson.title} (Terminée)"


class Exercise(models.Model):
    """Exercice (QCM, Vrai/Faux, réponse courte, problème)"""
    TYPE_CHOICES = [
        ('qcm', 'QCM'),
        ('true_false', 'Vrai/Faux'),
        ('short_answer', 'Réponse courte'),
        ('problem', 'Problème'),
    ]
    DIFFICULTY_CHOICES = [
        ('easy', 'Facile'),
        ('medium', 'Moyen'),
        ('hard', 'Difficile'),
    ]
    
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, null=True, blank=True, related_name='exercises')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exercises')
    level = models.ForeignKey(SchoolLevel, on_delete=models.CASCADE, related_name='exercises')
    
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')
    question = models.TextField(help_text="Énoncé de l'exercice")
    options = models.JSONField(default=list, blank=True, help_text="Options pour QCM: ['A', 'B', 'C', 'D']")
    correct_answer = models.TextField(help_text="Réponse correcte")
    explanation = models.TextField(blank=True, help_text="Explication de la correction")
    points = models.IntegerField(default=10)
    is_ai_generated = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'exercises'
        ordering = ['-created_at']
        verbose_name = 'Exercice'

    def __str__(self):
        return f"{self.get_type_display()}: {self.question[:50]}..."


class StudentExerciseResult(models.Model):
    """Résultat d'un exercice par un élève"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='exercise_results')
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name='results')
    answer = models.TextField()
    is_correct = models.BooleanField()
    time_spent = models.IntegerField(default=0, help_text="Temps en secondes")
    points_earned = models.IntegerField(default=0)
    feedback = models.TextField(blank=True, help_text="Feedback personnalisé de l'IA")
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'student_exercise_results'
        ordering = ['-completed_at']
        verbose_name = 'Résultat exercice'

    def __str__(self):
        status = "✓" if self.is_correct else "✗"
        return f"{self.student.username} - {status} - {self.exercise.question[:30]}..."


class StudentAnalytics(models.Model):
    """
    Analytiques de l'élève pour les révisions intelligentes.
    Mise à jour automatiquement après chaque exercice.
    """
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='analytics')
    weak_topics = models.JSONField(default=list, help_text="Sujets où l'élève a des difficultés")
    strong_topics = models.JSONField(default=list, help_text="Sujets maîtrisés")
    average_response_time = models.FloatField(default=0, help_text="Temps moyen de réponse en secondes")
    total_exercises = models.IntegerField(default=0)
    correct_exercises = models.IntegerField(default=0)
    correct_rate = models.FloatField(default=0, help_text="Taux de réussite (0-100)")
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'student_analytics'
        verbose_name = 'Analytiques élève'
        verbose_name_plural = 'Analytiques élèves'

    def __str__(self):
        return f"Analytics de {self.student.username} - {self.correct_rate:.1f}% réussite"


class RevisionSession(models.Model):
    """Session de révision personnalisée générée par l'IA"""
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('in_progress', 'En cours'),
        ('completed', 'Terminée'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='revision_sessions')
    topic = models.CharField(max_length=200)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    exercises = models.ManyToManyField(Exercise, blank=True, related_name='revision_sessions')
    summary = models.TextField(blank=True, help_text="Résumé personnalisé généré par l'IA")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    exercises_completed = models.IntegerField(default=0)
    exercises_correct = models.IntegerField(default=0)
    scheduled_for = models.DateField(null=True, blank=True, help_text="Date de révision prévue")
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'revision_sessions'
        ordering = ['-created_at']
        verbose_name = 'Session de révision'

    def __str__(self):
        return f"Révision {self.topic} - {self.student.username} ({self.get_status_display()})"


class Badge(models.Model):
    """Badge de récompense"""
    CATEGORY_CHOICES = [
        ('streak', 'Régularité'),
        ('mastery', 'Maîtrise'),
        ('speed', 'Rapidité'),
        ('explorer', 'Exploration'),
        ('helper', 'Entraide'),
    ]
    
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🏆')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    points_required = models.IntegerField(default=0, help_text="Points minimum pour débloquer")
    condition = models.JSONField(default=dict, help_text="Conditions pour obtenir le badge")
    rarity = models.CharField(max_length=20, default='common', choices=[
        ('common', 'Commun'),
        ('rare', 'Rare'),
        ('epic', 'Épique'),
        ('legendary', 'Légendaire'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'badges'
        ordering = ['category', 'points_required']
        verbose_name = 'Badge'

    def __str__(self):
        return f"{self.icon} {self.name} ({self.get_rarity_display()})"


class StudentBadge(models.Model):
    """Badges obtenus par un élève"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='badges')
    badge = models.ForeignKey(Badge, on_delete=models.CASCADE, related_name='holders')
    earned_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'student_badges'
        unique_together = ['student', 'badge']
        ordering = ['-earned_at']
        verbose_name = 'Badge élève'

    def __str__(self):
        return f"{self.student.username} - {self.badge.name}"


class WeeklyChallenge(models.Model):
    """Défi hebdomadaire"""
    STATUS_CHOICES = [
        ('active', 'Actif'),
        ('completed', 'Terminé'),
        ('expired', 'Expiré'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, null=True, blank=True)
    target_exercises = models.IntegerField(default=10, help_text="Nombre d'exercices à compléter")
    target_correct = models.IntegerField(default=7, help_text="Nombre de bonnes réponses requises")
    reward_points = models.IntegerField(default=100)
    reward_badge = models.ForeignKey(Badge, on_delete=models.SET_NULL, null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'weekly_challenges'
        ordering = ['-start_date']
        verbose_name = 'Défi hebdo'

    def __str__(self):
        return f"Défi: {self.title} ({self.start_date} - {self.end_date})"


class StudentChallenge(models.Model):
    """Participation d'un élève à un défi"""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='challenges')
    challenge = models.ForeignKey(WeeklyChallenge, on_delete=models.CASCADE, related_name='participants')
    exercises_completed = models.IntegerField(default=0)
    exercises_correct = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'student_challenges'
        unique_together = ['student', 'challenge']
        ordering = ['-joined_at']

    def __str__(self):
        status = "✓" if self.is_completed else f"{self.exercises_completed}/{self.challenge.target_exercises}"
        return f"{self.student.username} - {self.challenge.title}: {status}"



