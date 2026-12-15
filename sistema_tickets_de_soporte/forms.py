from django import forms
from .models import Categoria, PerfilUsuario, Ticket, HistorialAuditoria
from django.contrib.auth.models import Group, User

ROLES_CHOICES = [
    ('Cliente', 'Cliente'),
    ('Tecnico', 'Tecnico'),
    ('Administrador', 'Administrador'),
]

ESTADOS_CHOICES = [
    ('Abierto', 'Abierto'),
    ('En Progreso', 'En Progreso'),
    ('Resuelto', 'Resuelto'),
    ('Cerrado', 'Cerrado'),
]

PRIORIDADES_CHOICES = [
    ('Baja', 'Baja'),
    ('Media', 'Media'),
    ('Alta', 'Alta'),
    ('Critica', 'Critica'),
]


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion', 'sla_horas', 'activa']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Soporte de Redes y Conectividad',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Describa los tipos de incidencias cubiertas por esta categoria',
            }),
            'sla_horas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'Tiempo maximo de resolucion en horas',
            }),
            'activa': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }


class PerfilUsuarioForm(forms.ModelForm):
    class Meta:
        model = PerfilUsuario
        fields = ['usuario', 'rol', 'departamento']
        widgets = {
            'usuario': forms.Select(attrs={
                'class': 'form-select',
            }),
            'rol': forms.Select(
                choices=ROLES_CHOICES,
                attrs={'class': 'form-select'},
            ),
            'departamento': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Tecnologias de la Informacion',
            }),
        }


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['categoria', 'creador', 'titulo', 'descripcion', 'estado', 'prioridad', 'activo']
        widgets = {
            'categoria': forms.Select(attrs={
                'class': 'form-select',
            }),
            'creador': forms.Select(attrs={
                'class': 'form-select',
            }),
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Resumen breve de la incidencia reportada',
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Detalle el problema, mensajes de error y pasos realizados',
            }),
            'estado': forms.Select(
                choices=ESTADOS_CHOICES,
                attrs={'class': 'form-select'},
            ),
            'prioridad': forms.Select(
                choices=PRIORIDADES_CHOICES,
                attrs={'class': 'form-select'},
            ),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
        }


class HistorialAuditoriaForm(forms.ModelForm):
    class Meta:
        model = HistorialAuditoria
        fields = ['ticket', 'accion', 'estado_anterior', 'estado_nuevo']
        widgets = {
            'ticket': forms.Select(attrs={
                'class': 'form-select',
            }),
            'accion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Escalamiento a soporte nivel 2',
            }),
            'estado_anterior': forms.Select(
                choices=ESTADOS_CHOICES,
                attrs={'class': 'form-select'},
            ),
            'estado_nuevo': forms.Select(
                choices=ESTADOS_CHOICES,
                attrs={'class': 'form-select'},
            ),
        }

class GrupoForm(forms.ModelForm):
    usuarios = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        required=False,
        label='Usuarios asignados al grupo',
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': '5',
        }),
    )

    class Meta:
        model = Group
        fields = ['name', 'permissions']
        labels = {
            'name': 'Nombre del Grupo',
            'permissions': 'Permisos asignados',
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Tecnicos de Soporte',
            }),
            'permissions': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': '10',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['usuarios'].initial = self.instance.user_set.all()

    def save(self, commit=True):
        grupo = super().save(commit=commit)
        if commit:
            grupo.user_set.set(self.cleaned_data['usuarios'])
        return grupo