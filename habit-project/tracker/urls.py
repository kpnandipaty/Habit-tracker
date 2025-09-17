from rest_framework.routers import DefaultRouter
from django.urls import path, include
from . import views

router = DefaultRouter()
router.register(r'habits', views.HabitViewSet, basename='habit')
router.register(r'climbing-sessions', views.ClimbingSessionViewSet, basename='climbing-session')
router.register(r'routes', views.RouteViewSet, basename='route')
router.register(r'gym-sessions', views.GymSessionViewSet, basename='gym-session')
router.register(r'exercises', views.ExerciseViewSet, basename='exercise')
router.register(r'chess-sessions', views.ChessSessionViewSet, basename='chess-session')
router.register(r'games', views.GameViewSet, basename='game')

urlpatterns = [
    path('', include(router.urls)),
]