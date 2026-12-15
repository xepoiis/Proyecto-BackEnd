from django.shortcuts import render
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from .models import Categoria, PerfilUsuario, Ticket, HistorialAuditoria
from .serializer import (CategoriaSerializer,PerfilUsuarioSerializer,TicketSerializer,HistorialAuditoriaSerializer,)
from .forms import (CategoriaForm,PerfilUsuarioForm,TicketForm,HistorialAuditoriaForm,)
from django.contrib.auth.models import Group
from .forms import GrupoForm


class ControlAccesoMixin(LoginRequiredMixin, PermissionRequiredMixin):
    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            raise PermissionDenied
        return super().handle_no_permission()


def inicio(request):
    contexto = {
        'total_tickets': Ticket.objects.count(),
        'total_categorias': Categoria.objects.count(),
        'total_perfiles': PerfilUsuario.objects.count(),
        'total_auditorias': HistorialAuditoria.objects.count(),
    }
    return render(request, 'index.html', contexto)


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class PerfilUsuarioViewSet(viewsets.ModelViewSet):
    queryset = PerfilUsuario.objects.all()
    serializer_class = PerfilUsuarioSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer


class HistorialAuditoriaViewSet(viewsets.ModelViewSet):
    queryset = HistorialAuditoria.objects.all()
    serializer_class = HistorialAuditoriaSerializer


class CategoriaListView(ControlAccesoMixin, ListView):
    model = Categoria
    template_name = 'categorias/categoria_list.html'
    context_object_name = 'categorias'
    permission_required = 'sistema_tickets_de_soporte.view_categoria'


class CategoriaDetailView(ControlAccesoMixin, DetailView):
    model = Categoria
    template_name = 'categorias/categoria_detail.html'
    context_object_name = 'categoria'
    permission_required = 'sistema_tickets_de_soporte.view_categoria'


class CategoriaCreateView(ControlAccesoMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'sistema_tickets_de_soporte.add_categoria'


class CategoriaUpdateView(ControlAccesoMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'sistema_tickets_de_soporte.change_categoria'


class CategoriaDeleteView(ControlAccesoMixin, DeleteView):
    model = Categoria
    template_name = 'categorias/categoria_confirm_delete.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('categoria_list')
    permission_required = 'sistema_tickets_de_soporte.delete_categoria'


class PerfilUsuarioListView(ControlAccesoMixin, ListView):
    model = PerfilUsuario
    template_name = 'perfiles/perfil_list.html'
    context_object_name = 'perfiles'
    permission_required = 'sistema_tickets_de_soporte.view_perfilusuario'


class PerfilUsuarioDetailView(ControlAccesoMixin, DetailView):
    model = PerfilUsuario
    template_name = 'perfiles/perfil_detail.html'
    context_object_name = 'perfil'
    permission_required = 'sistema_tickets_de_soporte.view_perfilusuario'


class PerfilUsuarioCreateView(ControlAccesoMixin, CreateView):
    model = PerfilUsuario
    form_class = PerfilUsuarioForm
    template_name = 'perfiles/perfil_form.html'
    success_url = reverse_lazy('perfil_list')
    permission_required = 'sistema_tickets_de_soporte.add_perfilusuario'


class PerfilUsuarioUpdateView(ControlAccesoMixin, UpdateView):
    model = PerfilUsuario
    form_class = PerfilUsuarioForm
    template_name = 'perfiles/perfil_form.html'
    success_url = reverse_lazy('perfil_list')
    permission_required = 'sistema_tickets_de_soporte.change_perfilusuario'


class PerfilUsuarioDeleteView(ControlAccesoMixin, DeleteView):
    model = PerfilUsuario
    template_name = 'perfiles/perfil_confirm_delete.html'
    context_object_name = 'perfil'
    success_url = reverse_lazy('perfil_list')
    permission_required = 'sistema_tickets_de_soporte.delete_perfilusuario'


class TicketListView(ControlAccesoMixin, ListView):
    model = Ticket
    template_name = 'tickets/ticket_list.html'
    context_object_name = 'tickets'
    permission_required = 'sistema_tickets_de_soporte.view_ticket'


class TicketDetailView(ControlAccesoMixin, DetailView):
    model = Ticket
    template_name = 'tickets/ticket_detail.html'
    context_object_name = 'ticket'
    permission_required = 'sistema_tickets_de_soporte.view_ticket'


class TicketCreateView(ControlAccesoMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'tickets/ticket_form.html'
    success_url = reverse_lazy('ticket_list')
    permission_required = 'sistema_tickets_de_soporte.add_ticket'


class TicketUpdateView(ControlAccesoMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'tickets/ticket_form.html'
    success_url = reverse_lazy('ticket_list')
    permission_required = 'sistema_tickets_de_soporte.change_ticket'


class TicketDeleteView(ControlAccesoMixin, DeleteView):
    model = Ticket
    template_name = 'tickets/ticket_confirm_delete.html'
    context_object_name = 'ticket'
    success_url = reverse_lazy('ticket_list')
    permission_required = 'sistema_tickets_de_soporte.delete_ticket'


class HistorialAuditoriaListView(ControlAccesoMixin, ListView):
    model = HistorialAuditoria
    template_name = 'auditoria/auditoria_list.html'
    context_object_name = 'auditorias'
    permission_required = 'sistema_tickets_de_soporte.view_historialauditoria'


class HistorialAuditoriaDetailView(ControlAccesoMixin, DetailView):
    model = HistorialAuditoria
    template_name = 'auditoria/auditoria_detail.html'
    context_object_name = 'auditoria'
    permission_required = 'sistema_tickets_de_soporte.view_historialauditoria'


class HistorialAuditoriaCreateView(ControlAccesoMixin, CreateView):
    model = HistorialAuditoria
    form_class = HistorialAuditoriaForm
    template_name = 'auditoria/auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'sistema_tickets_de_soporte.add_historialauditoria'


class HistorialAuditoriaUpdateView(ControlAccesoMixin, UpdateView):
    model = HistorialAuditoria
    form_class = HistorialAuditoriaForm
    template_name = 'auditoria/auditoria_form.html'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'sistema_tickets_de_soporte.change_historialauditoria'


class HistorialAuditoriaDeleteView(ControlAccesoMixin, DeleteView):
    model = HistorialAuditoria
    template_name = 'auditoria/auditoria_confirm_delete.html'
    context_object_name = 'auditoria'
    success_url = reverse_lazy('auditoria_list')
    permission_required = 'sistema_tickets_de_soporte.delete_historialauditoria'

class GrupoListView(ControlAccesoMixin, ListView):
    model = Group
    template_name = 'grupos/grupo_list.html'
    context_object_name = 'grupos'
    permission_required = 'auth.view_group'


class GrupoDetailView(ControlAccesoMixin, DetailView):
    model = Group
    template_name = 'grupos/grupo_detail.html'
    context_object_name = 'grupo'
    permission_required = 'auth.view_group'


class GrupoCreateView(ControlAccesoMixin, CreateView):
    model = Group
    form_class = GrupoForm
    template_name = 'grupos/grupo_form.html'
    success_url = reverse_lazy('grupo_list')
    permission_required = 'auth.add_group'


class GrupoUpdateView(ControlAccesoMixin, UpdateView):
    model = Group
    form_class = GrupoForm
    template_name = 'grupos/grupo_form.html'
    success_url = reverse_lazy('grupo_list')
    permission_required = 'auth.change_group'


class GrupoDeleteView(ControlAccesoMixin, DeleteView):
    model = Group
    template_name = 'grupos/grupo_confirm_delete.html'
    context_object_name = 'grupo'
    success_url = reverse_lazy('grupo_list')
    permission_required = 'auth.delete_group'