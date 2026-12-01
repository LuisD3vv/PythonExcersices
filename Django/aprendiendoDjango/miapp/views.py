from django.shortcuts import render,HttpResponse,redirect


# Create your views here.

# MVC = Modelo Vista Controlador -> Acciones (metodos)

# MVT = Modelo Template Vista  (asi se conocen en django)

layout = """

"""

def index(request):
        html = """
        <h1>Inicio<h1>                    
        <p>Annos hasta el 2050</p>
        <ul>

        """
        year  = 2021
        while year <= 2050:
                if year % 2==0:
                        html += f"<li> {str(year)} </li>"
                year+=1
        html += "</ul>"
        
        year = 2026
        hasta = range(2026,2051)
        
        nombre = 'Luis Aguilar'
        lenguajes = ['javascript','Python','C','PHP']
        
        # Pasamos datos desde la vista, al template mediante un diccionario
        return render(request,'index.html',{
                'title':'Inicio',
                'mi_variable':'Soy un dato que viene desde la vista',
                'nombre':nombre,
                'lenguajes':lenguajes,
                "years":hasta
        })

def hola_mundo(request):
        return render(request,'hola_mundo.html')


def pagina(request,redirigir=0):
        if redirigir == 1:
                # La redireccion tambien funciona solo con el nombre de la url
                return redirect('contacto',nombre="Luis",apellidos="Ag") 
        return render(request,'pagina.html')

# parametros opcionales.
def contacto(request,nombre="",apellidos=""):
        html = ""
        
        if nombre and apellidos:
                html += "<p>El nombre completo es:</p>"
                html += f"<h3>{nombre} {apellidos}</h3>"
                
        return HttpResponse(layout+f"<h2>Contacto</h2>"+html)