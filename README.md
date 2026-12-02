# Sistema de Inventario de Laboratorio

## 1. Descripción
Aplicación de consola para administrar los equipos tecnológicos de un laboratorio.

## 2. Objetivo
Permitir registrar, consultar y mantener actualizado el estado de los equipos.

## 3. Usuarios
Técnicos y encargados del laboratorio.

## 4. Funcionalidades
- Registrar equipo
- Listar equipos
- Buscar equipo
- Modificar estado
- Eliminar equipo
- Salir

## 5. Información de los equipos
Cada equipo contiene:
- codigo
- nombre
- tipo
- estado
- ubicacion

## 6. Funcionamiento de registrar_equipo()
- Pide los datos al usuario por consola con input().
- Valida que ningún campo quede vacío y que el codigo no se repita.
- Guarda el equipo en data/equipos.json.

## 7. Tecnologías
Lenguaje: Python 3
Almacenamiento: archivo JSON

## 8. Estructura del proyecto
inventario-laboratorio/
- README.md
- AGENTS.md
- app.py
- src/inventario.py
- src/mantenimiento.py
- data/equipos.json
- evidencias/validacion.md

## 9. Ejecución
python app.py