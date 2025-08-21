# library_app/forms.py
from django import forms
from django.contrib.auth import get_user_model
from django.utils import timezone
from .models import Appointment

User = get_user_model()

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['librarian', 'date', 'reason']
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only librarians (staff users) appear in dropdown
        self.fields['librarian'].queryset = User.objects.filter(is_staff=True)

    def clean_date(self):
        date = self.cleaned_data['date']
        if date < timezone.now():
            raise forms.ValidationError("📅 Appointment date must be in the future.")
        return date
