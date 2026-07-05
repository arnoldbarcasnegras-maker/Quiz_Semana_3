# Quiz Semana 3 - Fundamentos de programacion (Pilares de POO)
# Tema: nomina de una empresa leida desde un EXCEL. Aplica los 3 pilares:
# Encapsulamiento, Herencia y Polimorfismo.

import pandas as pd


# 1) CLASE BASE (PADRE): datos comunes + ENCAPSULAMIENTO del salario
class EmpleadoBase:
    """Clase base: encapsula el salario y define el comportamiento comun."""

    def __init__(self, nombre, salario_base, ciudad):
        # Inicializa los atributos comunes de la entidad empleado.
        self.nombre = nombre
        self.ciudad = ciudad
        self._salario_base = salario_base # Paso 1: Activa el setter para validar el salario inicial.

    # GETTER: leer el salario de forma segura
    @property
    def salario_base(self):
        """Paso 1: Getter para leer de forma segura el atributo privado _salario_base."""
        return self._salario_base

    # SETTER: valida ANTES de guardar
    @salario_base.setter
    def salario_base(self, nuevo_salario):
        # Paso 1: Setter con validacion para evitar salarios negativos accidentales.
        if int(nuevo_salario) < 0:
            raise ValueError("El salario no puede tener valor negativo")  
        self._salario_base = int(nuevo_salario)   

    # Metodo comun que CADA HIJA sobreescribe (POLIMORFISMO)
    def calcular_comision(self):
        """Paso 3: Metodo base polimorfico para la ejecucion del Reto Extra."""
        raise NotImplementedError("Cada tipo de empleado calcula su pago de comision.")

    def obtener_informacion(self):
        """Retorna una cadena formateada con la informacion base del empleado."""
        return f"{self.nombre} | {type(self).__name__} | {self.ciudad} | base ${self.salario_base}"


# 2) CLASES HIJAS (HERENCIA)
class EmpleadoPlanta(EmpleadoBase):
    """Paso 2: Clase derivada para empleados vinculados a la planta fija."""
    def calcular_pago(self):
        """Paso 3: Polimorfismo - El empleado de planta recibe un 30% prestacional."""
        return round(self.salario_base * 0.3, 2)
    def calcular_comision(self):
        """Reto Extra: Polimorfismo - Comisión fija del 5% para planta."""
        return round(self.salario_base * 0.05, 2)


class EmpleadoContratista(EmpleadoBase):
    """Paso 2: Clase derivada para prestadores de servicios externos."""
    def calcular_pago(self):
       """Paso 3: Polimorfismo - El contratista recibe exactamente su salario base."""
       return self.salario_base # (POLIFORMISMO): El empleado contratista recibe solo su salario base

    def calcular_comision(self):
           """Reto Extra: Polimorfismo - Los contratistas externos no comisionan (0.0)."""
           return 0.0
      
    
class EmpleadoTemporal(EmpleadoBase):
    """Paso 2: Clase derivada para personal contratado transitoriamente."""
    def calcular_pago(self):
        """Paso 3: Polimorfismo - El temporal recibe un 10% por bonificacion."""
        return round(self.salario_base * 0.1, 2)

    def calcular_comision(self):
            """Reto Extra: Polimorfismo - Comisión fija del 2% para temporales."""
            return round(self.salario_base * 0.02, 2)


# 3) Crear el objeto correcto segun el TIPO
def crear_empleado(nombre, tipo, salario_base, ciudad):
    """Fabrica de objetos: evalua el tipo e instancia la subclase correspondiente."""
    if tipo == "PLANTA":
        return EmpleadoPlanta(nombre, salario_base, ciudad)
    elif tipo == "CONTRATISTA":
        return EmpleadoContratista(nombre, salario_base, ciudad)
    elif tipo == "TEMPORAL":
        return EmpleadoTemporal(nombre, salario_base,ciudad)
    else:
        raise ValueError(f"tipo desconocido) '{tipo}'")
   
    pass


# =====================================================================
# 4) LECTURA DEL EXCEL  --  ¡YA ESTA LISTA!  (no necesitas modificarla)
#    Es ROBUSTA: usa solo las columnas que necesita (aunque el Excel tenga
#    columnas de mas), ignora filas incompletas y salta las invalidas
#    (por ejemplo un salario negativo) sin detener el programa.
# =====================================================================
def leer_empleados_excel(nombre_archivo):
    """Lee empleados desde un Excel y devuelve una lista de objetos Empleado."""
    empleados = []
    df = pd.read_excel(nombre_archivo)

    # Normalizamos los nombres de columna (sin espacios y en minuscula)
    df.columns = [str(c).strip().lower() for c in df.columns]

    # Verificamos que existan las columnas minimas que necesitamos
    columnas_necesarias = {"nombre", "tipo", "salario_base"}
    if not columnas_necesarias.issubset(df.columns):
        faltan = columnas_necesarias - set(df.columns)
        print(f"  [Error] Al Excel le faltan columnas: {faltan}")
        return empleados

    for _, fila in df.iterrows():
        # Saltar filas incompletas (sin nombre, tipo o salario)
        if pd.isna(fila["nombre"]) or pd.isna(fila["tipo"]) or pd.isna(fila["salario_base"]):
            print("  [Aviso] Fila incompleta ignorada.")
            continue

        nombre = str(fila["nombre"]).strip()
        tipo = str(fila["tipo"]).strip().upper()
        salario = fila["salario_base"]
        # 'ciudad' es una columna extra: si no viene, usamos texto vacio
        ciudad = str(fila["ciudad"]).strip() if "ciudad" in df.columns and not pd.isna(fila["ciudad"]) else ""

        try:
            empleado = crear_empleado(nombre, tipo, salario, ciudad)
            if empleado is not None:  # (por si aun no completas crear_empleado)
                empleados.append(empleado)
        except ValueError as error:
            print(f"  [Aviso] Se ignoro {nombre}: {error}")

    return empleados


# =====================================================================
# 5) RETO EXTRA: ¡CREA TU PROPIA FUNCION!
#    Inventa una funcion util que trabaje con la lista de empleados.
#    Elige UNA de estas ideas (o propon la tuya) y programala aqui abajo:
#       * salario_promedio(empleados): promedio de salario_base
#       * empleados_por_ciudad(empleados, ciudad): cuantos hay en esa ciudad
#       * empleado_mejor_pagado(empleados): el de mayor calcular_pago()
#    Documentala con un docstring y luego llamala dentro de ejecutar_quiz().
# =====================================================================
def mi_funcion(empleados):
    """Procesa las comisiones polimorficas de la lista de empleados.
    Muestra el detalle por consola y retorna el gasto total acumulado."""
    print("\n--- Detalle de Comisiones Calculadas ---")
    total_comisiones_empresa = 0
    # Recorre la coleccion de objetos aplicando comportamiento polimorfico
    for emp in empleados:
        comision_individual = emp.calcular_comision()
        total_comisiones_empresa += comision_individual
        print(f"{emp.nombre} ({type(emp).__name__}) -> Comisión: ${comision_individual}")
        
    return f"${total_comisiones_empresa}"
    pass


# 6) Funcion principal
def ejecutar_quiz():
    empleados = leer_empleados_excel("empleados.xlsx")

    print("--- Nomina ---")
    for empleado in empleados:
        # POLIMORFISMO: la misma llamada, distinto resultado segun el tipo
        print(empleado.obtener_informacion(), "-> pago:", empleado.calcular_pago())

        print("\nTotal de comisiones pagadas por la empresa:", mi_funcion(empleados))


# Iniciar el programa
ejecutar_quiz()