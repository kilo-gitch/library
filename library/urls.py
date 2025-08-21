
from django.urls import path
from library import views

urlpatterns = [
    path('', views.home, name='home'),
    path('mission/', views.mission, name='mission'),
    path('vision/', views.vision, name='vision'),
    path('gallery/', views.gallery, name='gallery'), 
    path('librarian-messages/', views.librarian_messages, name='librarian_messages'),
    path('rules/', views.rules, name='rules'),
    path('services/', views.services, name='services'),
    path('circulation/', views.circulation, name='circulation'),
    path('referencing/', views.referencing, name='referencing'),
    path('institution/', views.institution, name='institution'),
    path('search/', views.search_repository, name='search_repository'),
    path('past/', views.past, name='past'),
    path('search/', views.search, name='search'),
    path('report-missing/', views.report_missing, name='report_missing'),
    path('messages/', views.message, name='message'),
    path('ebook/', views.ebook, name='ebook'),
    path('contacts/', views.contacts, name='contacts'),
    path('faq/', views.faq, name='faq'),
    path('menu-search/', views.menu_search, name='menu_search'),
    

    
]

