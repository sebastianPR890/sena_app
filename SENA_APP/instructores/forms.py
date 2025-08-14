from django import forms
from .models import Instructor

class InstructorForm(forms.Form):
    documento_identidad = forms.CharField(max_length=20, label='Documento de Identidad:')
    tipo_documento = forms.ChoiceField(choices=Instructor.TIPO_DOCUMENTO_CHOICES,label='Tipo de Documento:')
    nombre = forms.CharField(max_length=100, label='Nombre:')
    apellido = forms.CharField(max_length=100, label='Apellido:')
    telefono = forms.CharField(max_length=10, label='Teléfono:')
    correo = forms.EmailField(label='Correo Electrónico:')
    fecha_nacimiento = forms.DateField(label='Fecha de Nacimiento:')
    ciudad = forms.CharField(max_length=100, label='Ciudad:')
    direccion = forms.CharField(widget=forms.Textarea, label='Dirección:')
    nivel_educativo = forms.ChoiceField(choices=Instructor.NIVEL_EDUCATIVO_CHOICES, label='Nivel Educativo:')
    especialidad = forms.CharField(max_length=100, label='Especialidad:')
    anos_experiencia = forms.IntegerField(min_value=0, label='Años de Experiencia:')
    activo = forms.BooleanField(initial=True, label='Activo')
    fecha_vinculacion = forms.DateField(label='Fecha de Vinculación:')
    fecha_registro = forms.DateTimeField(label='Fecha de Registro:')
    def clean(self):
        cleaned_data = super().clean()
        documento = cleaned_data.get('documento_identidad')
        nombre = cleaned_data.get('nombre')
        apellido = cleaned_data.get('apellido')
        if not documento or not nombre or not apellido:
            raise forms.ValidationError("Todos los campos son obligatorios.")
        return cleaned_data
    def clean_documento_identidad(self):
        documento = self.cleaned_data['documento_identidad']
        if not documento.isdigit():
            raise forms.ValidationError("El documento debe contener solo números.")
        return documento
        
        
    def save(self):
        """Método para guardar el instructor en la base de datos"""
        try:
            instructor = Instructor.objects.create(
                documento_identidad=self.cleaned_data['documento_identidad'],
                tipo_documento=self.cleaned_data['tipo_documento'],
                nombre=self.cleaned_data['nombre'],
                apellido=self.cleaned_data['apellido'],
                telefono=self.cleaned_data.get('telefono', ''),
                correo=self.cleaned_data.get('correo', ''),
                fecha_nacimiento=self.cleaned_data['fecha_nacimiento'],
                ciudad=self.cleaned_data.get('ciudad', ''),
                direccion=self.cleaned_data.get('direccion', ''),
                nivel_educativo=self.cleaned_data['nivel_educativo'],
                especialidad=self.cleaned_data['especialidad'],
                anos_experiencia=self.cleaned_data['anos_experiencia'],
                activo=self.cleaned_data.get('activo', True),
                fecha_vinculacion=self.cleaned_data['fecha_vinculacion'],
                fecha_registro=self.cleaned_data['fecha_registro']
            )
            return instructor
        except Exception as e:
            raise forms.ValidationError(f"Error al crear el instructor: {str(e)}")