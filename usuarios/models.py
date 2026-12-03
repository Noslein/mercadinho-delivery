from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import CustomUserManager

# Create your models here.
class CustomUser(AbstractUser):
    PAPEL_CHOICES = [
        ('CLIENTE', 'Cliente'),
        ('ENTREGADOR', 'Entregador'),
        ('ADMIN', 'Administrador'),
    ]

    username = None
    email = models.EmailField('E-mail', unique=True)
    papel = models.CharField(max_length=20, choices=PAPEL_CHOICES, default='CLIENTE')
    celular = models.CharField(max_length=15, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.get_full_name() or self.email

class Endereco(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enderecos'
    )
    apelido = models.CharField(
        'Apelido',
        max_length=50,
        blank=True,
        help_text='Ex: Casa, Trabalho, Casa da Mãe'
    )
    cep = models.CharField('CEP', max_length=9)
    rua = models.CharField('Rua / Avenida', max_length=150)
    numero = models.CharField('Número', max_length=20)
    complemento = models.CharField(
        'Complemento',
        max_length=100,
        blank=True,
        help_text='Ex: Apto 202, Bloco B, Fundos'
    )
    bairro = models.CharField('Bairro', max_length=100)
    ponto_referencia = models.CharField(
        'Ponto de Referência',
        max_length=150,
        blank=True,
        help_text='Ex: Próximo à padaria, portão azul'
    )
    principal = models.BooleanField('Endereço Principal', default=False)  

    class Meta:
        verbose_name = 'Endereço'
        verbose_name_plural = 'Endereços'
        ordering = ['-principal', '-id']

    def save(self, *args, **kwargs):
        if self.principal:
            Endereco.objects.filter(usuario=self.usuario, principal=True).exclude(pk=self.pk).update(principal=False)
        elif not Endereco.objects.filter(usuario=self.usuario).exists():
            self.principal = True
        super().save(*args, **kwargs)

    def __str__(self):
        nome_cliente = self.usuario.get_full_name() or self.usuario.email
        return f'{self.rua}, {self.numero} - {self.bairro} ({self.usuario.email})'