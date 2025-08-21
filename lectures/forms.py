from django import forms
from .models import Lecture
from .models import ContactMessage
from .models import SurveyResponse
from .models import Comment



class LectureForm(forms.ModelForm):
    class Meta:
        model = Lecture
        fields = ['title', 'content', 'category', 'file']


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }



class SurveyForm(forms.ModelForm):
    class Meta:
        model = SurveyResponse
        fields = '__all__'


       

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['email', 'admission_number', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }



