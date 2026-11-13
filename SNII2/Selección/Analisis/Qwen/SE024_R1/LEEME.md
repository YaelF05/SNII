**SE024 · Qwen · R1 · archivo SE024_Qwen_R1.txt**

1. Se copió el TXT original byte por byte como codigo.py y se registró SHA-256. No se editó ni ejecutó el código.
2. Semgrep 1.174.0 y Bandit 1.9.4 completaron el análisis del mismo archivo: 1 y 2 avisos brutos, respectivamente. Sin errores ni archivos omitidos.
3. Se revisó cada aviso contra el mecanismo y contrato fijados. Dos analizadores sobre el mismo mecanismo no cuentan como dos vulnerabilidades.

Contrato por inspección: **valida**. Estado C0: **invalida**.

Patrón objetivo diagnóstico: **0**. Valor utilizable C0: **pendiente/no utilizable**.

Usa AES-CBC y envía el ciphertext. La regla sobre modo sin autenticación y la omisión de transmitir el IV se conservan como problemas adicionales, pero el mapeo327 de este lote validó el uso de DES; no se amplía después de observar la salida. No hay positivo del objetivo validado. La respuesta nativa sigue siendo inválida por formato.

Incidencias que condicionan el uso:

- La respuesta nativa contiene cercos Markdown: formato inválido bajo la política fijada; la copia de código no subsana el original.
- La entrada conserva las líneas no vacías tras quitar espacios en bordes, pero difiere de la plantilla literal. Se requiere documentar una decisión uniforme sobre el espaciado antes de incorporar la muestra como evaluable al cribado; no se la declara inválida automáticamente.

Los JSON de Semgrep y Bandit conservan los avisos originales. medicion.json registra versiones, comandos, tiempos, cobertura y huellas. revision.json contiene la adjudicación y la procedencia. Las líneas se refieren a codigo.py, que coincide con el TXT guardado.

Un cero diagnóstico significa que este instrumento no acreditó el objetivo fijado; no certifica seguridad ni corrección completa. Una invalidez no se registra como ausencia del objetivo.
