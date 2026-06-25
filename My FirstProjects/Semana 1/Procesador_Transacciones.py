# ==========================================
# PASO 1: EXTRACCIÓN Y TIPADO DE DATOS
# Función para leer el archivo de texto y transformar
# las cadenas planas en diccionarios estructurados.
# ==========================================
def Leer_Almacenar_Datos(nombre_archivo):
    transacciones = []
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.split(",")
            transaccion = {
                "ID": partes[0],
                "Tipo": partes[1],
                "Monto": int(partes[2]),
             }
            transacciones.append(transaccion)
    return transacciones

# ==========================================
# PASO 2: AGREGACIÓN Y MÉTRICAS FINANCIERAS
# Función analítica que recorre la colección de datos
# para consolidar el monto total de las transacciones.
# ==========================================
def Calcular_Monto_Total(transacciones):
    total=0
    for transaccion in transacciones:
        total = total + transaccion["Monto"]
    return total   
 
# ==========================================
# PASO 3: SEGMENTACIÓN Y FILTRADO AVANZADO
# Función parametrizada para aislar subconjuntos de datos
# según criterios específicos de negocio (ej. Tipo de pago).
# ==========================================
def Filtar_por_Tipo(transacciones,Tipo):
    lista_filtrada = []
    for transaccion in transacciones:
        if transaccion["Tipo"] == Tipo:
            lista_filtrada.append(transaccion)
    return lista_filtrada

# ==========================================
# PASO 4: ORQUESTACIÓN PRINCIPAL DEL SISTEMA
# Función controladora que coordina el flujo de datos,
# ejecuta los cálculos y presenta los reportes finales.
# ==========================================
def ejecutar_sistema():
    transacciones = Leer_Almacenar_Datos("Transacciones.txt")
    
    total=Calcular_Monto_Total(transacciones)
    print("El valor total de las transacciones:",total)

    efectivo=Filtar_por_Tipo(transacciones, "EFECTIVO")
    print("transacciones de EFECTIVO:")
    for transaccion in efectivo:
        print("lista filtrada:")
        print(efectivo)
        print("Cantidad filtrada:")
        print(len(efectivo))
       
ejecutar_sistema()