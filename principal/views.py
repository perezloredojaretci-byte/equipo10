from django.shortcuts import render

def inicio(request):
    return render(request, "inicio.html")
def registro_estudiante(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        apellidop = request.POST.get('apellidop')
        apellidom = request.POST.get('apellidom')
        correo = request.POST.get('correo')
        materia = request.POST.get('materia')
        maestro = request.POST.get('maestro')
        numdelista = request.POST.get('numdelista')
        semestre = request.POST.get('semestre')
        grado = request.POST.get('grado')
        especialidad = request.POST.get('especialidad')

        print('Tus datos registrados son:')
        print('Nombre:', nombre)
        print('Apellido Paterno:', apellidop)
        print('Apellido Materno:', apellidom)
        print('Correo:', correo)
        print('Materia:', materia)
        print('Maestro:', maestro)
        print('Numero de lista:', numdelista)
        print('semestre:', semestre)
        print('Grupo:', grado)
        print('Especialidad:', especialidad)

    return render(request, "registroestudiante.html")