from django.db import models
from django.utils import timezone

# Create your models here.
LISTA_CATEGORIAS = (
    ('ACAO', 'Ação'),
    ('AVENTURA', 'Aventura'),
    ('FICCAO_CIENTIFICA', 'Ficção Científica'),
    ('OUTROS', 'Outros')
)

# Tabela de Filme
class Filme(models.Model):
    titulo = models.CharField(max_length=100)
    thumbnail = models.ImageField(upload_to='thumbnails_filmes')
    descricao = models.TextField(max_length=10000)
    categoria = models.CharField(max_length=15, choices=LISTA_CATEGORIAS, default='PROGRAMACAO')
    views = models.IntegerField(default=0)
    dt_criacao = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.titulo
# Tabela de Episodios

class Episodio(models.Model):
    filme = models.ForeignKey('Filme', related_name='episodios', on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    link_video = models.URLField()
