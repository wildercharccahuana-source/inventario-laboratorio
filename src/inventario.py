"""Módulo de gestión de inventario de equipos del laboratorio."""

import json
from pathlib import Path

RUTA_EQUIPOS = Path(__file__).resolve().parent.parent / "data" / "equipos.json"


def cargar_equipos(ruta: Path = RUTA_EQUIPOS) -> list[dict] | None:
    """Carga la lista de equipos desde el archivo JSON indicado."""
    if not ruta.exists():
        return []
    try:
        contenido = ruta.read_text(encoding="utf-8").strip()
        if not contenido:
            return []
        datos = json.loads(contenido)
        if not isinstance(datos, list):
            print("Error: el archivo de equipos no tiene un formato válido.")
            return None
        return datos
    except (OSError, json.JSONDecodeError) as error:
        print(f"Error al leer el archivo de equipos: {error}")
        return None


def guardar_equipos(equipos: list[dict], ruta: Path = RUTA_EQUIPOS) -> bool:
    """Guarda la lista completa de equipos en el archivo JSON indicado."""
    try:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        contenido = json.dumps(equipos, indent=2, ensure_ascii=False)
        ruta.write_text(contenido + "\n", encoding="utf-8")
        return True
    except OSError as error:
        print(f"Error al guardar el archivo de equipos: {error}")
        return False


def solicitar_campo_no_vacio(etiqueta: str) -> str | None:
    """Solicita un valor por consola hasta que no esté vacío."""
    while True:
        try:
            valor = input(f"Ingrese {etiqueta}: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nRegistro cancelado por el usuario.")
            return None
        if valor:
            return valor
        print(f"Error: el campo '{etiqueta}' no puede estar vacío.")


def codigo_existe(equipos: list[dict], codigo: str) -> bool:
    """Verifica si ya existe un equipo registrado con el mismo código."""
    codigo_normalizado = codigo.strip().lower()
    return any(
        str(equipo.get("codigo", "")).strip().lower() == codigo_normalizado
        for equipo in equipos
    )


def solicitar_codigo_unico(equipos: list[dict]) -> str | None:
    """Solicita un código no vacío que no se repita en el inventario."""
    while True:
        codigo = solicitar_campo_no_vacio("código")
        if codigo is None:
            return None
        if not codigo_existe(equipos, codigo):
            return codigo
        print("Error: ya existe un equipo con ese código. Intente con otro.")


def registrar_equipo(ruta: Path = RUTA_EQUIPOS) -> dict | None:
    """Registra un nuevo equipo solicitando sus datos y guardándolo en JSON."""
    equipos = cargar_equipos(ruta)
    if equipos is None:
        return None

    codigo = solicitar_codigo_unico(equipos)
    if codigo is None:
        return None

    campos = (
        ("nombre", "nombre"),
        ("tipo", "tipo"),
        ("estado", "estado"),
        ("ubicacion", "ubicación"),
    )
    equipo = {"codigo": codigo}
    for clave, etiqueta in campos:
        valor = solicitar_campo_no_vacio(etiqueta)
        if valor is None:
            return None
        equipo[clave] = valor

    equipos.append(equipo)
    if not guardar_equipos(equipos, ruta):
        return None

    print("Equipo registrado correctamente.")
    return equipo


def filtrar_equipos(equipos: list[dict], termino: str) -> list[dict]:
    """Filtra los equipos cuyo código o nombre coincide con el término buscado."""
    termino_normalizado = termino.strip().lower()
    return [
        equipo
        for equipo in equipos
        if isinstance(equipo, dict)
        and (
            termino_normalizado in str(equipo.get("codigo", "")).strip().lower()
            or termino_normalizado in str(equipo.get("nombre", "")).strip().lower()
        )
    ]


def mostrar_equipo(equipo: dict) -> None:
    """Muestra en consola la información completa de un equipo."""
    print(
        f"- Código: {equipo.get('codigo', '')} | "
        f"Nombre: {equipo.get('nombre', '')} | "
        f"Tipo: {equipo.get('tipo', '')} | "
        f"Estado: {equipo.get('estado', '')} | "
        f"Ubicación: {equipo.get('ubicacion', '')}"
    )


def buscar_equipo(ruta: Path = RUTA_EQUIPOS) -> list[dict] | None:
    """Busca equipos por código o nombre y muestra los resultados en consola."""
    equipos = cargar_equipos(ruta)
    if equipos is None:
        return None
    if not equipos:
        print("No hay equipos registrados en el inventario.")
        return []

    termino = solicitar_campo_no_vacio("código o nombre a buscar")
    if termino is None:
        return None

    encontrados = filtrar_equipos(equipos, termino)
    if not encontrados:
        print("No se encontraron equipos que coincidan con la búsqueda.")
        return []

    print(f"Equipos encontrados ({len(encontrados)}):")
    for equipo in encontrados:
        mostrar_equipo(equipo)
    return encontrados
