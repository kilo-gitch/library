# library_app/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import HttpResponseForbidden
from .models import Book, BorrowRecord

@login_required
@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    # Count active borrowings (not yet returned)
    active_borrow_count = BorrowRecord.objects.filter(
        user=request.user,
        returned=False
    ).count()

    # Set borrowing limits
    if request.user.is_staff:
        max_items = 5  # Staff limit
    else:
        max_items = 3  # Students limit

    # Check if user exceeded the limit
    if active_borrow_count >= max_items:
        return HttpResponseForbidden(
            f"You have reached your borrowing limit of {max_items} items."
        )

    # Proceed to borrow if book is available
    if book.status == 'Available':
        BorrowRecord.objects.create(
            user=request.user,
            book=book,
            due_date=timezone.now() + timezone.timedelta(days=14)
        )
        book.status = 'Borrowed'
        book.save()

    return redirect('book_list')

@login_required
def return_book(request, record_id):
    if not request.user.is_staff:  # Only librarians/staff can return
        return HttpResponseForbidden("You are not allowed to return books.")

    record = get_object_or_404(BorrowRecord, id=record_id)
    record.returned = True
    record.book.status = 'Available'
    record.book.save()
    record.save()
    return redirect('librarian_dashboard')


from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def library(request):
    borrow_records = BorrowRecord.objects.all().order_by('-borrow_date')
    return render(request, 'tracker/library_dashboard.html', {'borrow_records': borrow_records})


@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'tracker/book_list.html', {'books': books})



# library_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Appointment
from .forms import AppointmentForm

@login_required
def book_appointment(request):
    if request.user.is_staff:  # Staff can't book appointments
        return HttpResponseForbidden("Librarians cannot book appointments.")

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()
            return redirect('my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'tracker/book_appointment.html', {'form': form})

@login_required
def my_appointments(request):
    # Students see only their own appointments
    appointments = Appointment.objects.filter(user=request.user)
    return render(request, 'tracker/my_appointments.html', {'appointments': appointments})

@login_required
def librarian_appointments(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only librarians can view this page.")

    # Librarian sees only appointments assigned to them
    appointments = Appointment.objects.filter(librarian=request.user)
    return render(request, 'tracker/librarian_appointments.html', {'appointments': appointments})

@login_required
def approve_appointment(request, appt_id):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only librarians can approve appointments.")

    appt = get_object_or_404(Appointment, id=appt_id, librarian=request.user)
    appt.status = 'Approved'
    appt.save()
    return redirect('librarian_appointments')

@login_required
def reject_appointment(request, appt_id):
    if not request.user.is_staff:
        return HttpResponseForbidden("Only librarians can reject appointments.")

    appt = get_object_or_404(Appointment, id=appt_id, librarian=request.user)
    appt.status = 'Rejected'
    appt.save()
    return redirect('librarian_appointments')
