
import random
import string

class Seguridad:
    def generar_contraseña(self, longitud=8):
        caracteres = string.ascii_letters + string.digits
        return ''.join(random.choice(caracteres) for _ in range(longitud))
