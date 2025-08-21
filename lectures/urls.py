from django.urls import path
from . import views

urlpatterns = [
    path('lecture_list/', views.lecture_list, name='lecture_list'),
    path('upload/', views.upload_lecture, name='upload_lecture'),
    path('contact/', views.contact, name='contact'),
    path('contact/success/', views.success, name='contact-success'),
    path('survey/', views.survey_view, name='survey_form'),
    path('thanks/', views.survey_thanks, name='survey_thanks'),
    path('comments/', views.comment_view, name='comment_form'),
    path('librarian/', views.librarian, name='librarian'),
    

]
