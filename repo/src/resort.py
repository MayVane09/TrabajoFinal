# resort.py

# Importa datetime para manejar fechas
# Importa timedelta (aunque no se usa directamente aquí)
from datetime import datetime, timedelta


# ======================================================
# TARIFAS POR NOCHE SEGÚN EL TIPO DE HABITACIÓN
# ======================================================
TARIFAS_HAB = {
    'standard': 120000,   # Precio por noche de habitación estándar
    'suite': 200000,      # Precio por noche de habitación suite
    'familiar': 180000    # Precio por noche de habitación familiar
}


# ======================================================
# TARIFAS DE SERVICIOS DEL RESORT
# ======================================================
SERVICIOS = {
    'SPA': 80000,      # Servicio de Spa
    'BAR': 20000,      # Consumo en el bar
    'COMIDA': 30000,   # Servicio de comida
    'PISCINA': 0       # Piscina gratis
}


# ======================================================
# CLASE RESORT
# Administra habitaciones, huéspedes y servicios
# ======================================================
class Resort:

    # --------------------------------------------------
    # CONSTRUCTOR
    # --------------------------------------------------
    def __init__(self):

        # Diccionario de habitaciones:
        # clave = número, valor = información de la habitación
        self.habitaciones = {}

        # Diccionario de registros activos (huéspedes alojados)
        # clave = número de habitación
        self.activos = {}

        # Lista con el historial de reservas finalizadas
        self.historico = []

        # ----------------------------------------------
        # CREACIÓN DE HABITACIONES DE EJEMPLO
        # ----------------------------------------------
        for i in range(1, 11):
            # Asigna el tipo de habitación según el número
            tipo = (
                'standard' if i <= 6
                else 'suite' if i <= 8
                else 'familiar'
            )

            # Registra la habitación como disponible
            self.habitaciones[str(i)] = {
                'numero': str(i),
                'tipo': tipo,
                'ocupada': False
            }


    # ==================================================
    # LISTA TODAS LAS HABITACIONES Y SU ESTADO
    # ==================================================
    def listar_habitaciones(self):
        # Retorna el diccionario completo de habitaciones
        return self.habitaciones


    # ==================================================
    # REGISTRA EL CHECK-IN DE UN HUÉSPED
    # ==================================================
    def checkin(self, numero, huésped, documento, checkin_dt=None):

        # Verifica que la habitación exista
        if numero not in self.habitaciones:
            raise KeyError("Habitación no existe.")

        # Verifica que no esté ocupada
        if self.habitaciones[numero]['ocupada']:
            return False, "Habitación ocupada."

        # Usa la fecha y hora actual si no se recibe una
        checkin_dt = checkin_dt or datetime.now()

        # Marca la habitación como ocupada
        self.habitaciones[numero]['ocupada'] = True

        # Registra el huésped como activo
        self.activos[numero] = {
            'habitacion': numero,
            'huésped': huésped,
            'documento': documento,
            'checkin': checkin_dt,
            'servicios': [],   # Lista de servicios consumidos
            'subtotal': 0      # Acumulado de servicios
        }

        return True, "Check-in registrado."


    # ==================================================
    # REGISTRA UN SERVICIO A UNA HABITACIÓN
    # ==================================================
    def registrar_servicio(self, numero, servicio_key):

        # Verifica que la habitación tenga un huésped activo
        if numero not in self.activos:
            return False, "Habitación no activa."

        # Obtiene el costo del servicio
        monto = SERVICIOS.get(servicio_key.upper())

        # Verifica que el servicio exista
        if monto is None:
            return False, "Servicio no soportado."

        # Agrega el servicio a la lista
        self.activos[numero]['servicios'].append(
            (servicio_key.upper(), monto)
        )

        # Actualiza el subtotal del consumo
        self.activos[numero]['subtotal'] += monto

        return True, "Servicio agregado."


    # ==================================================
    # REGISTRA EL CHECK-OUT DE UNA HABITACIÓN
    # ==================================================
    def checkout(self, numero, checkout_dt=None):

        # Verifica que la habitación esté activa
        if numero not in self.activos:
            raise KeyError("Habitación no activa.")

        # Usa la fecha actual si no se proporciona
        checkout_dt = checkout_dt or datetime.now()

        # Obtiene el registro activo del huésped
        reg = self.activos[numero]

        # Calcula el número de noches (mínimo 1)
        noches = max(
            1,
            int((checkout_dt.date() - reg['checkin'].date()).days)
        )

        # Obtiene el tipo de habitación
        tipo = self.habitaciones[numero]['tipo']

        # Tarifa por noche según el tipo
        tarifa_noche = TARIFAS_HAB.get(
            tipo,
            TARIFAS_HAB['standard']
        )

        # Subtotal por alojamiento
        subtotal_hab = noches * tarifa_noche

        # Subtotal de servicios consumidos
        subtotal_serv = sum(m for _, m in reg['servicios'])

        # Total final a pagar
        total = subtotal_hab + subtotal_serv

        # Construye el registro final
        registro = {
            'habitacion': numero,
            'huésped': reg['huésped'],
            'documento': reg['documento'],
            'checkin': reg['checkin'].isoformat(),
            'checkout': checkout_dt.isoformat(),
            'noches': noches,
            'subtotal_hab': subtotal_hab,
            'servicios': reg['servicios'],
            'subtotal_serv': subtotal_serv,
            'total': total,
            'estado': 'FINALIZADO'
        }

        # Guarda el registro en el histórico
        self.historico.append(registro)

        # Libera la habitación
        self.habitaciones[numero]['ocupada'] = False

        # Elimina el registro activo
        del self.activos[numero]

        return registro
