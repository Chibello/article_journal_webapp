from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponse, FileResponse
from django.db.models import Q
from django.conf import settings
import os
from .models import Issue, Article, EditorialBoard, SubmissionGuideline
from .forms import ArticleSubmissionForm, SearchForm
from django.shortcuts import render
from .models import Issue, Article
from collections import defaultdict
from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from .models import BoardMember
from .forms import BoardMemberForm




#def index(request):
#    latest_issue = Issue.objects.first()
#   recent_articles = Article.objects.filter(status='published')[:6]
#    all_issues = Issue.objects.all()[:10]
#
#    context = {
#        'latest_issue': latest_issue,
#        'recent_articles': recent_articles,
#        'all_issues': all_issues,
#    }
#    return render(request, 'journal/index.html', context)

##---------bigninig of my views------##
 


#def index(request):
#    latest_issue = Issue.objects.order_by('-published_date').first()
#    all_issues = Issue.objects.order_by('-volume_number', '-issue_number')
#    recent_articles = Article.objects.order_by('-views')[:5]  # or however you get popular articles
#
#    context = {
 #       'latest_issue': latest_issue,
 #         'show_sidebar': True,  # <-- Show sidebars on index only
 #   }
#    return render(request, 'journal/index.html', context)
#
 #
 ##-------------let's experiment---------------------##

def index(request):
    latest_issue = Issue.objects.first()  # Gets the latest due to ordering
    recent_articles = Article.objects.filter(status='published')[:6]
    all_issues = Issue.objects.all()[:10]  # For the sidebar
    
    # Group issues by volume
    grouped_issues = defaultdict(list)
    for issue in all_issues:
        grouped_issues[issue.number].append(issue)

    # Sort the dictionary by volume number (desc)
    grouped_issues = dict(sorted(grouped_issues.items(), reverse=True))

    context = {
        'latest_issue': latest_issue,
        'recent_articles': recent_articles,
        'all_issues': all_issues,
        'grouped_issues': grouped_issues,
        'show_sidebar': True,  # <-- Show sidebars on index only
    }
    return render(request, 'journal/index.html', context)


    #------other viesw------------------#

def about(request):
    return render(request, 'journal/about.html')

def issues(request):
    issues_list = Issue.objects.all()
    context = {
        'issues': issues_list,
    }
    return render(request, 'journal/issues.html', context)

def issue_detail(request, pk):
    issue = get_object_or_404(Issue, pk=pk)
    articles = issue.articles.filter(status='published')
    
    context = {
        'issue': issue,
        'articles': articles,
    }
    return render(request, 'journal/issue_detail.html', context)

def articles(request):
    articles_list = Article.objects.filter(status='published')
    context = {
        'articles': articles_list,
    }
    return render(request, 'journal/articles.html', context)

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk, status='published')
    article.increment_views()
    
    context = {
        'article': article,
    }
    return render(request, 'journal/article_detail.html', context)

def download_article(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')
    article.increment_downloads()
    
    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.pdf"'
        return response
    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/msword')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.docx"'
        return response
    
    return HttpResponse("File not found", status=404)

def submission(request):
    guidelines = SubmissionGuideline.objects.all()
    
    if request.method == 'POST':
        form = ArticleSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.status = 'submitted'
            article.save()
            return redirect('journal:submission_success')
    else:
        form = ArticleSubmissionForm()
    
    context = {
        'guidelines': guidelines,
        'form': form,
    }
    return render(request, 'journal/submission.html', context)

def submission_success(request):
    return render(request, 'journal/submission_success.html')

def contact(request):
    return render(request, 'journal/contact.html')

##------------editorial board---------##
def editorial_board(request):
    roles = ['chief_editor', 'editor', 'secretary', 'member', 'consultant']
    board_members = {role: BoardMember.objects.filter(role=role) for role in roles}

    role_labels = {
        'chief_editor': 'Chief Editor',
        'editor': 'Editor',
        'secretary': 'Secretary',
        'member': 'Member',
        'consultant': 'Editorial Consultant',
    }
    context = {
        'board_members': board_members,
        'role_labels': role_labels,
    }
    return render(request, 'journal/editorial_board.html', context)

#def editorial_board(request):
#    editors = EditorialBoard.objects.filter(position__in=['editor_in_chief', 'associate_editor', 'section_editor'])
#    board_members = EditorialBoard.objects.filter(position='editorial_board')
#    reviewers = EditorialBoard.objects.filter(position='reviewer')
#    
#    context = {
#        'editors': editors,
#        'board_members': board_members,
#       'reviewers': reviewers,
#    }
#    return render(request, 'journal/editorial_board.html', context)

##------- adding new board member -----##
@staff_member_required  # ✅ Fixed decorator syntax — no colon!
def board(request):
    if request.method == 'POST':
        chief_editor_form = BoardMemberForm(request.POST, prefix='chief')
        editor_form = BoardMemberForm(request.POST, prefix='editor')
        consultor_form = BoardMemberForm(request.POST, prefix='consultor')

        if chief_editor_form.is_valid() and editor_form.is_valid() and consultor_form.is_valid():
            BoardMember.objects.create(
                name=chief_editor_form.cleaned_data['name'],
                email=chief_editor_form.cleaned_data['email'],
                occupation=chief_editor_form.cleaned_data['occupation'],
                role='Chief Editor'
            )
            BoardMember.objects.create(
                name=editor_form.cleaned_data['name'],
                email=editor_form.cleaned_data['email'],
                occupation=editor_form.cleaned_data['occupation'],
                role='Editor'
            )
            BoardMember.objects.create(
                name=consultor_form.cleaned_data['name'],
                email=consultor_form.cleaned_data['email'],
                occupation=consultor_form.cleaned_data['occupation'],
                role='Board of Consultors'
            )
            return redirect('editorial_board')
    else:
        chief_editor_form = BoardMemberForm(prefix='chief')
        editor_form = BoardMemberForm(prefix='editor')
        consultor_form = BoardMemberForm(prefix='consultor')

    context = {
        'chief_editor_form': chief_editor_form,
        'editor_form': editor_form,
        'consultor_form': consultor_form,
        'board_members': BoardMember.objects.all(),
        'roles': ['Chief Editor', 'Editor', 'Board of Consultors'],  # ✅ Add this to fix the template issue
    }
    return render(request, 'journal/board.html', context)


    
    #-------------Search form-----------#
    search_form = SearchForm()
    
    context = {
        'latest_issue': latest_issue,
        'recent_articles': recent_articles,
        'all_issues': all_issues,
        'search_form': search_form,
    }
    return render(request, 'journal/index.html', context)

def search(request):
    results = []
    query = None
    form = SearchForm()
    
    if 'query' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data['query']
            search_in = form.cleaned_data.get('search_in', 'title')
            
            if search_in == 'title':
                results = Article.objects.filter(
                    Q(title__icontains=query) | 
                    Q(abstract__icontains=query),
                    status='published'
                )
            elif search_in == 'author':
                results = Article.objects.filter(
                    authors__icontains=query,
                    status='published'
                )
            elif search_in == 'keyword':
                results = Article.objects.filter(
                    keywords__icontains=query,
                    status='published'
                )
    
    context = {
        'form': form,
        'query': query,
        'results': results,
    }
    return render(request, 'journal/search.html', context)

# .......Admin sections..............#

@login_required
@user_passes_test(lambda u: u.is_staff)
def manage_articles(request):
    articles = Article.objects.all()
    context = {
        'articles': articles,
    }
    return render(request, 'journal/admin/manage_articles.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def upload_article(request):
    if request.method == 'POST':
        form = ArticleSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            # Set the status to published if admin is uploading
            article.status = 'published'
            article.save()
            return redirect('journal:manage_articles')
    else:
        form = ArticleSubmissionForm()
    
    context = {
        'form': form,
        'title': 'Upload New Article',
    }
    return render(request, 'journal/admin/upload_article.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def edit_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        form = ArticleSubmissionForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect('journal:manage_articles')
    else:
        form = ArticleSubmissionForm(instance=article)
    
    context = {
        'form': form,
        'article': article,
        'title': 'Edit Article',
    }
    return render(request, 'journal/admin/upload_article.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def delete_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        # Delete associated files
        if article.pdf_file:
            article.pdf_file.delete()
        if article.doc_file:
            article.doc_file.delete()
        article.delete()
        return redirect('journal:manage_articles')
    
    context = {
        'article': article,
    }
    return render(request, 'journal/admin/delete_article.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff)
def manage_issues(request):
    issues = Issue.objects.all()
    context = {
        'issues': issues,
    }
    return render(request, 'journal/admin/manage_issues.html', context)

#----------------download view--------------------------------#

import os

def download_article(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')
    article.increment_downloads()

    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        if os.path.exists(file_path):
            response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{article.title}.pdf"'
            return response
    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        if os.path.exists(file_path):
            response = FileResponse(open(file_path, 'rb'), content_type='application/msword')
            response['Content-Disposition'] = f'attachment; filename="{article.title}.docx"'
            return response

    return HttpResponse("File not found", status=404)
#------------------------------end of download view-----------------------#

from django.shortcuts import render, get_object_or_404
from .models import Issue  # assuming you have a Paper model

def about(request):
    return render(request, 'journal/about.html')

def editorial_board(request):
    # Assume you have a model EditorialMember or similar for the board
    # For simplicity, we just pass a static list here.
    board_members = [
        {'name': 'Rt. Rev. Msgr. Nicolas Omenka', 'role': 'Chief Editor'},
        {'name': 'Rev. Fr. Dr. Anacletus Ogbunkwu', 'role': 'Member'},
        {'name': 'Dr(Mrs) Ifeoma Ezedinachi', 'role': 'Member'},
        {'name': 'Rev. Fr. Dr. Anthony Nwankwo', 'role': 'Member'},
        {'name':  'Rev. Fr. Basil Okeke', 'role': 'Member'},
        {'name': 'Ven. Prof. Michael Ezugu', 'role': 'Member'},
        {'name': 'Dr. Hope Iwuchukwu', 'role': 'Member'},
        #{'name': 'Mr. Justus Ugwu', 'role': 'Member'},
        #{'name': 'Mrs. Amaka Chime', 'role': 'Member'},
        {'name': 'Rev. Fr. Prof. Dr. Christian Anieke: Vice Chancellor, Godfrey Okoye University, Enugu.', 'role': 'Editorial Consultant'},
        #{'name': 'Prof. Romanus Egudu: Dean emeritus, FAculty of Arts, Go-Uni. Enugu.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Obasi Igwe: University of Nigeria, Nsukka.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Augustine Igwe: Nnamdi Azikwe University, Awka.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Alvan Ikoku Nwamara: Nnamdi Azikwe University, Awka.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. U.c anyanwu: University of Nigeria, Nsukka.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Oliver Uche: Nnamdi Azikwe University, Awka.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Richard Okafor: Godfrey Okoye University, Enugu.', 'role': 'Editorial Consultant'},
        {'name': 'Prof. Augustine Imo: Ebonyi state University, Abakaliki.', 'role': 'Editorial Consultant'},
        {'name': 'Msgr. Prof. Kingsley Nzomiwu: C. Odimegwu Ojukwu University Igbariam.', 'role': 'Editorial Consultant'},
    ]

   
    return render(request, 'journal/editorial_board.html', {'board_members': board_members})

def submission(request):
    # This would normally be a form view; for simplicity just render a page.
    return render(request, 'journal/submission.html')

##--------- experiment-----##
#def current_paper(request, pk):
 #   paper = get_object_or_404(Issue, pk=pk)
  #  return render(request, 'journal/current_paper.html', {'paper': paper})
##-----end of it----##
from django.utils import timezone
from django.shortcuts import render
from collections import defaultdict
from .models import Issue, Article

def current_paper(request):
    # Get the latest published issue (today or earlier)
    latest_issue = Issue.objects.filter(published_date__lte=timezone.now()).order_by('-published_date').first()
    current_issue = Issue.objects.filter(published_date__lte=timezone.now()).order_by('-published_date').first()

    # Get the next upcoming issue (future)
    future_issue = Issue.objects.filter(published_date__gt=timezone.now()).order_by('published_date').first()

    # Just reusing current_issue as latest_issue for clarity
    latest_issue = current_issue

    # Optional: limit to published articles only
    #recent_articles = Article.objects.filter(status='published')[:6]
    #-----filter articles to the most recent-------#
    recent_articles = Article.objects.filter(status='published', issue=latest_issue)
    #---or by this-------#
    recent_articles = Article.objects.filter(
    status='published', 
    issue__number=latest_issue.number  # or issue__volume=latest_issue.volume if you have that
    )


    all_issues = Issue.objects.all()[:10]  # For the sidebar

    # Group issues by volume
    grouped_issues = defaultdict(list)
    for issue in all_issues:
        grouped_issues[issue.number].append(issue)

    # Sort volumes by number (descending)
    grouped_issues = dict(sorted(grouped_issues.items(), reverse=True))

    context = {
        'current_issue': current_issue,
        'future_issue': future_issue,
        'latest_issue': latest_issue,
        'recent_articles': recent_articles,
        'all_issues': all_issues,
        'grouped_issues': grouped_issues,
        'show_sidebar': False,
    }

    return render(request, 'journal/current_paper.html', context)

##########-----------------current paper-----####

def contact(request):
    # Could handle POST contact form here; for now just render the page.
    return render(request, 'journal/contact.html')

##--------------------------contact email-------------------------------------##

from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Basic validation
        if name and email and message:
            full_message = f"From: {name} <{email}>\n\nMessage:\n{message}"
            send_mail(
                subject=f"Contact form submission from {name}",
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['editor@africanjournalofphilosophy.com'],
            )
            messages.success(request, "Thank you for your message! We'll get back to you soon.")
        else:
            messages.error(request, "Please fill out all fields.")
    return render(request, 'journal/contact.html')

##---------end of contact email-------------------------------##

def view_article_file(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')
    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="{article.title}.pdf"'
        return response
    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/msword')
        response['Content-Disposition'] = f'inline; filename="{article.title}.docx"'
        return response
    return HttpResponse("File not found", status=404)

def download_article_file(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')
    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.pdf"'
        return response
    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/msword')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.docx"'
        return response
    return HttpResponse("File not found", status=404)
##--------------viewing the files-----------------------##
from django.shortcuts import get_object_or_404
from django.http import FileResponse, HttpResponse
from .models import Article

def view_article_file(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')

    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'inline; filename="{article.title}.pdf"'
        return response

    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        # For docx MIME type, use:
        response = FileResponse(open(file_path, 'rb'), content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = f'inline; filename="{article.title}.docx"'
        return response

    return HttpResponse("File not found", status=404)

def download_article_file(request, pk, file_type):
    article = get_object_or_404(Article, pk=pk, status='published')

    if file_type == 'pdf' and article.pdf_file:
        file_path = article.pdf_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.pdf"'
        return response

    elif file_type == 'doc' and article.doc_file:
        file_path = article.doc_file.path
        response = FileResponse(open(file_path, 'rb'), content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
        response['Content-Disposition'] = f'attachment; filename="{article.title}.docx"'
        return response

    return HttpResponse("File not found", status=404)

#----------flatpage for editoral board----------#
from django.shortcuts import get_object_or_404
from django.contrib.flatpages.models import FlatPage
from django.contrib.flatpages.views import flatpage
from .models import BoardMember

def editorial_board_flatpage(request):
    flatpage = get_object_or_404(FlatPage, url='/editorial-board/')
    
    context = {
        'flatpage': flatpage,
        'chief_editors': BoardMember.objects.filter(role='Chief Editor'),
        'editors': BoardMember.objects.filter(role='Editor'),
        'secretaries': BoardMember.objects.filter(role='Secretary'),
        'members': BoardMember.objects.filter(role='Member'),
        'consultants': BoardMember.objects.filter(role='Board of Consultants'),
    }
    return flatpage.render(request, context)
