
import sys
import random

# =============================================================================
# FUNCIÓN 1: registrar_usuario
# Input  : correo (str), contraseña (str)
# Proceso: Ciclo while — máximo 5 usuarios, sin duplicados
# Output : diccionario usuarios actualizado
# =============================================================================
def registrar_usuario():
    """Registra hasta 5 usuarios del sistema en un diccionario."""
    usuarios = {}           # Diccionario clave=correo, valor=contraseña
    MAX_USUARIOS = 5

    print("\n" + "="*60)
    print("       REGISTRO DE USUARIOS DEL SISTEMA")
    print("="*60)
    print(f"Puede registrar hasta {MAX_USUARIOS} usuarios.\n")

    while len(usuarios) < MAX_USUARIOS:
        print(f"--- Usuario {len(usuarios) + 1} de {MAX_USUARIOS} ---")
        correo = input("  Ingrese correo     : ").strip().lower()

        # Verificar que el correo no exista previamente
        if correo in usuarios:
            print(f"  ⚠ El correo '{correo}' ya está registrado. Use otro.\n")
            continue

        contrasena = input("  Ingrese contraseña : ").strip()

        if not correo or not contrasena:
            print("  ⚠ El correo y la contraseña no pueden estar vacíos.\n")
            continue

        # Almacenar en el diccionario
        usuarios[correo] = contrasena
        print(f"  ✓ Usuario '{correo}' registrado exitosamente.\n")

        # Preguntar si desea registrar otro usuario
        if len(usuarios) < MAX_USUARIOS:
            otro = input("  ¿Desea registrar otro usuario? (s/n): ").strip().lower()
            if otro != "s":
                break

    print(f"\n✓ Registro finalizado. Total de usuarios registrados: {len(usuarios)}")
    return usuarios                          # Output: diccionario usuarios


# =============================================================================
# FUNCIÓN 2: login
# Input  : correo (str), contraseña (str), diccionario usuarios
# Proceso: Ciclo for — máximo 3 intentos de acceso
# Output : booleano (True=acceso concedido, False=acceso denegado)
# =============================================================================
def login(usuarios):
    """Valida credenciales con máximo 3 intentos. Retorna True/False."""
    MAX_INTENTOS = 3
    acceso_concedido = False                 # Output booleano inicial

    print("\n" + "="*60)
    print("            INICIO DE SESIÓN")
    print("="*60)

    for intento in range(1, MAX_INTENTOS + 1):
        intentos_restantes = MAX_INTENTOS - intento
        print(f"\nIntento {intento} de {MAX_INTENTOS}")

        correo    = input("  Correo     : ").strip().lower()
        contrasena = input("  Contraseña : ").strip()

        # Validar credenciales contra el diccionario usuarios
        if correo in usuarios and usuarios[correo] == contrasena:
            acceso_concedido = True
            print(f"\n  ✓ Acceso concedido. Bienvenido, {correo}.")
            break                            # Salir del ciclo for al tener éxito
        else:
            if intento < MAX_INTENTOS:
                # Mostrar intentos restantes
                print(f"  ✗ Credenciales incorrectas. Intentos restantes: {intentos_restantes}")
            else:
                # Tercer intento fallido → cuenta bloqueada
                print("\n  ✗ Cuenta bloqueada temporalmente.")
                print("    Comuníquese con el administrador del sistema.")
                sys.exit(0)                  # Finalizar el programa

    return acceso_concedido                  # Output: booleano


# =============================================================================
# FUNCIÓN 3: crear_usuarios_servicio
# Input  : ninguno
# Proceso: Crear lista con 10 diccionarios de usuarios del servicio
# Output : lista usuarios_servicio (10 dicts con consumoEnergetico de 30 días)
# =============================================================================
def crear_usuarios_servicio():
    """Crea y retorna la lista de 10 usuarios del servicio con sus datos."""

    # Datos base para generar los 10 usuarios
    nombres = [
        "Ana García",      "Carlos Lópeveez",   "María Torres",
        "Luis Ramírez",    "Sofía Martínez", "Jorge Herrera",
        "Valentina Díaz",  "Andrés Castro",  "Camila Rojas",
        "Felipe Vargas"
    ]
    documentos = [
        "1020304050", "1030405060", "1040506070", "1050607080",
        "1060708090", "1070809100", "1080910110", "1091011120",
        "1101112130", "1111213140"
    ]
    estratos = [1, 2, 3, 4, 5, 6, 1, 2, 3, 4]
    estados  = ["ACTIVO", "ACTIVO", "ACTIVO", "SUSPENDIDO", "ACTIVO",
                "ACTIVO", "SUSPENDIDO", "ACTIVO", "ACTIVO", "ACTIVO"]

    usuarios_servicio = []                   # Lista principal — Output

    for i in range(10):
        # consumoEnergetico: lista de 30 valores (kWh/día) según estrato
        estrato_actual = estratos[i]
        consumo_base   = estrato_actual * 4   # Mayor estrato → mayor consumo base
        consumo_diario = [
            round(random.uniform(consumo_base, consumo_base + 10), 2)
            for _ in range(30)
        ]

        usuario = {
            "id"               : i + 1,
            "nombre"           : nombres[i],
            "documento"        : documentos[i],
            "estrato"          : estrato_actual,
            "consumoEnergetico": consumo_diario,   # Lista de 30 valores numéricos
            "estado"           : estados[i]        # "ACTIVO" o "SUSPENDIDO"
        }
        usuarios_servicio.append(usuario)    # Método de lista: append

    return usuarios_servicio                 # Output: lista de 10 diccionarios


# =============================================================================
# FUNCIÓN 4: mostrar_menu
# Input  : (se llama solo si login == True)
# Proceso: Mostrar opciones y capturar elección del usuario
# Output : opción elegida (str)
# =============================================================================
def mostrar_menu():
    """Muestra el menú principal y retorna la opción elegida."""
    print("\n" + "="*60)
    print("              MENÚ PRINCIPAL")
    print("="*60)
    print("  1. Gestionar usuarios del servicio")
    print("  2. Salir del sistema")
    print("-"*60)
    opcion = input("  Seleccione una opción: ").strip()
    return opcion                            # Output: opción elegida


# =============================================================================
# FUNCIÓN 5: ordenar_usuarios_por_consumo
# Input  : lista usuarios_servicio (cuando opción == "1")
# Proceso: Calcular consumo total mensual → ordenar de menor a mayor con sorted
# Output : print de la lista ordenada por consumo energético
# =============================================================================
def ordenar_usuarios_por_consumo(usuarios_servicio):
    """Calcula consumo total de cada usuario y muestra la lista ordenada."""

    # Calcular consumo total mensual (suma de la lista consumoEnergetico)
    for usuario in usuarios_servicio:
        usuario["consumoTotal"] = round(sum(usuario["consumoEnergetico"]), 2)

    # Ordenar de menor a mayor usando sorted (función built-in)
    usuarios_ordenados = sorted(
        usuarios_servicio,
        key=lambda u: u["consumoTotal"]      # Clave de ordenamiento
    )

    # Output: print de la lista ordenada
    print("\n" + "="*60)
    print("   USUARIOS ORDENADOS POR CONSUMO ENERGÉTICO (Menor → Mayor)")
    print("="*60)
    print(f"{'#':<4} {'Nombre':<20} {'Estrato':<8} {'Estado':<12} {'Consumo Total (kWh)'}")
    print("-"*60)

    for pos, usuario in enumerate(usuarios_ordenados, start=1):
        estado_icono = "✓" if usuario["estado"] == "ACTIVO" else "✗"
        print(
            f"{pos:<4} "
            f"{usuario['nombre']:<20} "
            f"{usuario['estrato']:<8} "
            f"{estado_icono} {usuario['estado']:<10} "
            f"{usuario['consumoTotal']:>10.2f} kWh"
        )

    print("-"*60)
    consumos = [u["consumoTotal"] for u in usuarios_ordenados]
    print(f"  Consumo mínimo : {min(consumos):.2f} kWh  →  {usuarios_ordenados[0]['nombre']}")
    print(f"  Consumo máximo : {max(consumos):.2f} kWh  →  {usuarios_ordenados[-1]['nombre']}")
    print(f"  Promedio       : {sum(consumos)/len(consumos):.2f} kWh")
    print("="*60)


# =============================================================================
# FLUJO GENERAL DEL PROGRAMA
# =============================================================================
def main():
    print("\n" + "="*60)
    print("   SISTEMA DE GESTIÓN DE SERVICIOS PÚBLICOS")
    print("="*60)

    # PASO 1 — Registrar usuarios del sistema
    usuarios = registrar_usuario()

    # PASO 2 — Login con el diccionario de usuarios registrados
    acceso = login(usuarios)                 # Output booleano

    # PASO 3 — Si el acceso es correcto, crear lista de usuarios del servicio
    if acceso:
        usuarios_servicio = crear_usuarios_servicio()

        # PASO 4 — Menú con ciclo: ejecutar opciones hasta que el usuario salga
        while True:
            opcion = mostrar_menu()          # Output: opción elegida

            if opcion == "1":
                # Gestionar usuarios → ordenar y mostrar por consumo
                ordenar_usuarios_por_consumo(usuarios_servicio)

            elif opcion == "2":
                # Salir del sistema
                print("\n  ✓ Sesión cerrada. ¡Hasta pronto!\n")
                break

            else:
                print("  ⚠ Opción inválida. Ingrese 1 o 2.")
    else:
        print("\n  Acceso no concedido. El programa finaliza.")


# =============================================================================
# PUNTO DE ENTRADA
# =============================================================================
if __name__ == "__main__":
    main()