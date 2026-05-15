from django.urls import path
from .views import *
urlpatterns=[
    path('about/',About),
    path('contact/',Contact),
    path('air-transport/',Airtransport),
    path('blog-fullwidth/',blogfullwidth),
    path('blog-left-sidebar/',blogleftsidebar),
    path('cart/',Cart),
    path('index/',index),
    path('shop/',Shop),
    path('services/',services),
]