class Figura:
    """Clase base abstracta para figuras geométricas."""
    def __init__(self, nombre):
        self.nombre = nombre

    def calcular_area(self):
        """Método abstracto para calcular el área."""
        raise NotImplementedError

    def calcular_perimetro(self):
        """Método abstracto para calcular el perímetro."""
        raise NotImplementedError

class Circulo(Figura):
    """Clase para representar un círculo."""
    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = self.validar_entrada(radio, "radio")

    def validar_entrada(self, valor, nombre_campo):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"{self.nombre}: El {nombre_campo} debe ser un número positivo.")
        return float(valor)

    def calcular_area(self):
        return 3.14159 * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * 3.14159 * self.radio

class Cuadrado(Figura):
    """Clase para representar un cuadrado."""
    def __init__(self, lado):
        super().__init__("Cuadrado")
        self.lado = self.validar_entrada(lado, "lado")

    def validar_entrada(self, valor, nombre_campo):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"{self.nombre}: El {nombre_campo} debe ser un número positivo.")
        return float(valor)

    def calcular_area(self):
        return self.lado ** 2

    def calcular_perimetro(self):
        return 4 * self.lado

class Triangulo(Figura):
    """Clase para representar un triángulo."""
    def __init__(self, base, altura, lado1, lado2, lado3):
        super().__init__("Triángulo")
        self.base = self.validar_entrada(base, "base")
        self.altura = self.validar_entrada(altura, "altura")
        self.lado1 = self.validar_entrada(lado1, "lado 1")
        self.lado2 = self.validar_entrada(lado2, "lado 2")
        self.lado3 = self.validar_entrada(lado3, "lado 3")

    def validar_entrada(self, valor, nombre_campo):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"{self.nombre}: El {nombre_campo} debe ser un número positivo.")
        return float(valor)

    def calcular_area(self):
        return (self.base * self.altura) / 2

    def calcular_perimetro(self):
        return self.lado1 + self.lado2 + self.lado3

class Rectangulo(Figura):
    """Clase para representar un rectángulo."""
    def __init__(self, base, altura):
        super().__init__("Rectángulo")
        self.base = self.validar_entrada(base, "base")
        self.altura = self.validar_entrada(altura, "altura")

    def validar_entrada(self, valor, nombre_campo):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"{self.nombre}: La {nombre_campo} debe ser un número positivo.")
        return float(valor)

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)