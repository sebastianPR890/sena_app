from pyexpat.errors import messages
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.views.generic.edit import FormView

from .forms import InstructorForm
from .models import Instructor

# Create your views here.

def instructores(request):
    lista_instructores = Instructor.objects.all().order_by('apellido', 'nombre')
    template = loader.get_template('lista_instructores.html')
    context = {
    'lista_instructores': lista_instructores,
    'total_instructores': lista_instructores.count(),
    }
    
    return HttpResponse(template.render(context, request))

def detalle_instructor(request, instructor_id):
    instructor = get_object_or_404(Instructor, id=instructor_id)
    cursos_coordinados = instructor.cursos_coordinados.all()
    cursos_impartidos = instructor.cursos_impartidos.all()
    template = loader.get_template('detalle_instructor.html')
    
    context = {
        'instructor': instructor,
        'cursos_coordinados': cursos_coordinados,
        'cursos_impartidos': cursos_impartidos,
    }
    
    return HttpResponse(template.render(context, request))

class InstructorFormView(FormView):
    form_class = InstructorForm
    template_name = 'crear_instructor.html'
    success_url = '../instructoresinstructores/'
    def form_valid(self, form):
        instructor = form.save()
        messages.success(
            self.request, f"El instructor {instructor.nombre} {instructor.apellido} se ha creado correctamente."
            )
        return super().form_valid(form)
    def form_invalid(self, form):
        messages.error(
            self.request, "Error al crear el instructor. Por favor, corrige los errores."
            )
        return super().form_invalid(form)