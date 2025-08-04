from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post, Comment, Like

class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')

    def test_post_creation(self):
        post = Post.objects.create(author=self.user, text="Test post")
        self.assertEqual(post.text, "Test post")
        self.assertEqual(post.author, self.user)