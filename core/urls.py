
from django.urls import path
from . import views


# Define homepage, About and Gallery page URLs.
urlpatterns = [
    path('', views.home, name='home'),

    # About page.
    path('about/', views.about, name='about'),

    # Nature Gallery page.
    path('gallery/', views.gallery, name='gallery'),

    
]
