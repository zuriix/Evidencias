from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI(
		title="API de programación agéntica - EPII Diurno", description= "Elaborado por Zuriel Alvarez",
		version="1.0.0",
		contact={"name":"Zuriel Alvarez", "email":"zaalvarezc@ul.edu.co"})

@app.get("/")
def initialEndpoint():
	return{"message": "Hola mundo"}
@app.get("/exercise1")
def exercise1():
	Nombre = "Zuriel"
	return {"exercise": 1,"value":Nombre}

@app.get("/exercise2")
def exercise2():
	print("ejercicio 2, num1=2 y num2=3")
	num1=2
	num2=3
	suma=num1+num2
	return {"exersice2": f"La suma de num1= {num1} y num2= {num2} es igual a {suma}"}

@app.get("/exercise3")
def exercise3():
	Estado=""
	num1=16
	if num1 % 2 == 0:
	  Estado="par"
	else:
	  Estado="impar"

	return{"exersice3": f"El numero es {num1} y es {Estado}"}

@app.get("/exercise4")
def exercise4():
	lista1=["Manzana", "Pera", "Uva", "Fresa"]
	lista_recorrida=[]
	for i in lista1:
	  recorrido= f"Item recorrido {i}"
	  lista_recorrida.append(recorrido)

	return {"exercise4": f"la lista recorrida es {lista1}",
	        "Items recorridos": lista_recorrida}

@app.get("/exercise5")
def exercise5(a:int,b:int):
	mul= a * b
	return f"la multiplicacion de a= {a} y b= {b} es igual a {mul}"

@app.get("/exercise6")
def exercise6():
	return {"Nombre": "Zuriel Alvarez",
		"Edad": 21,
		"Ciudad": "Barranquilla",
		"Barrio": "7 de abril",
		"Codigo_postal": "080013"}

@app.get("/exercise7")
def exercise7():
	usuario1 = {"nombre": "Zuriel Alvarez",
       			"ciudad": "Barranquilla",
       			"Barrio": "7 de abril",
        		"Codigo_postal": "080013"}
    
    
	Claves = list(usuario1.keys())
 
	return {"exercise7": "Estas son las etiquetas de mi diccionario",
        	"Claves": Claves}



class Producto(BaseModel):
    id: int
    nombre: str
    precio: float

@app.get("/exercise8")
def get_producto():
	Mi_Producto = Producto(id=1, nombre="Laptop Dell", precio=899.99)
    
	return Mi_Producto

@app.get("/exercise9")
def exercise9(a: int, b: int):
    try:
        resultado = a / b
        return {"resultado": resultado}
    
    except ZeroDivisionError:
        return {"error": "No puedes dividir entre 0, vuelve a intentarlo"}
    
    except Exception as e:
        return {"error": f"Ocurrió algo raro: {str(e)}"}

@app.get("/exercise10")
def exercise10():
	numeros=[i for i in range (1,11)]
		
	return {"lista del 1 al 10": numeros}


@app.get("/exercise11")
def exercise11():
	Lista_original=[1,2,3]
	Lista_duplicada=[]
	Lista_duplicada=Lista_original*2

	return {"Lista original": Lista_original,
		"Lista duplicada": Lista_duplicada}

@app.get("/exercise12")
def exercise12(num:int):
	if num>2:
		return f"{num} es mayor que 2"
	else:
		return f"{num} no es mayor que 2"

@app.get("/exercise13")
def exercise13():
    try:
        
        with open("datos.txt", "r") as mi_archivo:
            
            texto = mi_archivo.read()
            return {"mensaje": "Archivo leído con éxito", "contenido": texto}

    except FileNotFoundError:
        
        return {"error": "Lo siento, no encontré el archivo datos.txt"}

    except Exception as e:
        return {"error": f"Algo salió mal: {str(e)}"}

@app.get("/exercise14")
def exercise14():
    
    mi_dict = {"status": "ok", "tecnologia": "FastAPI", "servidor": "AWS"}
    
    
    json_string = json.dumps(mi_dict)
    
    
    return {
        "como_dict": mi_dict,
        "como_texto_json": json_string
    }
