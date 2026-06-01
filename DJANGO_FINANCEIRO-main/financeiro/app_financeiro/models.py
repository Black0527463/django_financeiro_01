from django.db import models

# Create your models here.
class Transacao(models.Model):

    descricao = models.CharField(max_length=255, verbose_name="Descrição")
    valor = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Valor (R$)")
    tipo = models.CharField(max_length=10)
    status = models.CharField(max_length=10, default='Pendente')
    
    data_vencimento = models.DateField(verbose_name="Data de Vencimento")
    data_pagamento = models.DateField(null=True, blank=True, verbose_name="Data de Pagamento")
    
    def __str__(self):
        return f"{self.descricao} - R$ {self.valor} ({self.status})"