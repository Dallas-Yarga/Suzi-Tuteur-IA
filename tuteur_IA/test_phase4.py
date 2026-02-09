# test_phase4.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from intelligence.models import (
    Student, Subject, SchoolLevel, Exercise, 
    StudentExerciseResult, StudentAnalytics, RevisionSession
)

class RevisionModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # Create user
        self.student = Student.objects.create_user(
            username='teststudent',
            password='testpassword123',
            niveau_scolaire='intermediaire',
            classe_actuelle='CM2'
        )
        self.client.force_authenticate(user=self.student)
        
        # Create base data
        self.level_cm2 = SchoolLevel.objects.create(name='CM2', cycle='primaire', order=1)
        self.subject_math = Subject.objects.create(name='Maths', order=1)
        
        # Create exercises
        self.exercise1 = Exercise.objects.create(
            subject=self.subject_math,
            level=self.level_cm2,
            type='qcm',
            question='Test question 1',
            options=['A', 'B', 'C'],
            correct_answer='A',
            points=10
        )
        self.exercise2 = Exercise.objects.create(
            subject=self.subject_math,
            level=self.level_cm2,
            type='qcm',
            question='Test question 2',
            options=['X', 'Y', 'Z'],
            correct_answer='Y',
            points=10
        )
        
    def test_get_stats(self):
        """Test de récupération des statistiques"""
        response = self.client.get('/api/v1/revisions/stats/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Stats Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_exercises', response.data)
        self.assertIn('correct_rate', response.data)
        self.assertIn('weak_topics', response.data)
        
    def test_generate_revision_session(self):
        """Test de génération d'une session de révision"""
        response = self.client.post('/api/v1/revisions/generate/', {
            'subject_id': self.subject_math.id,
            'topic': 'Test révision'
        }, format='json')
        
        if response.status_code != status.HTTP_201_CREATED:
            self.fail(f"Generate Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('summary', response.data)
        self.assertEqual(response.data['topic'], 'Test révision')
        
    def test_pending_revisions(self):
        """Test des sessions de révision en attente"""
        # First generate a session
        self.client.post('/api/v1/revisions/generate/', {
            'topic': 'Maths basics'
        }, format='json')
        
        response = self.client.get('/api/v1/revisions/pending/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        
    def test_start_and_complete_session(self):
        """Test du démarrage et completion d'une session"""
        # Generate session
        gen_response = self.client.post('/api/v1/revisions/generate/', {}, format='json')
        session_id = gen_response.data['id']
        
        # Start session
        start_response = self.client.post(f'/api/v1/revisions/{session_id}/start/')
        self.assertEqual(start_response.status_code, status.HTTP_200_OK)
        
        # Complete session
        complete_response = self.client.post(f'/api/v1/revisions/{session_id}/complete/', {
            'exercises_completed': 3,
            'exercises_correct': 2
        }, format='json')
        
        self.assertEqual(complete_response.status_code, status.HTTP_200_OK)
        self.assertEqual(complete_response.data['exercises_completed'], 3)
        self.assertEqual(complete_response.data['exercises_correct'], 2)
        
    def test_analytics_updated_after_exercise(self):
        """Vérifie que les analytics sont créées après consultation des stats"""
        # Get stats (creates analytics)
        self.client.get('/api/v1/revisions/stats/')
        
        # Check analytics exists
        self.assertTrue(StudentAnalytics.objects.filter(student=self.student).exists())
