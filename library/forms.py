from django import forms
from .models import MissingExamReport

class MissingExamReportForm(forms.ModelForm):
    class Meta:
        model = MissingExamReport
        fields = ['course', 'year', 'exam_paper', 'email']
