from django import forms
from froala_editor.widgets import FroalaEditor
from .models import Announcement, Assignment, Material, StudentDiscussion, FacultyDiscussion

class LoginForm(forms.Form):
    id = forms.CharField(
        label='ID',
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your ID'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        }),
        label="Password"
    )

class AnnouncementForm(forms.ModelForm):
    """Form for creating announcements."""

    class Meta:
        model = Announcement
        fields = ['description']
        widgets = {
            'description': FroalaEditor(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['description'].required = True
        self.fields['description'].label = ''

class AssignmentForm(forms.ModelForm):
    """Form for creating assignments with optional file upload."""

    class Meta:
        model = Assignment
        fields = ('title', 'description', 'deadline', 'marks', 'file')
        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control mt-1',
                    'id': 'title',
                    'placeholder': 'Title'
                }
            ),
            'description': FroalaEditor(),
            'deadline': forms.DateTimeInput(
                attrs={
                    'class': 'form-control mt-1',
                    'id': 'deadline',
                    'type': 'datetime-local'
                }
            ),
            'marks': forms.NumberInput(
                attrs={
                    'class': 'form-control mt-1',
                    'id': 'marks',
                    'placeholder': 'Marks'
                }
            ),
            'file': forms.FileInput(
                attrs={
                    'class': 'form-control mt-1',
                    'id': 'file',
                    'aria-describedby': 'file',
                    'aria-label': 'Upload'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.required = True
            field.label = ''
        self.fields['file'].required = False  # File is optional

class MaterialForm(forms.ModelForm):
    """Form for uploading course materials."""

    class Meta:
        model = Material
        fields = ('description', 'file')
        widgets = {
            'description': FroalaEditor(),
            'file': forms.FileInput(
                attrs={
                    'class': 'form-control',
                    'id': 'file',
                    'aria-describedby': 'file',
                    'aria-label': 'Upload'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.required = True
            field.label = ''
        self.fields['file'].required = False  # File is optional


# Discussion Forms
class StudentDiscussionForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(StudentDiscussionForm, self).__init__(*args, **kwargs)
        self.fields['content'].required = True
        self.fields['content'].label = ''

    class Meta:
        model = StudentDiscussion
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={'class': 'form-control', 'id': 'content', 'name': 'content', 'placeholder': 'Write message...', 'type': 'text'}),
        }


class FacultyDiscussionForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(FacultyDiscussionForm, self).__init__(*args, **kwargs)
        self.fields['content'].required = True
        self.fields['content'].label = ''

    class Meta:
        model = FacultyDiscussion
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={'class': 'form-control', 'id': 'content', 'name': 'content', 'placeholder': 'Write message...', 'type': 'text'}),
        }