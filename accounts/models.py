from django.contrib.auth.models import AbstractUser
from django.db import models
# models.py

class User(AbstractUser):
    ROLE_CHOICES =(
        ('career','Career Seeker'),
        ('job','Job Seeker'),
        ('employer','Employer'),
    )
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    
    

    def __str__(self):
        return self.nom
class Domaine(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

class Metier(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()
    competences = models.TextField()  # Stocker en JSON ou séparé par virgules
    domaine = models.ForeignKey(Domaine, on_delete=models.CASCADE, related_name='metiers')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

class Question(models.Model):
    texte = models.CharField(max_length=255)
    ordre = models.IntegerField(default=0)

    def __str__(self):
        return self.texte

class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    label = models.CharField(max_length=255)
    domaines = models.ManyToManyField(Domaine)  # Relation M2M

    def __str__(self):
        return self.label

class Reponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    option = models.ForeignKey(Option, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
