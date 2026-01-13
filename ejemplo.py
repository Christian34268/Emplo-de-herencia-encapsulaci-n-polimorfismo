# Clase padre (base): Electrodomestico
class Electrodomestico:
    def __init__(self, nombre):
        self.nombre = nombre

    def encender(self):
        print(f"El {self.nombre} está encendido.")


# Clase hija: Lavadora
class Lavadora(Electrodomestico):
    def __init__(self, nombre, marca):
        super().__init__(nombre)
        self.__marca = marca

    def encender(self):
        print(f"La lavadora {self.__marca} está lavando.")

    def get_marca(self):
        return self.__marca


# Clase hija: Nevera
class Nevera(Electrodomestico):
    def __init__(self, nombre, temperatura=4):
        super().__init__(nombre)
        self.__temperatura = temperatura

    def encender(self):
        print(f"La nevera está enfriando a {self.__temperatura}°C.")

    def ajustar_temperatura(self, nueva_temp):
        if 0 <= nueva_temp <= 10:
            self.__temperatura = nueva_temp
        else:
            print("Temperatura fuera de rango seguro.")


# ==================================================================
"""Programa Principal"""
if __name__ == "__main__":
    # Crear instancias
    electro = Electrodomestico("Microondas")
    lavadora = Lavadora("Lavadora LG", "LG")
    nevera = Nevera("Nevera Samsung", 3)

    # Demostrar polimorfismo
    electro.encender()
    lavadora.encender()
    nevera.encender()

    # Demostrar encapsulación
    print(f"Marca de la lavadora: {lavadora.get_marca()}")
    nevera.ajustar_temperatura(2)
    nevera.encender()
    # Demostrar polimorfismo: mismo metodo, comportamiento distinto
    electro.encender()   # Comportamiento base
    lavadora.encender()  # Comportamiento específico
    nevera.encender()    # Comportamiento específico

    # Demostrar encapsulación: acceso controlado
    print(f"Marca de la lavadora: {lavadora.get_marca()}")
    nevera.ajustar_temperatura(2)
    nevera.encender()  # Muestra la nueva temperatura

