from django.db import models
from django.contrib.auth.models import User

class Animal(models.Model):
    TIPO_CHOICES = (
        ('cao', 'Cão'),
        ('gato', 'Gato'),
    )
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    descricao = models.TextField(blank=True, null=True)
    imagem = models.ImageField(upload_to='animais/', blank=True, null=True)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"

class Adocao(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE)
    data_adocao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.username} adotou {self.animal.nome}"
