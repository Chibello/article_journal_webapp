from django.contrib import admin
from .models import BoardMember
from django.contrib import admin
from .models import Post

from django.contrib import admin
from django.db import models
from ckeditor.widgets import CKEditorWidget
from .models import Article



# Register your models here.
from django.contrib import admin
from .models import Issue, Article, EditorialBoard, SubmissionGuideline

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('volume', 'number', 'year', 'special_issue', 'published_date')
    list_filter = ('year', 'special_issue')
    search_fields = ('special_issue_title',)
    date_hierarchy = 'published_date'

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'issue', 'date_submitted', 'status', 'views', 'downloads')
    list_filter = ('status', 'issue')
    search_fields = ('title', 'authors', 'abstract')
    date_hierarchy = 'date_submitted'
    readonly_fields = ('views', 'downloads')
    
    formfield = {
        models.TextField: {'widget': CKEditorWidget()},
    }


@admin.register(EditorialBoard)
class EditorialBoardAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'affiliation', 'order')
    list_editable = ('order',)
    list_filter = ('position',)

@admin.register(SubmissionGuideline)
class SubmissionGuidelineAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)

###########----------board members--------------############
@admin.register(BoardMember)
class BoardMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'email')
    list_filter = ('role',)
    search_fields = ('name', 'email')
    

