from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.book_list, name='book_list'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('library/', views.library, name='librarian_dashboard'),
    path('return/<int:record_id>/', views.return_book, name='return_book'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('librarian-appointments/', views.librarian_appointments, name='librarian_appointments'),
    path('approve-appointment/<int:appt_id>/', views.approve_appointment, name='approve_appointment'),
    path('reject-appointment/<int:appt_id>/', views.reject_appointment, name='reject_appointment'),
    
]