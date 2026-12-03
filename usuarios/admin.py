from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Endereco

# Register your models here.
class EnderecoInline(admin.TabularInline):
    model = Endereco
    extra = 0

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    inlines = [EnderecoInline]  # Exibir endereços dentro do perfil do usuário
    list_display = ('email', 'first_name', 'last_name', 'papel', 'is_staff', 'is_active')
    list_filter = ('papel', 'is_staff', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('email',)

    # Tela edição de usuário
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informações Pessoais', {'fields': ('first_name', 'last_name', 'papel', 'celular')}),
        ('Permissões', {'fields': ('is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Datas Importantes', {'fields': ('last_login', 'date_joined')}),
    )

    # Tela criação de usuário
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'papel', 'celular', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )

@admin.register(Endereco)
class EnderecoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'apelido', 'cep', 'rua', 'numero', 'bairro', 'principal')
    list_filter = ('bairro', 'principal')
    search_fields = ('usuario__email', 'apelido', 'cep', 'rua', 'bairro')