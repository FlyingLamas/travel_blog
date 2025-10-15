from . import views
from django.urls import path

urlpatterns = [
    path("", views.homepage, name = "home-page-name"),
    path("all_posts/", views.all_posts, name = "all-posts-name"),
    path("all_posts/<slug:slug>/", views.single_post, name = "single-post-name"),
]




