import random

class Animal:
    def __init__(self, nombre, tipo, energia=100, posicion_x=0, posicion_y=0):
        self.nombre = nombre
        self.tipo = tipo  # "herbívoro", "carnívoro"
        self.energia = energia
        self.posicion_x = posicion_x
        self.posicion_y = posicion_y
        self.vivo = True

    def mover(self):
        """Mueve el animal aleatoriamente"""
        if self.vivo:
            self.posicion_x += random.randint(-1, 1)
            self.posicion_y += random.randint(-1, 1)
            self.energia -= 5  # Moverse cuesta energía

            if self.energia <= 0:
                self.vivo = False
                print(f"{self.nombre} ha muerto por falta de energía 💀")
            else:
                print(f"{self.nombre} se movió a ({self.posicion_x}, {self.posicion_y}) | Energía: {self.energia}")
        else:
            print(f"{self.nombre} ya no puede moverse (está muerto).")


# Ejemplo de uso
animal1 = Animal("Conejo", "herbívoro")
animal2 = Animal("Lobo", "carnívoro", energia=50)

print("\nSimulación:")
for _ in range(5):
    animal1.mover()
    animal2.mover()
