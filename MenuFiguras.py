import blessed
from Figuras import Circulo, Cuadrado, Triangulo, Rectangulo

# Initialize blessed terminal
term = blessed.Terminal()

class Menu:
    """Clase para manejar el menú y la interacción con el usuario."""
    def __init__(self):
        self.opciones = {
            '1': 'Círculo',
            '2': 'Cuadrado',
            '3': 'Triángulo',
            '4': 'Rectángulo',
            '5': 'Salir'
        }

    def mostrar_menu(self):
        """Muestra el menú de opciones."""
        print(term.clear)
        print(term.center(term.white_on_blue("=== Calculadora de Áreas y Perímetros ===")))
        print(term.center(term.green("--- Seleccione una figura ---")))
        for key, value in self.opciones.items():
            print(term.center(f"{key}. {value}"))
        print(term.center(term.blue("------------------------------------")))

    def obtener_opcion(self):
        """Pide al usuario que elija una opción y valida la entrada."""
        while True:
            opcion = input(term.yellow("Ingrese su opción: ")).strip()
            if opcion in self.opciones:
                return opcion
            else:
                print(term.red(f"Opción no válida. Por favor, elija un número del 1 al {len(self.opciones)}."))

    def manejar_opcion(self, opcion):
        """Ejecuta la lógica para la opción seleccionada."""
        if opcion == '1':
            self.calcular_circulo()
        elif opcion == '2':
            self.calcular_cuadrado()
        elif opcion == '3':
            self.calcular_triangulo()
        elif opcion == '4':
            self.calcular_rectangulo()
        elif opcion == '5':
            print(term.green("\n¡Hasta luego! El programa ha finalizado."))
            return False
        return True

    def calcular_circulo(self):
        try:
            radio = float(input(term.cyan("Ingrese el radio del círculo: ")))
            circulo = Circulo(radio)
            print(term.green(f"El área del {circulo.nombre} es: {circulo.calcular_area():.2f}"))
            print(term.green(f"El perímetro del {circulo.nombre} es: {circulo.calcular_perimetro():.2f}"))
        except (ValueError) as e:
            print(term.red(f"Error: {e}"))
        finally:
            input(term.magenta("\nPresione Enter para continuar..."))

    def calcular_cuadrado(self):
        try:
            lado = float(input(term.cyan("Ingrese la longitud del lado del cuadrado: ")))
            cuadrado = Cuadrado(lado)
            print(term.green(f"El área del {cuadrado.nombre} es: {cuadrado.calcular_area():.2f}"))
            print(term.green(f"El perímetro del {cuadrado.nombre} es: {cuadrado.calcular_perimetro():.2f}"))
        except (ValueError) as e:
            print(term.red(f"Error: {e}"))
        finally:
            input(term.magenta("\nPresione Enter para continuar..."))

    def calcular_triangulo(self):
        try:
            base = float(input(term.cyan("Ingrese la base del triángulo para el área: ")))
            altura = float(input(term.cyan("Ingrese la altura del triángulo para el área: ")))
            lado1 = float(input(term.cyan("Ingrese la longitud del primer lado para el perímetro: ")))
            lado2 = float(input(term.cyan("Ingrese la longitud del segundo lado para el perímetro: ")))
            lado3 = float(input(term.cyan("Ingrese la longitud del tercer lado para el perímetro: ")))
            triangulo = Triangulo(base, altura, lado1, lado2, lado3)
            print(term.green(f"El área del {triangulo.nombre} es: {triangulo.calcular_area():.2f}"))
            print(term.green(f"El perímetro del {triangulo.nombre} es: {triangulo.calcular_perimetro():.2f}"))
        except (ValueError) as e:
            print(term.red(f"Error: {e}"))
        finally:
            input(term.magenta("\nPresione Enter para continuar..."))

    def calcular_rectangulo(self):
        try:
            base = float(input(term.cyan("Ingrese la base del rectángulo: ")))
            altura = float(input(term.cyan("Ingrese la altura del rectángulo: ")))
            rectangulo = Rectangulo(base, altura)
            print(term.green(f"El área del {rectangulo.nombre} es: {rectangulo.calcular_area():.2f}"))
            print(term.green(f"El perímetro del {rectangulo.nombre} es: {rectangulo.calcular_perimetro():.2f}"))
        except (ValueError) as e:
            print(term.red(f"Error: {e}"))
        finally:
            input(term.magenta("\nPresione Enter para continuar..."))

    def ejecutar(self):
        """Bucle principal del programa."""
        continuar = True
        while continuar:
            self.mostrar_menu()
            opcion_elegida = self.obtener_opcion()
            continuar = self.manejar_opcion(opcion_elegida)

if __name__ == "__main__":
    app = Menu()
    app.ejecutar()
