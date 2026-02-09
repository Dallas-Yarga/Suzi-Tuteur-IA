# test_phase3.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from intelligence.models import Student, Subject, SchoolLevel, Exercise, StudentExerciseResult

class ExerciseModuleTests(TestCase):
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
        self.exercise_qcm = Exercise.objects.create(
            subject=self.subject_math,
            level=self.level_cm2,
            type='qcm',
            question='Combien font 2 + 2 ?',
            options=['3', '4', '5', '6'],
            correct_answer='4',
            explanation='2 + 2 = 4',
            points=10
        )
        
        self.exercise_tf = Exercise.objects.create(
            subject=self.subject_math,
            level=self.level_cm2,
            type='true_false',
            question='Le cercle a des côtés.',
            correct_answer='faux',
            explanation='Le cercle n\'a pas de côtés, c\'est une courbe fermée.',
            points=5
        )
        
    def test_list_exercises(self):
        """Test de la liste des exercices"""
        response = self.client.get('/api/v1/exercises/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"List Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        
    def test_get_exercise_detail(self):
        """Test du détail d'un exercice"""
        response = self.client.get(f'/api/v1/exercises/{self.exercise_qcm.id}/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Detail Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['question'], 'Combien font 2 + 2 ?')
        self.assertEqual(response.data['options'], ['3', '4', '5', '6'])
        
    def test_submit_correct_answer(self):
        """Test de soumission d'une réponse correcte"""
        response = self.client.post(
            f'/api/v1/exercises/{self.exercise_qcm.id}/submit/',
            {'answer': '4', 'time_spent': 10},
            format='json'
        )
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Submit Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['is_correct'])
        self.assertEqual(response.data['points_earned'], 10)
        
        # Verify result was saved
        self.assertEqual(StudentExerciseResult.objects.count(), 1)
        result = StudentExerciseResult.objects.first()
        self.assertTrue(result.is_correct)
        
    def test_submit_wrong_answer(self):
        """Test de soumission d'une réponse incorrecte"""
        response = self.client.post(
            f'/api/v1/exercises/{self.exercise_qcm.id}/submit/',
            {'answer': '3', 'time_spent': 5},
            format='json'
        )
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.data['is_correct'])
        self.assertEqual(response.data['points_earned'], 0)
        self.assertIn('4', response.data['correct_answer'])
        
    def test_true_false_exercise(self):
        """Test d'un exercice Vrai/Faux"""
        response = self.client.post(
            f'/api/v1/exercises/{self.exercise_tf.id}/submit/',
            {'answer': 'faux'},
            format='json'
        )
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['is_correct'])
        
    def test_recommended_exercises(self):
        """Test des exercices recommandés"""
        response = self.client.get('/api/v1/exercises/recommended/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Recommended Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_exercise_history(self):
        """Test de l'historique des exercices"""
        # First submit an exercise
        self.client.post(
            f'/api/v1/exercises/{self.exercise_qcm.id}/submit/',
            {'answer': '4'},
            format='json'
        )
        
        response = self.client.get('/api/v1/exercises/history/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertTrue(response.data[0]['is_correct'])
