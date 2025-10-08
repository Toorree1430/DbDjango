from django.http import HttpResponse
from django.shortcuts import render

from personas.models import Persona,Domicilio

#Create your views here.
def bienvenido(request): #En este ejemplo vamos a pasar una plantilla HTML
    #mensajes = {'msg1': 'Valor mensaje 1','msg2':'Valor mensaje 2'}
    no_personas_var = Persona.objects.count()
    personas_ordenadas = Persona.objects.all().order_by('-id')
    domicilio = Domicilio.objects.all()
    return render(request, 'bienvenido.html', {'no_personas': no_personas_var, 'personas':personas_ordenadas, 'domicilios':domicilio}) #El resultado de el diccionario mensaje tambien lo podemos desplegar aqui 

def despedirse(request):
    return HttpResponse('Adios desde Django')

def contacto(request):
    return HttpResponse('isaac 850-517-5610')

def detallePersona(request, id):
    persona = Persona.objects.get(pk=id) ##pk primary key
    return render(request,'personas/detalle.html',{'persona': persona})