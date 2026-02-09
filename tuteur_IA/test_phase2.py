# test_phase2.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from intelligence.models import Student, Subject, SchoolLevel, Lesson

class CurriculumModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # Create user
        self.student = Student.objects.create_user(
            username='teststudent',
            password='testpassword123',
            niveau_scolaire='CM2'
        )
        self.client.force_authenticate(user=self.student)
        
        # Create base data
        self.level_cm2 = SchoolLevel.objects.create(name='CM2', cycle='primaire', order=1)
        self.subject_math = Subject.objects.create(name='Maths', order=1)
        self.lesson1 = Lesson.objects.create(
            title='Test Lesson 1',
            chapter='Numeration',
            explanation='Content 1',
            subject=self.subject_math,
            level=self.level_cm2,
            order=1
        )
        
    def test_curriculum_tree(self):
        """Test de récupération de l'arborescence"""
        url = '/api/v1/curriculum/tree/'
        response = self.client.get(url)
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Tree Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.data
        self.assertTrue(len(data) > 0)
        self.assertEqual(data[0]['name'], 'CM2')
        self.assertEqual(data[0]['subjects'][0]['name'], 'Maths')
        self.assertEqual(data[0]['subjects'][0]['lessons'][0]['title'], 'Test Lesson 1')
        
    def test_lesson_detail(self):
        """Test du détail d'une leçon"""
        url = f'/api/v1/curriculum/{self.lesson1.id}/lesson/' # Route detail=True custom action
        response = self.client.get(url)
        
        if response.status_code != status.HTTP_200_OK:
             self.fail(f"Lesson Detail Error {response.status_code}: {response.content.decode()}")
             
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Lesson 1')
        self.assertEqual(response.data['content'], 'Content 1')
