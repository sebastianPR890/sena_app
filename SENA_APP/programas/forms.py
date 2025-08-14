from django import forms
from .models import Programa

#deja todo en una linea como codigo
class ProgramasForms(forms.Form):
    codigo = forms.CharField(max_length=20, label='Código del Programa:', required=True)
    nombre = forms.CharField(max_length=200, label='Nombre del Programa:', required=True)
    nivel_formacion = forms.ChoiceField(choices=Programa.NIVEL_FORMACION_CHOICES, label='Nivel de Formación:', required=True)
    modalidad = forms.ChoiceField(choices=Programa.MODALIDAD_CHOICES, label='Modalidad:', required=True)
    duracion_meses = forms.IntegerField(min_value=1, label='Duración (Meses):', required=True)
    duracion_horas = forms.IntegerField(min_value=1, label='Duración (Horas):', required=True)
    descripcion = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 50}), label='Descripción:', required=True)
    competencias = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 50}), label='Competencias:', required=True)
    perfil_egreso = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 50}), label='Perfil de Egreso:', required=True)
    requisitos_ingreso = forms.CharField(widget=forms.Textarea(attrs={'rows': 4, 'cols': 50}), label='Requisitos de Ingreso:', required=True)
    centro_formacion = forms.CharField(max_length=200, label='Centro de Formación:', required=True)
    regional = forms.CharField(max_length=100, label='Regional:', required=True)
    estado = forms.ChoiceField(choices=Programa.ESTADO_CHOICES, label='Estado:', required=True)
    fecha_creacion = forms.DateField(label='Fecha de Creación:', widget=forms.DateInput(attrs={'type': 'date'}), required=True)
    fecha_registro = forms.DateTimeField(label='Fecha de Registro:', widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}), required=False)
    def clean(self):
        cleaned_data = super().clean()
        codigo = cleaned_data.get('codigo')
        nombre = cleaned_data.get('nombre')
        nivel_formacion = cleaned_data.get('nivel_formacion')
        modalidad = cleaned_data.get('modalidad')
        estado = cleaned_data.get('estado')
        # Validar campos obligatorios principales
        if not codigo or not nombre or not nivel_formacion or not modalidad or not estado:
            raise forms.ValidationError("Los campos código, nombre, nivel de formación, modalidad y estado son obligatorios.")
        return cleaned_data
    def clean_codigo(self):
        """Validación específica para el código del programa"""
        codigo = self.cleaned_data.get('codigo')
        if codigo:
            # Verificar que el código no esté vacío y tenga formato válido
            codigo = codigo.strip().upper()
            if len(codigo) < 10:
                raise forms.ValidationError("El código debe tener al menos 10 caracteres.")
            # Verificar que no contenga letras
            if not codigo.isdigit():
                raise forms.ValidationError("El codigo solo puede contener números.")
        return codigo
    def clean_duracion_meses(self):
        """Validación para la duración en meses"""
        duracion_meses = self.cleaned_data.get('duracion_meses')
        if duracion_meses is not None and duracion_meses > 60:
            raise forms.ValidationError("La duración no puede exceder 60 meses (5 años).")
        return duracion_meses
    def clean_duracion_horas(self):
        """Validación para la duración en horas"""
        duracion_horas = self.cleaned_data.get('duracion_horas')
        if duracion_horas is not None and duracion_horas > 5000:
            raise forms.ValidationError("La duración no puede exceder 5000 horas.")
        return duracion_horas
    def save(self):
        """Método para guardar el programa en la base de datos"""
        try:
            programa = Programa.objects.create(
                codigo=self.cleaned_data['codigo'],
                nombre=self.cleaned_data['nombre'],
                nivel_formacion=self.cleaned_data['nivel_formacion'],
                modalidad=self.cleaned_data['modalidad'],
                duracion_meses=self.cleaned_data['duracion_meses'],
                duracion_horas=self.cleaned_data['duracion_horas'],
                descripcion=self.cleaned_data['descripcion'],
                competencias=self.cleaned_data['competencias'],
                perfil_egreso=self.cleaned_data['perfil_egreso'],
                requisitos_ingreso=self.cleaned_data['requisitos_ingreso'],
                centro_formacion=self.cleaned_data['centro_formacion'],
                regional=self.cleaned_data['regional'],
                estado=self.cleaned_data['estado'],
                fecha_creacion=self.cleaned_data['fecha_creacion'],
                fecha_registro=self.cleaned_data.get('fecha_registro')
            )
            return programa
        except Exception as e:
            raise forms.ValidationError(f"Error al crear el programa: {str(e)}")