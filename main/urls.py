from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('calculation/', views.calculation, name='calculation')
    
   
]

import os, sys
sys.path.insert(0, '/var/www/u3445883/data/www/andrey-yung.ru/planing')
sys.path.insert(1, '/var/www/u3445883/data/venv/lib/python3.10/site-packages')
os.environ['DJANGO_SETTINGS_MODULE'] = 'planing.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()