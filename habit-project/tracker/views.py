from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Habit, ClimbingSession, Route, GymSession, Exercise, ChessSession, Game
from .serializers import (
    HabitSerializer, 
    ClimbingSessionSerializer,
    RouteSerializer,
    GymSessionSerializer,
    ExerciseSerializer,
    ChessSessionSerializer,
    GameSerializer
)

class HabitViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = HabitSerializer

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

class ClimbingSessionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ClimbingSessionSerializer

    def get_queryset(self):
        return ClimbingSession.objects.filter(user=self.request.user)

class GymSessionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = GymSessionSerializer

    def get_queryset(self):
        return GymSession.objects.filter(user=self.request.user)

class ChessSessionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ChessSessionSerializer

    def get_queryset(self):
        return ChessSession.objects.filter(user=self.request.user)

class RouteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = RouteSerializer

    def get_queryset(self):
        return Route.objects.filter(session__user=self.request.user)

class ExerciseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ExerciseSerializer

    def get_queryset(self):
        return Exercise.objects.filter(session__user=self.request.user)

class GameViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = GameSerializer

    def get_queryset(self):
        return Game.objects.filter(session__user=self.request.user)