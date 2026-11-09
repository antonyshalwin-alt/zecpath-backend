from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

    

class Employer(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name="employer_profile"
    )
    company_name = models.CharField(max_length=200)
    company_description = models.TextField(blank=True)

    def __str__(self):
        return self.company_name



class Candidate(models.Model):
    user = models.OneToOneField(
      User, 
      on_delete=models.CASCADE, 
      related_name="candidate_profile"  
    )
    resume = models.FileField(
        upload_to="resumes/", blank=True
    )
    skills = models.TextField(blank=True)

    def __str__(self):
        return self.user.name



class Job(models.Model):
    employer = models.ForeignKey(
        Employer,
        on_delete=models.CASCADE,
        related_name="jobs",
        null=True,
        blank=True
    )
    title = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    


class Application(models.Model):
    candidate = models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE,
        related_name="applications",
        null=True,
        blank=True
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        default="Applied",
        choices=[
            ("Applied", "Applied"),
            ("Shortlisted", "Shortlisted"),
            ("Rejected", "Rejected"),
            ("Hired", "Hired"),
        ]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["candidate", "job"],
                name="unique_candidate_job_application"
            )
        ]

    def __str__(self):
        return f"{self.candidate or "Unassigned"} - {self.job}"