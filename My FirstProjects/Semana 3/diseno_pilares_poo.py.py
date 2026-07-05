class TransaccionPadre:
    """Paso 1 y 2: Clase base que encapsula los datos comunes de una transaccion.""" 
    
    def __init__(self, id_transaccion, valor):
       # Paso 1: Definir atributos protegidos con guion bajo para el blindaje de datos.
        self.id_transaccion = id_transaccion
        self.valor = valor  # Llama al setter para validar el valor inicial.

    @property
    def valor(self):
        """Paso 1: Getter para leer de forma segura el atributo privado _valor."""
        return self._valor
    
    @valor.setter
    def valor(self, nuevo_valor):
        # Paso 1: Setter con logica de validacion para blindar la integridad del dato.
        if nuevo_valor < 0:
            raise ValueError("El valor no puede ser negativo.")
        self._valor = int(nuevo_valor)

    def calcular_impacto(self):
        """Paso 3: Metodo comun base que sera sobreescrito por las clases hijas."""
        raise NotImplementedError("Cada Transaccion implementa su propio metodo.")

    def obtener_detalles(self):
        """Retorna una cadena formateada con los atributos de la transaccion."""
        return f"{self.id_transaccion} | {type(self).__name__} | {self.valor}"

class TransaccionCredito(TransaccionPadre):
        """Paso 2 y 3: Clase hija que hereda de la base y define su propio impacto."""
        def calcular_impacto(self):
            """Paso 3: Polimorfismo - Calcula el impacto del 10% para credito."""
            return round(self.valor * 0.1, 2)
          
class TransaccionDebito(TransaccionPadre):
        """Paso 2 y 3: Clase hija que hereda de la base y define su propio impacto."""
        def calcular_impacto(self):
             """Paso 3: Polimorfismo - Calcula el impacto del 5% para debito."""
             return round(self.valor * 0.05, 2)
        
class TransaccionEfectivo(TransaccionPadre):
        """Paso 2 y 3: Clase hija que hereda de la base y define su propio impacto."""
        def calcular_impacto(self):
             """Paso 3: Polimorfismo - Calcula el impacto del 2% para efectivo."""
             return round(self.valor * 0.02, 2)

def crear_transaccion(tipo, id_transaccion, valor):
     """Fabrica instancias de transacciones segun el tipo especificado."""
     if tipo == "CREDITO":
          return TransaccionCredito(id_transaccion, valor)
     elif tipo == "DEBITO":
          return TransaccionDebito(id_transaccion, valor)
     elif tipo == "EFECTIVO":
          return TransaccionEfectivo(id_transaccion, valor)
     
     raise ValueError("Tipo de transaccion desconocido: '{tipo}'")
     
def leer_transacciones(archivo):
     """Lee el archivo de texto y procesa cada linea para crear las transacciones."""
     transacciones = []
     with open(archivo, "r", encoding="utf-8") as archivo:
          for linea in archivo:
              id_transaccion, tipo, valor = linea.strip().split(",")
              try:
                   transacciones.append(crear_transaccion(tipo, id_transaccion, float(valor)))
              except ValueError as error:
                   print(f"Error al crear la transaccion {id_transaccion}: {error}")
     return transacciones

def ejecutar_programa():
     """Funcion principal que coordina la lectura y muestra de resultados en consola."""
     transacciones = leer_transacciones("transacciones.txt")

     print("\n----Transacciones Cargadas----")
     for t in transacciones:
          print(t.obtener_detalles(), "-> impacto:", t.calcular_impacto())

if __name__ == "__main__":
     ejecutar_programa()
     


