# Validación del contexto

## Etapa 8 - Primera validación
Prompt usado:
```text
Analiza el proyecto actual.
Revisa README.md y AGENTS.md.
No generes código.
Indica:
1. Cuál es el objetivo del proyecto.
2. Cuáles son las funcionalidades principales.
3. Qué estructura debe respetarse.
4. Qué convenciones de programación debes utilizar.
5. Qué restricciones existen.
6. Qué acciones no debes realizar.
```
Resultado: En el primer intento la IA indicó que README.md y AGENTS.md solo tenían un título. Tras corregir el contexto, la IA identificó correctamente el objetivo, las funcionalidades, la estructura, las convenciones, las restricciones y lo que no debe hacer.

## Etapa 9 - Corrección
Problema encontrado: La IA leía otra copia de la carpeta del proyecto, con los archivos de contexto vacíos, y no pudo aplicar reglas.
Archivo modificado: README.md y AGENTS.md.
Cambio realizado: Se abrió la carpeta correcta con los archivos completos y guardados, y se repitió la validación.

## Etapa 10 - registrar_equipo()
Resultado y observaciones:
- Verificable en el repositorio (`src/inventario.py`, commit `2b1ad7a`): se implementó `registrar_equipo()` junto con `cargar_equipos()`, `guardar_equipos()`, `solicitar_campo_no_vacio()`, `codigo_existe()` y `solicitar_codigo_unico()`.
- Cumple con `README.md` y `AGENTS.md`: funciones de una sola tarea y máximo 30 líneas, nombres en `snake_case`, docstrings y mensajes en español, uso exclusivo de la biblioteca estándar (`json`, `pathlib`), validación de campos no vacíos y código único, manejo de errores (`OSError`, `json.JSONDecodeError`, `EOFError`, `KeyboardInterrupt`) y guardado en `data/equipos.json` con los campos `codigo`, `nombre`, `tipo`, `estado` y `ubicacion`.
- `app.py` permanece vacío y `data/equipos.json` contiene `[]`.
- Resultado reportado: Se implementó en `src/inventario.py` con funciones de apoyo, respetando `snake_case`, español, biblioteca estándar, máximo 30 líneas por función y almacenamiento en `data/equipos.json`.

## Etapa 11 - Regla de docstring
¿La IA la aplicó sola?: Sí. `buscar_equipo()` y las demás funciones nuevas incluyeron docstring sin mencionar la regla en el prompt.
- Observación verificable en los archivos: en `AGENTS.md` (cambios sin confirmar) se añadió la sección `## Documentación` exigiendo docstring en todas las funciones (quedando unida a la línea `4. Recién entonces escribir código.`), y todas las funciones en `src/inventario.py` (`filtrar_equipos`, `mostrar_equipo`, `buscar_equipo`) y `src/mantenimiento.py` (`modificar_estado`) incluyen docstring.

## Etapa 13 - Contradicciones
Qué detectó la IA y cómo se corrigió: Detectó la contradicción entre SQLite (AGENTS.md) y JSON (README.md), y un problema de formato en la sección Documentación de AGENTS.md. Se dejó JSON en ambos archivos y se corrigió el formato.
- Observación previa registrada en este archivo: cuando se introdujo una regla incompatible entre `README.md` (JSON) y `AGENTS.md` (SQLite), la IA detectó la inconsistencia antes de generar código erróneo. Actualmente tanto `README.md` como `AGENTS.md` coinciden en almacenamiento JSON (`data/equipos.json`).

## Observaciones

• Consistencia al programar: Al guardar las convenciones (snake_case, idioma español y uso exclusivo de la biblioteca estándar de Python) en AGENTS.md, el agente de IA respetó las reglas del proyecto sin necesidad de repetirlas en cada petición.
• Sincronización en equipo: Alojar README.md y AGENTS.md en GitHub permitió mantener una única fuente de verdad compartida, evitando código duplicado, estructuras distintas o conflictos entre integrantes.
• Impacto de las contradicciones: Cuando se introdujo una regla incompatible entre README.md (JSON) y AGENTS.md (SQLite), la IA detectó la inconsistencia antes de generar código erróneo, demostrando la importancia de mantener el contexto limpio y actualizado.

## Conclusiones

• El Context Engineering mejora la calidad del código: Definir archivos de contexto permanentes (README.md y AGENTS.md) es mucho más efectivo, rápido y escalable que depender de prompts largos y repetitivos en cada sesión.
• Control sobre el agente de IA: Establecer límites claros (qué archivos modificar y qué acciones evitar) previene cambios innecesarios en código funcional y asegura que la aplicación mantenga su arquitectura original.
• Trabajo colaborativo ordenado: Combinar control de versiones (Git/GitHub) con archivos de reglas estructurados estandariza el desarrollo asistido por IA en equipos de trabajo.

