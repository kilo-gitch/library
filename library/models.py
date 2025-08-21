from django.db import models


class NewsItem(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    event_date = models.DateTimeField()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']  # Order news by latest first


class PastPaper(models.Model):
    course_name = models.CharField(max_length=255)
    year = models.IntegerField()
    exam_paper = models.CharField(max_length=255)
    file = models.FileField(upload_to='past_papers/')

    def __str__(self):
        return f"{self.course_name} {self.year} - {self.exam_paper}"


class MissingExamReport(models.Model):
    course = models.CharField(max_length=200)
    year = models.CharField(max_length=10)
    exam_paper = models.CharField(max_length=200)
    email = models.EmailField()
    submitted_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
        return f"{self.course} - {self.exam_paper} ({self.year})"
    
class Ebook(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    file = models.FileField(upload_to='ebooks/')
    image = models.ImageField(upload_to='ebooks/images/', null=True, blank=True) 
    uploaded_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.title


class LibrarianMessage(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='librarian_images/')
    message = models.TextField()

    def __str__(self):
        return self.name


class Community(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    number_of_items = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class RepositoryItem(models.Model):
    community = models.ForeignKey(Community, related_name="items", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    date_added = models.DateField(auto_now_add=True)
    file = models.FileField(upload_to='repository_items/')

    def __str__(self):
        return self.title



class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery_images/')

    def __str__(self):
        return f"Image {self.id}"
    

    

