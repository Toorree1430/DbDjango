from django.contrib import messages
from django.forms import modelform_factory
from django.shortcuts import get_object_or_404, redirect, render

from personas.models import Domicilio, Persona
from personas.forms import DomicilioForm, PersonaForm

# Create your views here.
def detallePersona(request, id):
    persona = get_object_or_404(Persona, pk=id) ##pk primary key
    domicilio = persona.domicilio
    return render(request,'personas/detalle.html',{'persona': persona, 'domicilio': domicilio})
#PersonaForm = modelform_factory(Persona, exclude=[])

def nuevaPersona(request):
    if request.method == 'POST':
        formaPersona = PersonaForm(request.POST)
        if formaPersona.is_valid():
            formaPersona.save()
            return redirect('inicio')
    else:
        formaPersona = PersonaForm()
        
    return render(request, 'personas/nuevo.html', {'formaPersona': formaPersona})


def editarPersona(request, id):
    persona = get_object_or_404(Persona, pk=id)
    if request.method == 'POST':
        formaPersona = PersonaForm(request.POST, instance=persona)
        if formaPersona.is_valid():
            formaPersona.save()
            messages.success(request, 'This person was updated correctly')
            return redirect('inicio')
    else:
        formaPersona = PersonaForm(instance=persona)
        
    return render(request, 'personas/editar.html', {'formaPersona': formaPersona})

def eliminarPersona(request, id):
    persona = get_object_or_404(Persona, pk=id)
    if request.method == 'POST':
        persona.delete()
        return redirect('inicio') 
    return render(request, 'personas/eliminar_persona.html', {'persona': persona})

def nuevoDomicilio(request):
    if request.method == 'POST':
        formadomicilio = DomicilioForm(request.POST)
        if formadomicilio.is_valid():
            formadomicilio.save()
            return redirect('inicio')
    else:
        formadomicilio = DomicilioForm()
        
    return render(request, 'personas/domicilio.html', {'formadomicilio': formadomicilio})
