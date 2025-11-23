from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User
from django.core.exceptions import ValidationError
import datetime

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(label='Nombre', max_length=150)
    last_name = forms.CharField(label='Apellido', max_length=150)
    cedula = forms.CharField(label='Cédula', max_length=50)
    fecha_nacimiento = forms.DateField(
        label='Fecha de nacimiento',
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=False
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'cedula', 'email', 'fecha_nacimiento', 'password1', 'password2')

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get('fecha_nacimiento')
        if fecha:
            if fecha > datetime.date.today():
                raise ValidationError("La fecha de nacimiento no puede ser en el futuro.")
        return fecha

    def clean_cedula(self):
        ced = self.cleaned_data.get('cedula')
        if User.objects.filter(cedula=ced).exists():
            raise ValidationError("Esta cédula ya está registrada.")
        return ced
