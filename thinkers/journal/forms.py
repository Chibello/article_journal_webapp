from django import forms
from .models import Article, Issue
from django import forms
from .models import BoardMember

#--outdated version in double commented out----#
'''
class ArticleSubmissionForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'authors', 'abstract', 'keywords', 'issue', 'pdf_file', 'doc_file']
        widgets = {
            'abstract': forms.Textarea(attrs={'rows': 5}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['issue'].queryset = Issue.objects.all()
'''
#----its end---#
#----updated version----#
'''
class ArticleSubmissionForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'authors', 'abstract', 'keywords', 'issue', 'pdf_file', 'doc_file']
        widgets = {
            'title': forms.Textarea(attrs={
                'rows': 3,
                'style': 'white-space: pre-wrap;',
            }),
            'authors': forms.Textarea(attrs={
                'rows': 4,
                'style': 'white-space: pre-wrap;',
            }),
            'abstract': forms.Textarea(attrs={
                'rows': 8,
                'style': 'white-space: pre-wrap;',
            }),
            'keywords': forms.Textarea(attrs={
                'rows': 2,
                'style': 'white-space: pre-wrap;',
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['issue'].queryset = Issue.objects.all()

'''
#-- its end---#

#----updated version----#

class ArticleSubmissionForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'authors', 'abstract', 'keywords', 'issue', 'pdf_file', 'doc_file']
        widgets = {
            'title': forms.Textarea(attrs={
                'rows': 3,
                'style': 'white-space: pre-wrap;',
            }),
            'authors': forms.Textarea(attrs={
                'rows': 4,
                'style': 'white-space: pre-wrap;',
            }),
            'abstract': forms.Textarea(attrs={
                'rows': 8,
                'style': 'white-space: pre-wrap;',
            }),
            'keywords': forms.Textarea(attrs={
                'rows': 2,
                'style': 'white-space: pre-wrap;',
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['issue'].queryset = Issue.objects.all()


#-- its end---#
class SearchForm(forms.Form):
    SEARCH_CHOICES = (
        ('title', 'Title/Abstract'),
        ('author', 'Author'),
        ('keyword', 'Keyword'),
    )
    
    query = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Search articles...'})
    )
    search_in = forms.ChoiceField(
        choices=SEARCH_CHOICES,
        required=False,
        widget=forms.RadioSelect,
        initial='title'
    )
##---------- contact form ----------##
#class ContactForm(forms.form):
#    name = forms.CharField(max_length=225)
#    email = forms.EmailField()
#    message = forms.CharField(widget=forms.Textarea)

###----- board members -------##
class BoardMemberForm(forms.ModelForm):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Full Name'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder': 'Email'}))
    occupation = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Occupation'}))

    class Meta:
        model = BoardMember
        fields = ['name', 'email', 'role']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

#class BoardMemberForm(forms.Form):
#    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'Full Name'}))
#    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder': 'Email'}))
#    occupation = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Occupation'}))
