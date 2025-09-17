from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    habit_name = models.CharField(max_length=100)
    created = models.DateTimeField(default=timezone.now)
    streak = models.IntegerField(default=0)
    count = models.IntegerField(default=0)
    last_completed = models.DateTimeField(null=True, blank=True)    


    def increment(self):
        self.count += 1
        current_time = timezone.now()
        if self.last_completed is not None:
            if current_time - self.last_completed < timezone.timedelta(days=1):
                self.streak += 1
            else:
                self.streak = 1
        self.last_completed = current_time
        self.save()

    def decrement(self):
        if self.count > 0:
            self.count -= 1
            self.save()


class Session(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    duration = models.IntegerField()
    comments = models.TextField(blank=True)

    class Meta:
        abstract = True

class ClimbingSession(Session):
    LOCATIONS = [
        ('bloc', 'bloc'),
        ('wall', 'wall'),
        ('DCU', 'DCU')
    ]

    location = models.CharField(max_length=100, choices=LOCATIONS)

class Route(models.Model):
    GRADES = [
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
    ]
    session = models.ForeignKey(ClimbingSession, on_delete=models.CASCADE, related_name='routes')
    grade = models.CharField(max_length=2, choices=GRADES)
    attempts = models.IntegerField(default=1)
    climb_notes = models.TextField(blank=True)

class GymSession(Session):
    pass

class Exercise(models.Model):
    session = models.ForeignKey(GymSession, on_delete=models.CASCADE, related_name='exercises')
    name = models.CharField(max_length=100)
    sets = models.IntegerField()
    reps = models.IntegerField()
    weight = models.FloatField()
    ex_notes = models.TextField(blank=True)

class ChessSession(Session):
    total_games = models.IntegerField(default=0)

class Game(models.Model):
    RESULTS = [
        ('win', 'Win'),
        ('loss', 'Loss'),
        ('draw', 'Draw'),
    ]
    
    COLOURS = [
        ('white', 'White'),
        ('black', 'Black'),
    ]

    session = models.ForeignKey(ChessSession, on_delete=models.CASCADE, related_name='games')
    initial_elo = models.IntegerField()
    final_elo = models.IntegerField()
    result = models.CharField(max_length=10, choices=RESULTS)
    opening = models.CharField(max_length=100)
    colour = models.CharField(max_length=10, choices=COLOURS)
    game_notes = models.TextField(blank=True)
    