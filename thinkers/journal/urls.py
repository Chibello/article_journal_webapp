from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
from journal.views import editorial_board_flatpage

app_name = 'journal'

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('about/', views.about, name='about'),
    path('editorial-board/', views.editorial_board, name='editorial_board'),
    path('issues/', views.issues, name='issues'),
    path('issues/<int:pk>/', views.issue_detail, name='issue_detail'),
    path('articles/<int:pk>/download/<str:file_type>/', views.download_article, name='download_article'),

    path('articles/', views.articles, name='articles'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
    path('articles/<int:pk>/download/<str:file_type>/', views.download_article, name='download_article'),
    path('submission/', views.submission, name='submission'),
    path('submission/success/', views.submission_success, name='submission_success'),
    path('contact/', views.contact, name='contact'),
    
    # Admin URLs
    path('manage/articles/', views.manage_articles, name='manage_articles'),
    path('manage/articles/upload/', views.upload_article, name='upload_article'),
    path('manage/articles/<int:pk>/edit/', views.edit_article, name='edit_article'),
    path('manage/articles/<int:pk>/delete/', views.delete_article, name='delete_article'),
    path('manage/issues/', views.manage_issues, name='manage_issues'),

    ##-------new urls----##
    path('about/', views.about, name='about'),
    path('editorial-board/', views.editorial_board, name='editorial_board'),
    path('submission/', views.submission, name='submission'),
    #path('current-paper/<int:pk>/', views.current_paper, name='current_paper'),
    path('current-paper/', views.current_paper, name='current_paper'),

    path('contact/', views.contact, name='contact'),
    path('articles/', views.articles, name='articles'),
    path('articles/<int:pk>/view/<str:file_type>/', views.view_article_file, name='view_article_file'),
    path('articles/<int:pk>/download/<str:file_type>/', views.download_article_file, name='download_article_file'),
    path('articles/<int:pk>/view/<str:file_type>/', views.view_article_file, name='view_article_file'),
    path('articles/<int:pk>/download/<str:file_type>/', views.download_article_file, name='download_article_file'),
    path('board/', views.board, name='board'),
    path('editorial-board/', editorial_board_flatpage, name='editorial_board'),
    path('editorial-board/', views.editorial_board_flatpage, name='editorial_board'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

