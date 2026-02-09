# test_phase5.py
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from intelligence.models import (
    Student, Subject, Badge, StudentBadge, 
    WeeklyChallenge, StudentChallenge
)
from datetime import date, timedelta

class GamificationModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student = Student.objects.create_user(
            username='teststudent',
            password='testpassword123',
            points=50,
            streak_days=3
        )
        self.client.force_authenticate(user=self.student)
        
        # Create badges
        self.badge1 = Badge.objects.create(
            name='Test Badge',
            description='Test description',
            icon='🏆',
            category='mastery',
            rarity='common',
            points_required=100
        )
        
        # Create challenge
        today = date.today()
        self.challenge = WeeklyChallenge.objects.create(
            title='Test Challenge',
            description='Test challenge desc',
            target_exercises=5,
            target_correct=3,
            reward_points=50,
            start_date=today - timedelta(days=1),
            end_date=today + timedelta(days=6)
        )
        
    def test_get_badges(self):
        """Test de récupération des badges"""
        response = self.client.get('/api/v1/gamification/badges/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Badges Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('earned', response.data)
        self.assertIn('available', response.data)
        
    def test_get_challenges(self):
        """Test de récupération des défis"""
        response = self.client.get('/api/v1/gamification/challenges/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Challenges Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Test Challenge')
        
    def test_join_challenge(self):
        """Test d'inscription à un défi"""
        response = self.client.post(f'/api/v1/gamification/{self.challenge.id}/join/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(StudentChallenge.objects.filter(
            student=self.student, 
            challenge=self.challenge
        ).exists())
        
    def test_leaderboard(self):
        """Test du classement"""
        response = self.client.get('/api/v1/gamification/leaderboard/')
        
        if response.status_code != status.HTTP_200_OK:
            self.fail(f"Leaderboard Error {response.status_code}: {response.content.decode()}")
            
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('leaderboard', response.data)
        self.assertIn('my_rank', response.data)
        
    def test_gamification_profile(self):
        """Test du profil gamification"""
        response = self.client.get('/api/v1/gamification/profile/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['points'], 50)
        self.assertEqual(response.data['streak_days'], 3)
