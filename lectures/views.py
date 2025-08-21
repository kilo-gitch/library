from django.shortcuts import render, redirect
from .models import Lecture
from .forms import LectureForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from .forms import ContactForm
from .forms import SurveyForm
from .forms import CommentForm
from django.http import HttpResponse



@login_required
def lecture_list(request):
    lectures = Lecture.objects.all()
    return render(request, 'lectures/lecture_list.html', {'lectures': lectures})

@login_required
def upload_lecture(request):
    if request.method == 'POST':
        form = LectureForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lecture_list')
    else:
        form = LectureForm()
    return render(request, 'lectures/upload_lecture.html', {'form': form})




def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the message to the database (optional)
            form.save()

            # Send the email
            send_mail(
                'New Message from Contact Form',
                form.cleaned_data['message'],
                form.cleaned_data['email'],
                ['kinyilikilonzo7@gmail.com'],  # Receiver email
                fail_silently=False,
            )

            # Redirect or display a success message
            return redirect('contact-success')  # Create a success page or URL
    else:
        form = ContactForm()

    return render(request, 'lectures/contacts.html', {'form': form})

def success(request):
    return render(request, 'lectures/success.html')




def survey_view(request):
    if request.method == 'POST':
        form = SurveyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('survey_thanks')  # Redirect to a thank you page after submission
    else:
        form = SurveyForm()
    return render(request, 'lectures/survey_form.html', {'form': form})




def survey_thanks(request):
    return render(request, 'lectures/survey_thanks.html')


def comment_view(request):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thank you for your feedback!", status=200)
        else:
            return HttpResponse("There was an error in your form submission.", status=400)
    else:
        form = CommentForm()
    return render(request, 'lectures/comment_form.html', {'form': form})

from django.shortcuts import render

def librarian(request):
    return render(request, 'lectures/librarian.html')










