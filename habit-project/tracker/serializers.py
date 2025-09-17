from rest_framework import serializers
from .models import Habit, ClimbingSession, Route, GymSession, Exercise, ChessSession, Game

class HabitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habit
        fields = ['id', 'habit_name', 'streak', 'count', 'last_completed']
        read_only_fields = ['user']

class RouteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Route
        fields = ['id', 'grade', 'attempts', 'climb_notes']

class ClimbingSessionSerializer(serializers.ModelSerializer):
    routes = RouteSerializer(many=True, read_only=True)

    class Meta:
        model = ClimbingSession
        fields = ['id', 'user', 'date', 'duration', 'location', 'comments', 'routes']
        read_only_fields = ['user']

class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = ['id', 'name', 'sets', 'reps', 'weight', 'ex_notes']

class GymSessionSerializer(serializers.ModelSerializer):
    exercises = ExerciseSerializer(many=True, read_only=True)

    class Meta:
        model = GymSession
        fields = ['id', 'user', 'date', 'duration', 'comments', 'exercises']
        read_only_fields = ['user']

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ['id', 'initial_elo', 'final_elo', 'result', 'opening', 
                 'colour', 'game_notes']

class ChessSessionSerializer(serializers.ModelSerializer):
    games = GameSerializer(many=True, read_only=True)

    class Meta:
        model = ChessSession
        fields = ['id', 'user', 'date', 'duration', 'comments', 
                 'total_games', 'games']
        read_only_fields = ['user']