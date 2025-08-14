from pyexpat.errors import messages
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404

from .forms import ProgramasForms
from .models import Programa
from django.views.generic.edit import FormView

def programas(request):
    lista_programas = Programa.objects.all()
    template = loader.get_template('lista_programas.html')
    context = {
    'lista_programas': lista_programas,
    'total_programas': lista_programas.count(),
    }
    return HttpResponse(template.render(context, request))

def detalle_programa(request, programa_id):
    programa = get_object_or_404(Programa, id=programa_id)
    cursos = programa.curso_set.all().order_by('-fecha_inicio')
    template = loader.get_template('detalle_programa.html')
    
    context = {
        'programa': programa,
        'cursos': cursos,
    }
    
    return HttpResponse(template.render(context, request))

class ProgramaFormView(FormView):
    form_class = ProgramasForms
    template_name = 'crear_programa.html'
    success_url = '../lista_programas/'
    def form_valid(self, form):
        programa = form.save()
        messages.success(self.request, "Programa creado exitosamente.")
        return super().form_valid(form)
    def form_invalid(self, form):
        messages.error(self.request, "Error al crear el programa.")
        return super().form_invalid(form)