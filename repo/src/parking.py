# parking.py

# Importa la clase datetime para manejar fechas y horas
from datetime import datetime


# ======================================================
# TARIFAS POR MINUTO SEGÚN EL TIPO DE VEHÍCULO
# ======================================================
TARIFAS_POR_MINUTO = {
    'automovil': 100,   # Costo por minuto para automóviles
    'moto': 50,         # Costo por minuto para motos
    'camion': 150       # Costo por minuto para camiones
}


# ======================================================
# CAPACIDAD MÁXIMA DEL PARQUEADERO POR TIPO DE VEHÍCULO
# ======================================================
CAPACIDAD = {
    'automovil': 50,    # Máximo de 50 automóviles
    'moto': 30,         # Máximo de 30 motos
    'camion': 5         # Máximo de 5 camiones
}


# ======================================================
# CLASE PARKING
# Gestiona los ingresos, salidas y tarifas del parqueadero
# ======================================================
class Parking:

    # Constructor de la clase
    def __init__(self):
        # Diccionario que almacena los vehículos actualmente parqueados
        # La clave es la placa y el valor es la información del vehículo
        self.activos = {}

        # Lista que guarda el historial de vehículos que ya salieron
        self.historico = []


    # ==================================================
    # CUENTA CUÁNTOS ESPACIOS ESTÁN OCUPADOS POR TIPO
    # ==================================================
    def espacios_ocupados(self, tipo):
        # Cuenta los registros activos cuyo tipo coincide
        return sum(
            1 for r in self.activos.values()
            if r['tipo'] == tipo
        )


    # ==================================================
    # CALCULA CUÁNTOS ESPACIOS LIBRES QUEDAN DISPONIBLES
    # ==================================================
    def espacios_libres(self, tipo):
        # Obtiene la capacidad del tipo y resta los ocupados
        return CAPACIDAD.get(tipo, 0) - self.espacios_ocupados(tipo)


    # ==================================================
    # REGISTRA EL INGRESO DE UN VEHÍCULO
    # ==================================================
    def registrar_ingreso(self, placa, tipo, ingreso_dt=None):
        # Convierte el tipo a minúsculas para evitar errores
        tipo = tipo.lower()

        # Verifica que el tipo de vehículo sea válido
        if tipo not in CAPACIDAD:
            raise ValueError("Tipo no soportado.")

        # Verifica si hay espacios disponibles
        if self.espacios_libres(tipo) <= 0:
            return False, "Sin espacios disponibles."

        # Usa la fecha actual si no se recibe una personalizada
        ingreso_dt = ingreso_dt or datetime.now()

        # Guarda el vehículo como activo
        self.activos[placa] = {
            'placa': placa,
            'tipo': tipo,
            'ingreso': ingreso_dt
        }

        return True, "Ingreso registrado."


    # ==================================================
    # CALCULA LA TARIFA TOTAL PARA UNA PLACA
    # ==================================================
    def calcular_tarifa(self, placa, salida_dt=None):

        # Valida que la placa esté registrada como activa
        if placa not in self.activos:
            raise KeyError("Placa no activa.")

        # Usa la fecha actual si no se pasa una personalizada
        salida_dt = salida_dt or datetime.now()

        # Obtiene la información del vehículo
        reg = self.activos[placa]

        # Fecha y hora de ingreso
        ingreso = reg['ingreso']

        # Calcula la duración de la estadía
        dur = salida_dt - ingreso

        # Convierte la duración a minutos y cobra mínimo 1 minuto
        minutos = int(dur.total_seconds() // 60) + 1

        # Tarifa según el tipo de vehículo
        tarifa_min = TARIFAS_POR_MINUTO[reg['tipo']]

        # Cálculo del total a pagar
        total = minutos * tarifa_min

        # Retorna toda la información de la liquidación
        return {
            'placa': placa,
            'tipo': reg['tipo'],
            'ingreso': ingreso,
            'salida': salida_dt,
            'duracion_minutos': minutos,
            'total': total
        }


    # ==================================================
    # REGISTRA LA SALIDA DE UN VEHÍCULO
    # ==================================================
    def registrar_salida(self, placa, salida_dt=None):

        # Calcula la tarifa final
        tarifa = self.calcular_tarifa(placa, salida_dt)

        # Construye el registro para el historial
        registro = {
            'placa': tarifa['placa'],
            'tipo': tarifa['tipo'],
            'ingreso': tarifa['ingreso'].isoformat(),
            'salida': tarifa['salida'].isoformat(),
            'duracion_minutos': tarifa['duracion_minutos'],
            'total': tarifa['total'],
            'estado': 'FINALIZADO'
        }

        # Guarda el registro en el histórico
        self.historico.append(registro)

        # Elimina el vehículo de los activos
        del self.activos[placa]

        # Retorna el detalle de la tarifa
        return tarifa
