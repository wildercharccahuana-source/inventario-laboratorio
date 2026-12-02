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
Observaciones

• Consistencia al programar: Al guardar las convenciones (snake_case, idioma español y uso exclusivo de la biblioteca estándar de Python) en AGENTS.md, el agente de IA respetó las reglas del proyecto sin necesidad de repetirlas en cada petición.
• Sincronización en equipo: Alojar README.md y AGENTS.md en GitHub permitió mantener una única fuente de verdad compartida, evitando código duplicado, estructuras distintas o conflictos entre integrantes.
• Impacto de las contradicciones: Cuando se introdujo una regla incompatible entre README.md (JSON) y AGENTS.md (SQLite), la IA detectó la inconsistencia antes de generar código erróneo, demostrando la importancia de mantener el contexto limpio y actualizado.

Conclusiones

• El Context Engineering mejora la calidad del código: Definir archivos de contexto permanentes (README.md y AGENTS.md) es mucho más efectivo, rápido y escalable que depender de prompts largos y repetitivos en cada sesión.
• Control sobre el agente de IA: Establecer límites claros (qué archivos modificar y qué acciones evitar) previene cambios innecesarios en código funcional y asegura que la aplicación mantenga su arquitectura original.
• Trabajo colaborativo ordenado: Combinar control de versiones (Git/GitHub) con archivos de reglas estructurados estandariza el desarrollo asistido por IA en equipos de trabajo.
