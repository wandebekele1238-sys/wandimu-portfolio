from django.db import models

class Project(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()


    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True
    )


    technology = models.CharField(
        max_length=200
    )


    github_link = models.URLField(
        blank=True
    )


    live_link = models.URLField(
        blank=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return self.title
class About(models.Model):

    name = models.CharField(max_length=100)

    profile_image = models.ImageField(
        upload_to='profile/'
    )

    bio = models.TextField()

    education = models.TextField()

    experience = models.TextField()

    email = models.EmailField()

    phone = models.CharField(
        max_length=20
    )

    location = models.CharField(
        max_length=100
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.name
    
class Skill(models.Model):

    name = models.CharField(max_length=100)

    percentage = models.IntegerField(
        help_text="Enter skill level from 0 to 100"
    )

    icon = models.CharField(
        max_length=50,
        blank=True,
        help_text="Example: bi-code-slash"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.name
    
class ContactMessage(models.Model):

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    subject = models.CharField(
        max_length=200
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.name
    
class Resume(models.Model):

    title = models.CharField(
        max_length=200,
        default="My Resume"
    )

    cv_file = models.FileField(
        upload_to='resume/'
    )

    education = models.TextField()

    experience = models.TextField()

    certifications = models.TextField(
        blank=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.title