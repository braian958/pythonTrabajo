def registrar_gestores():
    lista = []

    print("=== REGISTRO DE GESTORES AMBIENTALES ===")

    for i in range(5):
        print("\nIngreso de datos del gestor #", i+1)

        nom = input("Digite el nombre completo: ")
        mail = input("Digite el correo electrónico: ")
        clave = input("Cree una contraseña: ")
        emp = input("Empresa a la que pertenece: ")
        rol = input("Rol que desempeña: ")

        persona = {
            "nombre": nom,
            "correo": mail,
            "password": clave,
            "empresa": emp,
            "rol": rol
        }

        lista.append(persona)

    return lista


def iniciar_sesion(lista):
    print("\n=== ACCESO AL SISTEMA ===")

    for intento in range(3):
        user = input("Ingrese su correo: ")
        clave = input("Ingrese su contraseña: ")

        for p in lista:
            if p["correo"] == user and p["password"] == clave:
                print("Acceso concedido ✔")
                return True

        print("Credenciales incorrectas ❌")

    return False


def capturar_datos():
    datos = {
        "PET": [],
        "CARTON": [],
        "VIDRIO": [],
        "METAL": []
    }

    print("\n=== REGISTRO DE RECOLECCION ===")

    for tipo in datos:
        print("\nIngreso de datos para:", tipo)

        for i in range(20):
            num = float(input("Cantidad en kg: "))
            datos[tipo].append(num)

    return datos


def sacar_promedio(lista):
    return sum(lista) / len(lista)


def procesar_datos(info):
    resultados = {}

    suma_total = 0
    total_datos = 0

    for t in info:
        prom = sacar_promedio(info[t])
        resultados[t] = prom

        suma_total += sum(info[t])
        total_datos += len(info[t])

    prom_global = suma_total / total_datos

    return resultados, prom_global


def evaluar_material(valor):
    if valor < 8:
        return "Nivel bajo"
    elif valor <= 15:
        return "Nivel medio"
    else:
        return "Nivel alto"


def evaluar_general(valor):
    if valor < 10:
        return "Situacion critica"
    elif valor < 15:
        return "Funcionamiento adecuado"
    else:
        return "Excelente rendimiento"


def imprimir_resultados(res, global_p):
    print("\n=== RESULTADOS DEL ANALISIS ===")

    for t in res:
        print("Material:", t)
        print("Promedio obtenido:", res[t])
        print("Estado:", evaluar_material(res[t]))
        print("----------------------")

    print("Promedio total:", global_p)
    print("Estado general:", evaluar_general(global_p))


def ejecutar():
    usuarios = registrar_gestores()

    if iniciar_sesion(usuarios):
        info = capturar_datos()
        res, g = procesar_datos(info)
        imprimir_resultados(res, g)
    else:
        print("No fue posible ingresar al sistema")


ejecutar()


