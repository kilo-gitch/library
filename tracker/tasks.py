# library_app/tasks.py
from django.core.mail import send_mail
from django.utils import timezone
from .models import BorrowRecord

def send_overdue_notifications():
    overdue_records = BorrowRecord.objects.filter(due_date__lt=timezone.now(), returned=False)
    for record in overdue_records:
        send_mail(
            'Book Overdue Notice',
            f'Dear {record.user.username}, your borrowed book "{record.book.title}" is overdue. Please return it.',
            'library@example.com',
            [record.user.email],
            fail_silently=False
        )
