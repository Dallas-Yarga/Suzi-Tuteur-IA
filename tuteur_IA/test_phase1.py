# test_phase1.py
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from intelligence.models import Student

class StudentModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student_data = {
            'username': 'teststudent',
            'password': 'testpassword123',
            'first_name': 'Test',
            'last_name': 'Student',
            'niveau_scolaire': 'intermediaire',
            'classe_actuelle': 'CM2',
            'parent_email': 'parent@example.com'
        }
        self.student = Student.objects.create_user(**self.student_data)
        self.client.force_authenticate(user=self.student)
        
    def test_student_registration(self):
        """Test de l'inscription d'un nouvel élève"""
        self.client.logout()
        url = '/api/v1/students/'
        data = {
            'username': 'newuser',
            'password': 'newpassword123',
            'first_name': 'New',
            'last_name': 'User',
            'niveau_scolaire': 'bases',
            'classe_actuelle': 'CE1',
            'parent_email': 'newparent@example.com'
        }
        response = self.client.post(url, data, format='json')
        if response.status_code != status.HTTP_201_CREATED:
            self.fail(f"Registration Error {response.status_code}: {response.content.decode()}")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Student.objects.count(), 2)
        
    def test_dashboard_access(self):
        """"Test de l'accès au tableau de bord"""
        url = '/api/v1/students/dashboard/'
        response = self.client.get(url)
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Dashboard Error {response.status_code}: {response.content.decode()}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
    def test_password_reset(self):
        """Test de la demande de réinitialisation de mot de passe"""
        self.client.logout()
        url = '/api/v1/students/password_reset/'
        data = {'email': 'parent@example.com'}
        response = self.client.post(url, data, format='json')
        if response.status_code != status.HTTP_200_OK:
             self.fail(f"Password Reset Error {response.status_code}: {response.content.decode()}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
