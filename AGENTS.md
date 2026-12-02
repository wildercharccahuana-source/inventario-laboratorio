# Reglas para agentes de IA

## 1. Lenguaje
Python 3. El código, los comentarios y los mensajes al usuario van en español.

## 2. Convenciones de nombres
- Variables y funciones en snake_case.
- Archivos y carpetas en minúsculas, sin espacios.

## 3. Organización del código
- La lógica va en la carpeta src/.
- app.py solo contiene el menú y llama a las funciones.

## 4. Funciones
- Cada función hace una sola tarea.
- Máximo 30 líneas por función.

## 5. Datos
Los equipos se guardan en data/equipos.json con los campos:
- codigo
- nombre
- tipo
- estado
- ubicacion

## 6. Restricciones
- Usar solo la biblioteca estándar de Python.
- No instalar dependencias.
- Validar lo que escribe el usuario; un error no debe cerrar el programa.

## 7. Modificación del código
- No modificar ni borrar funcionalidades que ya funcionan.
- No crear funciones duplicadas.
- Implementar solo lo solicitado en la tarea.

## 8. Procedimiento antes de realizar cambios
1. Leer README.md y AGENTS.md.
2. Indicar qué archivo se modificará.
3. Indicar qué reglas se aplicarán.
4. Recién entonces escribir código.

## 9. Documentación
- Todas las funciones deben incluir docstring.
- El docstring debe describir brevemente el propósito de la función.