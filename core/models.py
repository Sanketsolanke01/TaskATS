from django.db import models

# Create your models here.
from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=255)
    skills_required = models.TextField()

    def __str__(self):
        return self.title


class Candidate(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    skills = models.TextField()

    def __str__(self):
        return self.name


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)


class Notification(models.Model):
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)