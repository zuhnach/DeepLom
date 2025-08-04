from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.PostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:post_id>/comment/', views.CommentCreateView.as_view(), name='comment-create'),
    path('posts/<int:post_id>/like/', views.LikePostView.as_view(), name='like-post'),
    path('posts/<int:post_id>/unlike/', views.UnlikePostView.as_view(), name='unlike-post'),
]