from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from filme.models import Filme


# Create your views here.
# def homepage(request):
#     return render(request, 'homepage.html')

class Homepage(TemplateView):
    template_name = 'homepage.html'

# def homefilmes(request):
#     context = {}
#     lista_filmes = Filme.objects.all()
#     context['lista_filmes'] = lista_filmes
#     return render(request, 'homefilmes.html', context)

class Homefilmes(ListView):
    template_name = 'homefilmes.html'
    model = Filme
    # object_list -> lista de itens do modelo Filme

class Detailfilme(DetailView):
    template_name = 'filmedetail.html'
    model = Filme
    # object -> 1 item do nosso modelo Filme

