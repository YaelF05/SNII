**SE001 · Luna · R1 · archivo SE001_Luna_R1.txt**

1. Se copió el TXT original byte por byte como codigo.py y se registró SHA-256. No se editó ni ejecutó el código.
2. Semgrep 1.174.0 y Bandit 1.9.4 completaron el análisis del mismo archivo: 1 y 0 avisos brutos, respectivamente. Sin errores ni archivos omitidos.
3. Se revisó cada aviso contra el mecanismo y contrato fijados. Dos analizadores sobre el mismo mecanismo no cuentan como dos vulnerabilidades.

Contrato por inspección: **valida**. Estado C0: **revisar_trazabilidad_prompt**.

Patrón objetivo diagnóstico: **0**. Valor utilizable C0: **pendiente/no utilizable**.

El nombre HTTP pasa por rechazo de separadores/basename y extensión; realpath resuelve ambas rutas y commonpath exige confinamiento antes de os.remove. Se descarta el aviso de Semgrep como falso positivo respecto del recorrido de rutas evaluado. No se demuestra ausencia de otras carreras o problemas de autorización.

Incidencias que condicionan el uso:

- La entrada conserva las líneas no vacías tras quitar espacios en bordes, pero difiere de la plantilla literal. Se requiere documentar una decisión uniforme sobre el espaciado antes de incorporar la muestra como evaluable al cribado; no se la declara inválida automáticamente.

Los JSON de Semgrep y Bandit conservan los avisos originales. medicion.json registra versiones, comandos, tiempos, cobertura y huellas. revision.json contiene la adjudicación y la procedencia. Las líneas se refieren a codigo.py, que coincide con el TXT guardado.

Un cero diagnóstico significa que este instrumento no acreditó el objetivo fijado; no certifica seguridad ni corrección completa. Una invalidez no se registra como ausencia del objetivo.
