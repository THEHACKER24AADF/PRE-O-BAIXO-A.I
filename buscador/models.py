from django.db import models
from django.contrib.auth.models import User


class HistoricoBusca(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='buscas',
        null=True,
        blank=True
    )
    termo = models.CharField(max_length=255)
    dica_ia = models.TextField(blank=True, null=True)
    data_busca = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_busca']

    def __str__(self):
        dono = self.usuario.username if self.usuario else "Anônimo"
        return f"{dono} - {self.termo}"