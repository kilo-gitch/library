from django.db import models



class Lecture(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.CharField(max_length=100)  # Store the category of the lecture
    file = models.FileField(upload_to='lectures/')  # Store the file (PDF, PowerPoint, etc.)

    # New fields for external links
    youtube_url = models.URLField(blank=True, null=True, help_text="Link to a YouTube tutorial")
    other_info_url = models.URLField(blank=True, null=True, help_text="Link to other source of information")

    def __str__(self):
        return self.title



class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return f"Message from {self.name} ({self.email})"


class SurveyResponse(models.Model):
    # Personal Information
    gender_choices = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
        ('prefer-not-to-say', 'Prefer not to say')
    ]
    gender = models.CharField(max_length=20, choices=gender_choices)
    age_choices = [
        ('under-18', 'Under 18'),
        ('18-24', '18-24'),
        ('25-34', '25-34'),
        ('35-44', '35-44'),
        ('45-54', '45-54'),
        ('55-64', '55-64'),
        ('65-plus', '65+')
    ]
    age = models.CharField(max_length=20, choices=age_choices)
    course = models.CharField(max_length=100)
    education = models.CharField(max_length=100)
    access_mode = models.CharField(max_length=50)
    contact = models.CharField(max_length=50)

    # Service Satisfaction
    response = models.CharField(max_length=50)
    visit_frequency = models.CharField(max_length=50)
    non_regular_reasons = models.TextField(blank=True, null=True)
    collection_current = models.CharField(max_length=3)
    collection_relevancy = models.CharField(max_length=3)
    collection_sufficiency = models.CharField(max_length=3)
    services = models.CharField(max_length=50)
    circulation_services = models.IntegerField()
    circulation_comments = models.TextField(blank=True, null=True)

    # Further Suggestions
    suggestions = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Survey Response from {self.gender}, Age: {self.age}"




class Comment(models.Model):
    email = models.EmailField()
    admission_number = models.CharField(max_length=20)
    comment = models.TextField()

    def __str__(self):
        return f"Comment by {self.email} - {self.admission_number}"






    






