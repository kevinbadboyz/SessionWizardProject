from django.urls import path, include
from web_app import views
app_name = 'web_app'

urlpatterns = [
    path('', views.PersonalMultiForm.as_view(), name = 'index'),
    path('join-form', views.PersonalMultiFormII.as_view(), name = 'join_form'),
    
]