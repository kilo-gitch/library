from django.shortcuts import render, redirect
from .models import NewsItem
from .models import PastPaper, Ebook
from django.http import HttpResponse
from django.core.mail import send_mail, BadHeaderError
from .forms import MissingExamReportForm
from django.conf import settings
import logging
from django.db.models import Q

from .forms import MissingExamReportForm
from django.shortcuts import render
from .models import LibrarianMessage
from .models import Community, RepositoryItem
from .models import GalleryImage


    


def home(request):
    return render(request, 'library/index.html')





def mission(request):
    return render(request, 'library/mission.html')

def vision(request):
    return render(request, 'library/vision.html')


def rules(request):
    return render(request, 'library/rules.html')


def services(request):
    return render(request, 'library/services.html')


def circulation(request):
    return render(request, 'library/circulation.html')



def referencing(request):
    return render(request, 'library/referencing.html')


def institution(request):
    return render(request, 'library/institutional.html')



def past(request):
    return render(request, 'library/past-papers.html')





# Contacts page view
def contacts(request):
    return render(request, 'library/contacts.html')

# Rules page view
def rules(request):
    return render(request, 'library/rules.html')


# FAQ page view
def faq(request):
    return render(request, 'library/faq.html')

def home(request):
    # Get the latest 4 news items
    latest_news = NewsItem.objects.all()[:4]
    return render(request, 'library/index.html', {'latest_news': latest_news})


def past(request):
    query = request.GET.get('search', '')  # Get the search query from the GET parameters
    past_papers = PastPaper.objects.all()  # Get all past papers

    if query:
        # Use Q objects to search across multiple fields (course_name, exam_paper, year, etc.)
        past_papers = past_papers.filter(
            Q(course_name__icontains=query) | 
            Q(exam_paper__icontains=query) | 
            Q(year__icontains=query)  # Add any other relevant fields
        )


    return render(request, 'library/past-papers.html', {'past_papers': past_papers})



def search(request):
    query = request.GET.get('search', '')
    return render(request, 'library/past-papers.html', {'query': query})


logger = logging.getLogger(__name__)


def report_missing(request):
    if request.method == 'POST':
        form = MissingExamReportForm(request.POST)
        if form.is_valid():
            # Save the report to the database
            form.save()

            # Get the cleaned data from the form
            user_email = form.cleaned_data['email']
            course = form.cleaned_data['course']
            year = form.cleaned_data['year']
            exam_paper = form.cleaned_data['exam_paper']

            # Send email to the admin
            try:
                send_mail(
                    f'Missing Exam Paper Report for {course} ({year})',
                    f'Exam Paper:\nReported by: {user_email}\nExam Paper: {exam_paper}',
                    settings.DEFAULT_FROM_EMAIL,  # Sender's email
                    ['kinyilikilonzo7@gmail.com'],  # Admin's email address
                    fail_silently=False,  # Raise error if it fails
                )
            except BadHeaderError:
                # Handle the case where the header is malformed
                logger.error(f"Bad header error when sending email to admin for complaint from {user_email}")
                return render(request, 'library/error_page.html', {'error': 'There was an issue with sending the email. Please try again.'})
            except Exception as e:
                # Catch other exceptions like SMTP issues or connection errors
                logger.error(f"Error sending email: {str(e)}")
                # Optionally, notify the admin or log the failure in the database
                # Optionally send an error email to another backup admin or alert system
                try:
                    send_mail(
                        'Error Sending Complaint Report',
                        f'Error occurred while sending a missing exam paper complaint from {user_email}.\nError: {str(e)}',
                        settings.DEFAULT_FROM_EMAIL,
                        ['kinyilikilonzo7@gmail.com'],  # Secondary email to notify of failure
                        fail_silently=False,
                    )
                except Exception as backup_error:
                    # Log the failure to notify the backup admin
                    logger.error(f"Failed to send backup error notification: {str(backup_error)}")

                # Render the error page with the error message
                return render(request, 'library/error_page.html', {'error': 'There was an issue with sending the email. Please try again.'})

            # If email is sent successfully, redirect to success page
            return redirect('message')
        else:
            # If the form is not valid, notify the user to fix issues
            return render(request, 'library/error_page.html', {'error': 'Please fill out the form correctly.'})

    else:
        form = MissingExamReportForm()

    return render(request, 'library/report_missing.html', {'form': form})

def message(request):
    return render(request, 'library/messages.html')

def ebook(request):
    ebooks = Ebook.objects.all()  # Fetch all e-books from the database
    return render(request, 'library/ebook.html', {'ebooks': ebooks})




def institution(request):
    communities = Community.objects.all()
    items = RepositoryItem.objects.all()  # You can add more filtering if necessary
    return render(request, 'library/institutional.html', {'communities': communities, 'items': items})

def search_repository(request):
    query = request.GET.get('search', '')
    if query:
        communities = Community.objects.filter(name__icontains=query)
        items = RepositoryItem.objects.filter(title__icontains=query)
    else:
        communities = Community.objects.all()
        items = RepositoryItem.objects.all()
    
    return render(request, 'library/institutional.html', {'communities': communities, 'items': items, 'query': query})


def gallery(request):
    # Fetch all GalleryImage objects from the database
    images = GalleryImage.objects.all()

    context = {
        'images': images,
    }

    return render(request, 'library/gallery.html', context)





def librarian_messages(request):
    messages = LibrarianMessage.objects.all() # Fetch latest messages
    return render(request, 'library/message.html', {'messages': messages})




from django.shortcuts import render
from django.http import HttpRequest

# Define your static menu items manually for now
MENU_ITEMS = [
    {'title': 'Home', 'url': 'home'},
    {'title': 'Mission', 'url': 'mission'},
    {'title': 'Vision', 'url': 'vision'},
    {'title': 'Librarians Message', 'url': 'librarian_messages'},
    {'title': 'Rules and Regulations', 'url': 'rules'},
    {'title': 'Gallery', 'url': 'gallery'},
    {'title': 'User Services', 'url': 'services'},
    {'title': 'Circulation Services', 'url': 'circulation'},
    {'title': 'Referencing Guides', 'url': 'referencing'},
    {'title': 'Institutional Repository', 'url': 'institution'},
    {'title': 'Past Papers', 'url': 'past'},
    {'title': 'E-books', 'url': 'ebook'},
    {'title': 'Tutorials and Lectures', 'url': 'lecture_list'},
    {'title': 'Contacts', 'url': 'contact'},
    {'title': 'Library Survey', 'url': 'survey_form'},
    {'title': 'Comments', 'url': 'comment_form'},
    # Add more if needed...
]

def menu_search(request: HttpRequest):
    query = request.GET.get('search', '').lower()
    if query:
        results = [item for item in MENU_ITEMS if query in item['title'].lower()]
    else:
        results = []

    return render(request, 'library/results.html', {'results': results, 'query': query})



