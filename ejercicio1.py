cantidadCotizaciones = 0
entradaValida = False

while not entradaValida:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones > 0:
            entradaValida = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

contadorVip = 0
contadorRegular = 0
montoTotalCotizado = 0

for numeroCotizacion in range(1, cantidadCotizaciones + 1):
    print(f"--- Cotización {numeroCotizacion} ---")
    codigoValido = False
    codigoSocio = ""
    while not codigoValido:
        codigoSocio = input("Ingrese código del socio: ")
        tieneEspacio = False
        tieneNumero = False
        for caracter in codigoSocio:
            if caracter == " ":
                tieneEspacio = True
            if caracter.isdigit():
                tieneNumero = True
        if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
    planValido = False
    planSocio = ""
    while not planValido:
        planIngresado = input("Ingrese plan (A, B o C): ")
        planMayuscula = planIngresado.upper()
        if planMayuscula == "A" or planMayuscula == "B" or planMayuscula == "C":
            planSocio = planMayuscula
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    mesesValidos = False
    mesesContratados = 0
    while not mesesValidos:
        try:
            mesesContratados = int(input("Ingrese meses a contratar (1 a 12): "))
            if 1 <= mesesContratados <= 12:
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
    valorMensual = 0
    if planSocio == "A":
        valorMensual = 40000
    elif planSocio == "B":
        valorMensual = 32000
    elif planSocio == "C":
        valorMensual = 25000
    subtotal = valorMensual * mesesContratados
    porcentajeDescuento = 0
    if mesesContratados >= 6:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 20
        elif planSocio == "C":
            porcentajeDescuento = 12
    elif mesesContratados >= 3:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 10
        elif planSocio == "C":
            porcentajeDescuento = 5
    descuento = (subtotal * porcentajeDescuento) // 100
    matricula = 0
    if planSocio == "B" or planSocio == "C":
        matricula = 10000
    totalPagar = subtotal - descuento + matricula
    montoTotalCotizado += totalPagar
    if totalPagar >= 150000:
        contadorVip += 1
        print(f"Total a pagar: ${totalPagar} - Socio VIP")
    else:
        contadorRegular += 1
        print(f"Total a pagar: ${totalPagar} - Socio Regular")
print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {contadorVip}")
print(f"Socios regulares: {contadorRegular}")
print(f"Monto total cotizado: ${montoTotalCotizado}")