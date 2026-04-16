from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.db import models
from tinymce.models import HTMLField

class Post(models.Model):
    content = HTMLField()

# Upload path functions
def pdf_upload_to(instance, filename):
    volume_folder = instance.issue.volume_folder_name() if instance.issue else 'unknown_volume'
    return f"articles/{volume_folder}/pdfs/{filename}"

def doc_upload_to(instance, filename):
    volume_folder = instance.issue.volume_folder_name() if instance.issue else 'unknown_volume'
    return f"articles/{volume_folder}/docs/{filename}"

class Issue(models.Model):
    volume = models.IntegerField()
    number = models.IntegerField()
    year = models.IntegerField()
    special_issue = models.BooleanField(default=False)
    special_issue_title = models.CharField(max_length=200, blank=True)
    published_date = models.DateField()
    cover_image = models.ImageField(upload_to='issues/covers/', blank=True, null=True)
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-year', '-volume', '-number']
        unique_together = ['volume', 'number']
    
    def __str__(self):
        if self.special_issue:
            return f"Volume {self.volume}, Special Issue: {self.special_issue_title} ({self.year})"
        return f"Volume {self.volume}, Number {self.number} ({self.year})"
    
    def get_absolute_url(self):
        return reverse('journal:issue_detail', kwargs={'pk': self.pk})
    
    def volume_folder_name(self):
        return f"Volume_{self.volume}"

class Article(models.Model):
    ARTICLE_STATUS = (
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('published', 'Published'),
    )
    
    title = models.TextField()
    authors = models.TextField()
    abstract = models.TextField(blank=True, null=True) 
    keywords = models.TextField()
    #title = models.CharField(max_length=300)
    #authors = models.CharField(max_length=500)
    #abstract = models.TextField()
    #keywords = models.CharField(max_length=200)
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='articles')
    
    pdf_file = models.FileField(upload_to=pdf_upload_to)
    doc_file = models.FileField(upload_to=doc_upload_to, blank=True, null=True)

    date_submitted = models.DateField(auto_now_add=True)
    date_accepted = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=ARTICLE_STATUS, default='submitted')
    views = models.PositiveIntegerField(default=0)
    downloads = models.PositiveIntegerField(default=0)
    file = models.FileField(upload_to='articles/', blank=True, null=True)
    
    class Meta:
        ordering = ['-date_submitted']
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('journal:article_detail', kwargs={'pk': self.pk})
    
    def increment_views(self):
        self.views += 1
        self.save()
    
    def increment_downloads(self):
        self.downloads += 1
        self.save()

class EditorialBoard(models.Model):
    POSITION_CHOICES = (
        ('editor_in_chief', 'Editor-in-Chief'),
        ('associate_editor', 'Associate Editor'),
        ('section_editor', 'Section Editor'),
        ('editorial_board', 'Editorial Board Member'),
        ('reviewer', 'Reviewer'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=50, choices=POSITION_CHOICES)
    affiliation = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='editorial_board/', blank=True, null=True)
    order = models.IntegerField(default=0)
    email = models.EmailField(blank=True)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.get_position_display()}"

class SubmissionGuideline(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title

##---- board members -----##

# journal/models.py
from django.db import models

class BoardMember(models.Model):
    ROLE_CHOICES = [
        ('chief_editor', 'Chief Editor'),
        ('editor', 'Editor'),
        ('secretary', 'Secretary'),
        ('member', 'Member'),
        ('consultant', 'Editorial Consultant'),
    ]

    name = models.CharField(max_length=100)
    occupation = models.CharField(max_length=200, blank=True, null=True)
    email = models.EmailField(max_length=225, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"

#######################

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
