# ==============================================================
# Practico 2: Funciones en Python
# Tecnologica Universitaria en Programacion a Distancia - UTN
# ==============================================================

# 1. Funcion que imprime "Hola Mundo!"
def imprimir_hola_mundo():
    print("Hola Mundo!")

# 2. Saludo personalizado
def saludar_usuario(nombre):
    return f"Hola {nombre}!"

# 3. Informacion personal
def informacion_personal(nombre, apellido, edad, residencia):
    print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}.")

# 4. area y perimetro del circulo
def calcular_area_circulo(radio):
    return 3.14159 * radio ** 2

def calcular_perimetro_circulo(radio):
    return 2 * 3.14159 * radio

# 5. Convertir segundos a horas
def segundos_a_horas(segundos):
    return segundos / 3600

# 6. Tabla de multiplicar del 1 al 10
def tabla_multiplicar(numero):
    print(f"Tabla del {numero}:")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

# 7. Operaciones basicas (devuelve tupla)
def operaciones_basicas(a, b):
    suma = a + b
    resta = a - b
    multiplicacion = a * b
    # Evitamos division por cero
    if b != 0:
        division = a / b
    else:
        division = "Error: no se puede dividir por cero"
    return (suma, resta, multiplicacion, division)

# 8. Calcular IMC
def calcular_imc(peso, altura):
    return peso / (altura ** 2)

# 9. Celsius a Fahrenheit
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# 10. Promedio de tres numeros
def calcular_promedio(a, b, c):
    return (a + b + c) / 3


# ==============================================================
# PROGRAMA PRINCIPAL (aqui se prueban todas las funciones)
# ==============================================================

if __name__ == "__main__":
    print("=== Practico 2 - Funciones en Python ===\n")
    
    # 1
    imprimir_hola_mundo()
    print()
    
    # 2
    nombre = input("Ingresa tu nombre: ")
    print(saludar_usuario(nombre))
    print()
    
    # 3
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = int(input("Edad: "))
    residencia = input("Ciudad/Pais donde vivis: ")
    informacion_personal(nombre, apellido, edad, residencia)
    print()
    
    # 4
    radio = float