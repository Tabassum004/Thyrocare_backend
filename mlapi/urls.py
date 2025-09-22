from django.urls import path
from .views import predict_thAPI

urlpatterns = [
    path('predict/', predict_thAPI.as_view(), name = 'predict')
    
]