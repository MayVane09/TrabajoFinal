# Manual de Usuario — Sistema de Gestión

**Nombre del proyecto:** Vientos del Caribe — Gestión  
**Versión:** 1.0

## Tabla de contenido
1. Introducción
2. Objetivo
3. Beneficios
4. Requisitos
5. Instalación y ejecución
6. Opciones del sistema
   - Parqueadero
   - Resort (habitaciones y servicios)
7. Formatos de exportación
8. FAQs

## Introducción
Este sistema gestiona dos dominios centrales del resort: el parqueadero y la administración de habitaciones y servicios (spa, bar, restaurantes, piscinas).

## Instalación y ejecución
1. Tener Python 3.8+.
2. Clonar el repo.
3. Ejecutar `python main.py` desde la carpeta `src/`.

## Opciones del sistema

### Menú principal
Al ejecutar `main.py` se ofrece:
1) Módulo Parqueadero  
2) Módulo Resort (habitaciones y servicios)  
3) Exportar registros  
4) Salir

### Parqueadero
- Registrar ingreso: placa, tipo (automovil/moto/camion).
- Registrar salida: placa -> cálculo tarifa -> marcar finalizado.
- Ver disponibilidad por tipo.
- Exportar histórico a CSV (`registros_parqueadero.csv`).

### Resort (habitaciones y servicios)
- **Registrar check-in (habitación):**
  - Datos: número de habitación, nombre huésped, documento, fecha/hora check-in.
  - Marca la habitación como ocupada.
- **Registrar check-out (habitación):**
  - Indicar número de habitación -> calcular noches y total según tarifa por noche.
  - Añadir cargos por servicios (spa, comidas, minibar, bar).
  - Generar factura y marcar habitación libre; guardar en histórico `registros_resort.csv`.
- **Servicios:**
  - Registrar cargos por servicio a una habitación abierta.
  - Servicios soportados: SPA, BAR, COMIDA, PISCINA.
- **Reportes:**
  - Total recaudado por rango de fechas.
  - Listado de habitaciones ocupadas/libres.

## Formatos de exportación
**registros_parqueadero.csv**
```
placa,tipo,ingreso,salida,duracion_minutos,total,estado
```

**registros_resort.csv**
```
habitacion,huésped,documento,checkin,checkout,noches,subtotal,servicios,total,estado
```

## FAQs
- ¿Cómo cambiar tarifas? Editar las constantes en `src/parking.py` o `src/resort.py`.
- ¿Puedo modificar la capacidad? Sí, editar `CAPACIDAD` en `src/parking.py`.
