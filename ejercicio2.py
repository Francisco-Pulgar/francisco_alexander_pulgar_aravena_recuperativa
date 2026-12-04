def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")

def leerOpcion():
    opcValida = False
    opcElegida = 0
    while not opcValida:
        try:
            opcElegida = int(input("Ingrese una opción: "))
            if 1 <= opcElegida <= 6:
                opcValida = True
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcElegida

def validarCodigo(codigo):
    if len(codigo) < 6:
        return False
    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            return False
        if caracter.isdigit():
            tieneNumero = True
    return tieneNumero

def validarNombre(nombre):
    return len(nombre.strip()) > 0

def validarPlan(plan):
    planNormalizado = plan.upper()
    match planNormalizado:
        case "A" | "B" | "C":
            return True
        case _:
            return False

def validarMeses(meses):
    return isinstance(meses, int) and not isinstance(meses, bool) and 1 <= meses <= 12

def calcularTotal(plan, meses):
    planNormalizado = plan.upper()
    valorMensual = 0
    match planNormalizado:
        case "A":
            valorMensual = 40000
        case "B":
            valorMensual = 32000
        case "C":
            valorMensual = 25000
    subtotal = valorMensual * meses
    porcentajeDescuento = 0
    if meses >= 6:
        match planNormalizado:
            case "A" | "B":
                porcentajeDescuento = 20
            case "C":
                porcentajeDescuento = 12
    elif meses >= 3:
        match planNormalizado:
            case "A" | "B":
                porcentajeDescuento = 10
            case "C":
                porcentajeDescuento = 5
    descuento = (subtotal * porcentajeDescuento) // 100
    matricula = 0
    match planNormalizado:
        case "B" | "C":
            matricula = 10000
    return subtotal - descuento + matricula

def buscarSocio(lista, codigo):
    codigoBuscado = codigo.lower()
    for indice in range(len(lista)):
        if lista[indice]["codigo"].lower() == codigoBuscado:
            return indice
    return -1

def registrarSocio(lista):
    codigoValido = False
    codigoIngresado = ""
    while not codigoValido:
        codigoIngresado = input("Ingrese código del socio: ")
        if validarCodigo(codigoIngresado):
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
    if buscarSocio(lista, codigoIngresado) != -1:
        print(f"El código '{codigoIngresado}' ya se encuentra registrado.")
        return
    nombreValido = False
    nombreIngresado = ""
    while not nombreValido:
        nombreIngresado = input("Ingrese nombre del socio: ")
        if validarNombre(nombreIngresado):
            nombreValido = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")
    planValido = False
    planIngresado = ""
    while not planValido:
        planIngresado = input("Ingrese plan (A, B o C): ")
        if validarPlan(planIngresado):
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    mesesValidos = False
    mesesIngresados = 0
    while not mesesValidos:
        try:
            mesesIngresados = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(mesesIngresados):
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
    planFinal = planIngresado.upper()
    totalCalculado = calcularTotal(planFinal, mesesIngresados)
    nuevoSocio = {
        "codigo": codigoIngresado,
        "nombre": nombreIngresado,
        "plan": planFinal,
        "meses": mesesIngresados,
        "total": totalCalculado,
        "vip": False
    }
    lista.append(nuevoSocio)
    print(f"Socio registrado con éxito. Total a pagar: ${totalCalculado}")

def actualizarVip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False
    print("Estado VIP actualizado.")

def mostrarSocios(lista):
    actualizarVip(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
        return
    print("=== LISTA DE SOCIOS ===")
    for indice in range(len(lista)):
        socio = lista[indice]
        estadoTexto = "VIP" if socio["vip"] else "REGULAR"
        print(f"Código: {socio['codigo']}")
        print(f"Nombre: {socio['nombre']}")
        print(f"Plan: {socio['plan']}")
        print(f"Meses: {socio['meses']}")
        print(f"Total pagado: ${socio['total']}")
        print(f"Estado: {estadoTexto}")
        if indice < len(lista) - 1:
            print("*" * 40)

listaSocios = []
print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

opcion = 0
while opcion != 6:
    mostrarMenu()
    opcion = leerOpcion()

    match opcion:
        case 1:
            registrarSocio(listaSocios)
        case 2:
            codigoBuscar = input("Ingrese código a buscar: ")
            posicion = buscarSocio(listaSocios, codigoBuscar)
            if posicion != -1:
                socioEncontrado = listaSocios[posicion]
                print(f"Socio encontrado en la posición {posicion}:")
                print(f"Código: {socioEncontrado['codigo']} | Nombre: {socioEncontrado['nombre']} | Plan: {socioEncontrado['plan']} | Meses: {socioEncontrado['meses']} | Total: ${socioEncontrado['total']}")
            else:
                print(f"El socio con código '{codigoBuscar}' no se encuentra registrado.")
        case 3:
            codigoEliminar = input("Ingrese código del socio a eliminar: ")
            posicionEliminar = buscarSocio(listaSocios, codigoEliminar)
            if posicionEliminar != -1:
                del listaSocios[posicionEliminar]
                print("Socio eliminado correctamente.")
            else:
                print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
        case 4:
            actualizarVip(listaSocios)
        case 5:
            mostrarSocios(listaSocios)
        case 6:
            print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
        case _:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")