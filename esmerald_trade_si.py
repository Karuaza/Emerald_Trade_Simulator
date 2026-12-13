#Emerald Trade Simulator: Proyecto Final de Programación de Computadores
#Autor: Salem Andrés Pedraza Betin

ARCHIVO_PARTIDA = "partida.txt"
TASA_CAMBIO = 2500  #2500 Pesos Colombianos equivalen a 1 esmeralda

#Matriz del catalogo
CATALOGO = [
    [1, "Espada de Diamante", "Arma de alto daño contra monstruos.", 14, 8],
    [2, "Pico de Hierro", "Permite minar diamante, oro y redstone.", 6, 3],
    [3, "Pico de Netherita", "El pico más rápido; no se quema en lava.", 30, 18],
    [4, "Manzana Dorada", "Otorga regeneración y absorción de daño.", 10, 5],
    [5, "Perla de Ender", "Teletransporta al lugar donde impacta.", 8, 4],
    [6, "Arco Encantado", "Ataques precisos a larga distancia.", 12, 7],
    [7, "Escudo de Roble", "Bloquea flechas y ataques frontales.", 5, 2],
    [8, "Poción de Curación", "Restaura corazones de vida al instante.", 7, 4],
    [9, "Libro de Reparación", "Repara equipo usando experiencia.", 24, 14],
    [10, "Tótem de Inmortalidad", "Evita la muerte una vez al sostenerlo.", 40, 25],
]


#Validación de las entradas

#Pide un número entero y se repite hasta que el usuario escriba un número válido
def leer_entero(mensaje):
    while True:
        entrada = input(mensaje)
        try:
            numero = int(entrada)
            return numero
        except ValueError:
            print("Error: por favor escribe solo números enteros.")


#Pide un número entero y se valida que esté entre un minimo y un máximo
def leer_opcion(mensaje, minimo, maximo):
    while True:
        numero = leer_entero(mensaje)
        if numero < minimo or numero > maximo:
            print("Error: debes elegir un número entre", minimo, "y", maximo)
        else:
            return numero


#Manejo de los archivos :)

#Lee el saldo y el inventario desde partida.txt.
##Devuelve el saldo de esmeraldas o -1 si el archivo todavía no existe.
def cargar_partida(inventario):
    esmeraldas = 0
    try:
        archivo = open(ARCHIVO_PARTIDA, "r", encoding="utf-8")
        for linea in archivo:
            linea = linea.strip()
            partes = linea.split("|")
            if partes[0] == "ESMERALDAS":
                esmeraldas = int(partes[1])
            elif partes[0] == "ITEM":
                id_item = int(partes[1])
                nombre_item = partes[2]
                cantidad_item = int(partes[3])
                inventario.append([id_item, nombre_item, cantidad_item])
        archivo.close()
        return esmeraldas
    except FileNotFoundError:
        return -1
    except ValueError:
        print("Aviso: el archivo estaba dañado. Se iniciará una partida nueva.")
        return -1


#Guarda las esmeraldas y cada fila del inventario en partida.txt
def guardar_partida(esmeraldas, inventario):
    archivo = open(ARCHIVO_PARTIDA, "w", encoding="utf-8")
    archivo.write("ESMERALDAS|" + str(esmeraldas) + "\n")
    for item in inventario:
        linea = "ITEM|" + str(item[0]) + "|" + item[1] + "|" + str(item[2]) + "\n"
        archivo.write(linea)
    archivo.close()


#Ahora el sistema del banco 

#Convierte dinero simulado de pesos colombianos a esmeraldas
def depositar_dinero(esmeraldas):
    print("\n--- BANCO DE ESMERALDAS ---")
    print("Tasa de conversión:", TASA_CAMBIO, "COP = 1 Esmeralda")
    print("Saldo actual:", esmeraldas, "Esmeraldas")

    monto = leer_entero("\nIngresa el monto en COP a depositar (0 para cancelar): $")
    while monto < 0:
        print("Error: el monto no puede ser negativo.")
        monto = leer_entero("Ingresa el monto en COP a depositar (0 para cancelar): $")

    if monto == 0:
        return esmeraldas

    nuevas = monto // TASA_CAMBIO
    sobrante = monto % TASA_CAMBIO

    if nuevas == 0:
        print("Necesitas al menos", TASA_CAMBIO, "COP para obtener 1 esmeralda.")
        return esmeraldas

    esmeraldas = esmeraldas + nuevas
    print("Conversión exitosa: recibiste", nuevas, "esmeralda(s).")
    if sobrante > 0:
        print("Vuelto no convertido (menor a 1 esmeralda): $", sobrante, "COP")
    return esmeraldas


#CATÁLOGO y búsqueda recursiva

#Muestra todos los objetos de la matriz del catálogo
def mostrar_catalogo(catalogo):
    print("\n--- CATÁLOGO DE LA TIENDA ---")
    for item in catalogo:
        print(
            "ID:", item[0], "|", item[1],
            "| Compra:", item[3], "E | Venta:", item[4], "E"
        )
        print("   Descripción:", item[2])
    print("----------------------------------------------------------")
    print("Tip: Si compras 3 o más unidades del mismo objeto tienes 10% de descuento.")


#Busca un objeto por su ID exacto y devuelve su fila o None si no existe
def buscar_por_id(catalogo, item_id):
    for item in catalogo:
        if item[0] == item_id:
            return item
    return None


#Aquí la función recursiva, que revisa el catálogo fila por fila buscando coincidencias en el nombre
def buscar_objeto_recursivo(catalogo, texto, indice, encontrados):
    #El caso base: ya que se revisaron todas las filas del catálogo
    if indice == len(catalogo):
        return encontrados

    #Revisa si el texto buscado está dentro del nombre del objeto actual
    nombre_actual = catalogo[indice][1].lower()
    if texto.lower() in nombre_actual:
        encontrados.append(catalogo[indice])

    #Paso recursivo: avanza a la siguiente fila (indice + 1)
    return buscar_objeto_recursivo(catalogo, texto, indice + 1, encontrados)


#Pide el nombre al usuario y llama a la búsqueda recursiva
def buscador_catalogo(catalogo):
    print("\n--- BUSCADOR DE OBJETOS ---")
    texto = input("Escribe el nombre del objeto a buscar (ej. Pico, Espada): ")
    texto = texto.strip()

    if texto == "":
        print("Debes escribir al menos una letra para buscar.")
        return

    resultados = buscar_objeto_recursivo(catalogo, texto, 0, [])

    if len(resultados) == 0:
        print("No se encontraron objetos con ese nombre.")
        return

    print("\nResultados encontrados:", len(resultados))
    for item in resultados:
        print("  [ID", item[0], "]", item[1])
        print("     Descripción:", item[2])
        print("     Compra:", item[3], "E | Venta:", item[4], "E")


#Inventario, compra y venta

#Muestra los objetos que tiene el usuario y calcula cuánto valdría vender todo
def mostrar_inventario(esmeraldas, inventario, catalogo):
    print("\n--- TU INVENTARIO ---")
    print("Saldo disponible:", esmeraldas, "Esmeraldas")

    if len(inventario) == 0:
        print("Tu inventario está vacío.")
        return

    valor_total = 0
    for registro in inventario:
        item = buscar_por_id(catalogo, registro[0])
        if item != None:
            precio_venta = item[4]
        else:
            precio_venta = 1

        subtotal = precio_venta * registro[2]
        valor_total = valor_total + subtotal
        print(
            "ID:", registro[0], "|", registro[1],
            "| Cantidad:", registro[2], "| Venta c/u:", precio_venta, "E"
        )

    print("----------------------------------------------------------")
    print("Valor total estimado si vendieras todo:", valor_total, "Esmeraldas")


# Permite comprar un objeto validando el saldo y aplicando descuento por volumen
def comprar_objeto(esmeraldas, inventario, catalogo):
    mostrar_catalogo(catalogo)
    item_id = leer_entero("\nID del objeto a comprar (0 para cancelar): ")
    if item_id == 0:
        return esmeraldas

    item = buscar_por_id(catalogo, item_id)
    if item == None:
        print("No existe un objeto con ese ID.")
        return esmeraldas

    cantidad = leer_entero("¿Cuántas unidades deseas comprar?: ")
    while cantidad <= 0:
        print("Error: la cantidad debe ser mayor a 0.")
        cantidad = leer_entero("¿Cuántas unidades deseas comprar?: ")

    costo_total = item[3] * cantidad

    # Aplica 10% de descuento si compra 3 o más unidades
    if cantidad >= 3:
        costo_total = int(costo_total * 0.9)
        if costo_total < 1:
            costo_total = 1
        print("¡Descuento por volumen (10%) aplicado! Total:", costo_total, "Esmeraldas")

    if esmeraldas < costo_total:
        print("Saldo insuficiente. Necesitas", costo_total, "E y tienes", esmeraldas, "E.")
        return esmeraldas

    esmeraldas = esmeraldas - costo_total

    #Si el objeto ya está en el inventario, solo se suma la cantidad
    for registro in inventario:
        if registro[0] == item[0]:
            registro[2] = registro[2] + cantidad
            print("Compraste", cantidad, "x", item[1], "por", costo_total, "Esmeraldas.")
            return esmeraldas

    #Si no estaba en el inventario se agrega una nueva fila
    inventario.append([item[0], item[1], cantidad])
    print("Compraste", cantidad, "x", item[1], "por", costo_total, "Esmeraldas.")
    return esmeraldas


#Permite vender objetos del inventario
def vender_objeto(esmeraldas, inventario, catalogo):
    mostrar_inventario(esmeraldas, inventario, catalogo)
    if len(inventario) == 0:
        return esmeraldas

    item_id = leer_entero("\nID del objeto a vender (0 para cancelar): ")
    if item_id == 0:
        return esmeraldas

    #Recorre el inventario por índice para poder eliminar la fila si llega a 0
    for i in range(len(inventario)):
        if inventario[i][0] == item_id:
            nombre = inventario[i][1]
            disponible = inventario[i][2]

            cantidad = leer_entero("¿Cuántas unidades vendes? (Tienes " + str(disponible) + "): ")
            while cantidad <= 0:
                print("Error: la cantidad debe ser mayor a 0.")
                cantidad = leer_entero("¿Cuántas unidades vendes?: ")

            if cantidad > disponible:
                print("No tienes suficientes unidades (solo posees", disponible, ").")
                return esmeraldas

            item = buscar_por_id(catalogo, item_id)
            if item != None:
                precio_venta = item[4]
            else:
                precio_venta = 1

            ganancia = precio_venta * cantidad
            esmeraldas = esmeraldas + ganancia
            inventario[i][2] = inventario[i][2] - cantidad

            if inventario[i][2] == 0:
                inventario.pop(i)

            print("Vendiste", cantidad, "x", nombre, "y recibiste", ganancia, "Esmeraldas.")
            return esmeraldas

    print("No tienes ese objeto en tu inventario.")
    return esmeraldas


#El menú principal

def main():
    inventario = []
    esmeraldas = cargar_partida(inventario)

    print("==========================================================")
    print("        EMERALD TRADE SIMULATOR - MINECRAFT SHOP")
    print("==========================================================")

    #Si cargar_partida devolvió -1 significa que no había archivo guardado
    if esmeraldas == -1:
        esmeraldas = 0
        print("¡Bienvenido! No se encontró una partida guardada.")
        esmeraldas = depositar_dinero(esmeraldas)
        guardar_partida(esmeraldas, inventario)
    else:
        print("Partida cargada correctamente. Saldo actual:", esmeraldas, "Esmeraldas.")

    while True:
        print("\n==========================================================")
        print("  MENÚ PRINCIPAL  |  Saldo:", esmeraldas, "Esmeraldas")
        print("==========================================================")
        print(" 1. Banco (Depositar dinero y convertir a esmeraldas)")
        print(" 2. Ver catálogo de la tienda")
        print(" 3. Buscar objeto por nombre (Búsqueda recursiva)")
        print(" 4. Comprar objeto")
        print(" 5. Vender objeto del inventario")
        print(" 6. Ver mi inventario")
        print(" 7. Guardar y salir")
        print("----------------------------------------------------------")

        opcion = leer_opcion("Elige una opción (1-7): ", 1, 7)

        if opcion == 1:
            esmeraldas = depositar_dinero(esmeraldas)
            guardar_partida(esmeraldas, inventario)
        elif opcion == 2:
            mostrar_catalogo(CATALOGO)
        elif opcion == 3:
            buscador_catalogo(CATALOGO)
        elif opcion == 4:
            esmeraldas = comprar_objeto(esmeraldas, inventario, CATALOGO)
            guardar_partida(esmeraldas, inventario)
        elif opcion == 5:
            esmeraldas = vender_objeto(esmeraldas, inventario, CATALOGO)
            guardar_partida(esmeraldas, inventario)
        elif opcion == 6:
            mostrar_inventario(esmeraldas, inventario, CATALOGO)
        elif opcion == 7:
            guardar_partida(esmeraldas, inventario)
            print("\nPartida guardada en partida.txt. ¡Hasta pronto!")
            break


main()