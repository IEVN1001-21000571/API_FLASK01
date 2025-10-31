from wtforms import EmailField, Form
from wtforms import StringField, IntegerField, BooleanField, PasswordField

from wtforms import validators

class UserForm(Form):
    # Corregido: DataRequired
    matricula=IntegerField('Matricula', [validators.DataRequired()])
    
    # Corregido: DataRequired
    nombre=StringField('Nombre', [
        validators.DataRequired(),
        validators.Length(min=1, max=50)
    ])
    
    # Corregido: DataRequired
    apellido=StringField('Apellido', [
        validators.DataRequired(),
        validators.Length(min=1, max=50)
    ])
    
    email=EmailField('Correo',[
        validators.Email(message='Ingrese un correo válido')
    ])