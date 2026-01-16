
from django.urls import path, include
from .views import Homepage, Homefilmes, Detailfilme

app_name = 'filme'

urlpatterns = [
    path('', Homepage.as_view(), name='homepage'),
    path('filmes/', Homefilmes.as_view(), name='homefilmes'),
    path('filmes/detalhesfilme/<int:pk>', Detailfilme.as_view(), name='detalhesfilme'),
]
