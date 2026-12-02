from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
from .views import *



urlpatterns=[
    path('checkout/',checkout),
    path('index/',Index),
    path('product/',product),
    path('store/',store1),
    path('blank/',blank1),
]
