import math
import random
import datetime
import os
import statistics
import turtle

# -------------------------------
# FUNCIONES CREADAS POR EL USUARIO
# -------------------------------

def calcular_area_circulo(radio: float) -> float:
    return math.pi * (radio ** 2)

def generar_password(longitud: int = 8) -> str:
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
    return ''.join(random.choice(caracteres) for _ in range(longitud))

def promedio_lista(lista: list) -> float:
    return statistics.mean(lista)

def validar_usuario(usuario: str, password: str) -> bool:
    return usuario == "admin" and password == "1234"

def contar_palabras(texto: str) -> int:
    return len(texto.split())

# -------------------------------
# FUNCIONES NUEVAS
# -------------------------------

def es_numero_primo(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def calcular_descuento(precio: float, porcentaje: float) -> float:
    return round(precio - (precio * porcentaje / 100), 2)

def mostrar_fecha_actual() -> str:
    return datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

# -------------------------------
# FUNCIÓN DEL LOGO DEL BÚHO
# -------------------------------

def dibujar_logo_buho():
    t = turtle.Turtle()
    t.speed(5)
    t.width(4)

    # Cabeza
    t.color("brown")
    t.begin_fill()
    t.circle(80)
    t.end_fill()

    # Ojos
    t.up()
    t.goto(-40, 40)
    t.down()
    t.color("white")
    t.begin_fill()
    t.circle(25)
    t.end_fill()

    t.up()
    t.goto(40, 40)
    t.down()
    t.begin_fill()
    t.circle(25)
    t.end_fill()

    # Pupilas
    t.color("black")
    t.up()
    t.goto(-40, 50)
    t.down()
    t.begin_fill()
    t.circle(10)
    t.end_fill()

    t.up()
    t.goto(40, 50)
    t.down()
    t.begin_fill()
    t.circle(10)
    t.end_fill()

    # Pico
    t.color("orange")
    t.up()
    t.goto(0, 20)
    t.down()
    t.begin_fill()
    t.circle(15)
    t.end_fill()

    # Sonrisa
    t.color("black")
    t.up()
    t.goto(-30, -10)
    t.setheading(-60)
    t.down()
    t.circle(40, 120)

    # Plumas del pecho
    t.color("brown")
    for i in range(3):
        t.up()
        t.goto(-40 + (i * 40), -60)
        t.down()
        t.begin_fill()
        t.circle(20)
        t.end_fill()

    # Texto CBTA 217
    t.up()
    t.goto(-70, -140)
    t.color("green")
    t.write("CBTA 217", font=("Arial", 28, "bold"))

    turtle.done()

# -------------------------------
# MENÚ PRINCIPAL
# -------------------------------

def menu():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Calcular área de un círculo")
        print("2. Generar contraseña aleatoria")
        print("3. Calcular promedio de una lista")
        print("4. Validar usuario")
        print("5. Contar palabras en un texto")
        print("6. Verificar si un número es primo")
        print("7. Calcular descuento en un precio")
        print("8. Mostrar fecha y hora actual")
        print("9. Mostrar directorio actual")
        print("10. Dibujar logo del búho CBTA 217")
        print("0. Salir")

        opcion = input("Selecciona una opción: ")

        try:
            if opcion == "1":
                radio = float(input("Ingresa el radio: "))
                print("Área:", calcular_area_circulo(radio))

            elif opcion == "2":
                longitud = int(input("Longitud de la contraseña: "))
                print("Contraseña generada:", generar_password(longitud))

            elif opcion == "3":
                datos = input("Ingresa números separados por coma: ")
                lista = [float(x) for x in datos.split(",")]
                print("Promedio:", promedio_lista(lista))

            elif opcion == "4":
                usuario = input("Usuario: ")
                password = input("Contraseña: ")
                print("Validación:", validar_usuario(usuario, password))

            elif opcion == "5":
                texto = input("Ingresa un texto: ")
                print("Número de palabras:", contar_palabras(texto))

            elif opcion == "6":
                numero = int(input("Ingresa un número: "))
                print(numero, "es primo?", es_numero_primo(numero))

            elif opcion == "7":
                precio = float(input("Precio original: "))
                porcentaje = float(input("Porcentaje de descuento: "))
                print("Precio final:", calcular_descuento(precio, porcentaje))

            elif opcion == "8":
                print("Fecha y hora actual:", mostrar_fecha_actual())

            elif opcion == "9":
                print("Directorio actual:", os.getcwd())

            elif opcion == "10":
                print("Abriendo ventana del logo...")
                dibujar_logo_buho()

            elif opcion == "0":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción inválida, intenta de nuevo.")

        except Exception as e:
            print("Error:", e)

# -------------------------------
# EJECUCIÓN DEL PROGRAMA
# -------------------------------
if __name__ == "__main__":
    menu()

