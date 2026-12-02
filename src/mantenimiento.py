"""Módulo de mantenimiento y actualización de estado de equipos."""

from pathlib import Path

from src.inventario import (
    RUTA_EQUIPOS,
    cargar_equipos,
    guardar_equipos,
    solicitar_campo_no_vacio,
)


def modificar_estado(ruta: Path = RUTA_EQUIPOS) -> dict | None:
    """Solicita el código de un equipo, muestra su estado actual y permite cambiarlo."""
    equipos = cargar_equipos(ruta)
    if not equipos:
        if equipos is not None:
            print("No hay equipos registrados en el inventario.")
        return None
    codigo = solicitar_campo_no_vacio("código del equipo")
    if codigo is None:
        return None
    codigo_normalizado = codigo.strip().lower()
    equipo = None
    for item in equipos:
        if isinstance(item, dict) and str(item.get("codigo", "")).strip().lower() == codigo_normalizado:
            equipo = item
            break
    if equipo is None:
        print("No se encontró un equipo con ese código.")
        return None
    print(f"Estado actual ({equipo.get('codigo', '')}): {equipo.get('estado', '')}")
    nuevo_estado = solicitar_campo_no_vacio("nuevo estado")
    if nuevo_estado is None:
        return None
    equipo["estado"] = nuevo_estado
    if not guardar_equipos(equipos, ruta):
        return None
    print("Estado del equipo actualizado correctamente.")
    return equipo
