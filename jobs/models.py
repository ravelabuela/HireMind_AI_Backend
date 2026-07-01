from django.db import models
from accounts.models import User


class Job(models.Model):

    JOB_TYPE_CHOICES = (
        ('full-time', 'Full Time'),
        ('internship', 'Internship'),
        ('remote', 'Remote'),
    )

    hr = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='jobs'
    )

    title = models.CharField(max_length=255)

    company_name = models.CharField(max_length=255)

    location = models.CharField(max_length=255)

    salary = models.IntegerField()

    job_type = models.CharField(
        max_length=50,
        choices=JOB_TYPE_CHOICES
    )

    description = models.TextField()

    skills_required = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Application(models.Model):

    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    )

    candidate = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    resume = models.FileField(
        upload_to='resumes/'
    )

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='applied'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate.username} applied for {self.job.title}"