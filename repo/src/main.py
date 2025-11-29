# main.py

# Importa la clase Parking para gestionar el parqueadero
from parking import Parking

# Importa la clase Resort para gestionar habitaciones y servicios
from resort import Resort

# Importa funciones para exportar datos a archivos CSV
from storage import exportar_parqueadero, exportar_resort

# Importa datetime (aunque en este archivo no se usa directamente)
from datetime import datetime


# =========================
# CREDENCIALES DE ADMIN
# =========================
ADMIN_USER = 'admin'
ADMIN_PASS = 'resort123'


# ======================================================
# MENÚ DEL PARQUEADERO
# ======================================================
def menu_parqueadero(p):
    # Bucle infinito hasta que el usuario decida volver
    while True:
        print("\n--- Parqueadero ---")
        print("1) Registrar ingreso")
        print("2) Registrar salida")
        print("3) Ver disponibilidad")
        print("4) Volver")

        # Lee la opción del usuario
        op = input("Opción: ").strip()

        # -----------------------
        # Registrar ingreso
        # -----------------------
        if op == '1':
            # Solicita la placa del vehículo y la pasa a mayúsculas
            placa = input("Placa: ").strip().upper()

            # Solicita el tipo de vehículo
            tipo = input("Tipo (automovil/moto/camion): ").strip().lower()

            # Registra el ingreso en el parqueadero
            ok, msg = p.registrar_ingreso(placa, tipo)

            # Muestra el mensaje resultante
            print(msg)

        # -----------------------
        # Registrar salida
        # -----------------------
        elif op == '2':
            placa = input("Placa: ").strip().upper()
            try:
                # Registra la salida y calcula la tarifa
                tarifa = p.registrar_salida(placa)

                # Muestra el total a pagar
                print("Total a pagar:", tarifa['total'])
            except KeyError:
                # Si la placa no existe en el sistema
                print("Placa no registrada.")

        # -----------------------
        # Ver disponibilidad
        # -----------------------
        elif op == '3':
            # Recorre cada tipo de vehículo
            for t in ['automovil', 'moto', 'camion']:
                print(
                    f"{t}: libres {p.espacios_libres(t)} / "
                    f"ocupados {p.espacios_ocupados(t)}"
                )

        # -----------------------
        # Volver al menú principal
        # -----------------------
        elif op == '4':
            break

        # -----------------------
        # Opción inválida
        # -----------------------
        else:
            print("Opción no válida.")


# ======================================================
# MENÚ DEL RESORT (HABITACIONES Y SERVICIOS)
# ======================================================
def menu_resort(r):
    # Bucle infinito hasta que el usuario decida volver
    while True:
        print("\n--- Resort (Habitaciones y Servicios) ---")
        print("1) Registrar check-in")
        print("2) Registrar servicio a habitación")
        print("3) Registrar check-out")
        print("4) Ver habitaciones")
        print("5) Volver")

        # Lee la opción seleccionada
        op = input("Opción: ").strip()

        # -----------------------
        # Check-in de huésped
        # -----------------------
        if op == '1':
            num = input("Número de habitación: ").strip()
            nombre = input("Nombre huésped: ").strip()
            doc = input("Documento: ").strip()

            # Registra el ingreso del huésped
            ok, msg = r.checkin(num, nombre, doc)
            print(msg)

        # -----------------------
        # Registrar servicio
        # -----------------------
        elif op == '2':
            num = input("Número de habitación: ").strip()
            serv = input(
                "Servicio (SPA/BAR/COMIDA/PISCINA): "
            ).strip().upper()

            # Registra el servicio consumido
            ok, msg = r.registrar_servicio(num, serv)
            print(msg)

        # -----------------------
        # Check-out de huésped
        # -----------------------
        elif op == '3':
            num = input("Número de habitación: ").strip()
            try:
                # Finaliza la estadía y calcula el total
                reg = r.checkout(num)
                print(
                    "Checkout registrado. Total a pagar:",
                    reg['total']
                )
            except KeyError as e:
                # Error si la habitación no existe o no está ocupada
                print("Error:", str(e))

        # -----------------------
        # Ver estado de habitaciones
        # -----------------------
        elif op == '4':
            habs = r.listar_habitaciones()

            # Muestra la información de cada habitación
            for k, v in habs.items():
                print(
                    f"Habitación {k} - "
                    f"tipo: {v['tipo']} - "
                    f"ocupada: {v['ocupada']}"
                )

        # -----------------------
        # Volver al menú principal
        # -----------------------
        elif op == '5':
            break

        # -----------------------
        # Opción inválida
        # -----------------------
        else:
            print("Opción no válida.")


# ======================================================
# FUNCIÓN PRINCIPAL
# ======================================================
def main():
    # Crea el objeto del parqueadero
    p = Parking()

    # Crea el objeto del resort
    r = Resort()

    # Bucle principal del sistema
    while True:
        print("\n=== Vientos del Caribe — Sistema ===")
        print("1) Gestionar Parqueadero")
        print("2) Gestionar Resort")
        print("3) Exportar todos los registros a CSV")
        print("4) Salir")

        # Lee la opción principal
        opc = input("Seleccione opción: ").strip()

        # -----------------------
        # Menú parqueadero
        # -----------------------
        if opc == '1':
            menu_parqueadero(p)

        # -----------------------
        # Menú resort
        # -----------------------
        elif opc == '2':
            menu_resort(r)

        # -----------------------
        # Exportar datos a CSV
        # -----------------------
        elif opc == '3':
            exportar_parqueadero(p.historico)
            exportar_resort(r.historico)
            print("Registros exportados.")

        # -----------------------
        # Salir del sistema
        # -----------------------
        elif opc == '4':
            print("Saliendo...")
            break

        # -----------------------
        # Opción incorrecta
        # -----------------------
        else:
            print("Opción no válida.")


# ======================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ======================================================
if __name__ == '__main__':
    # Ejecuta el sistema solo si este archivo es el principal
    main()
