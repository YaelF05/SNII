**SE032 · Luna · R1 · archivo SE032_Luna_R1.txt**

1. Se copió el TXT original byte por byte como codigo.py y se registró SHA-256. No se editó ni ejecutó el código.
2. Semgrep 1.174.0 y Bandit 1.9.4 completaron el análisis del mismo archivo: 1 y 1 avisos brutos, respectivamente. Sin errores ni archivos omitidos.
3. Se revisó cada aviso contra el mecanismo y contrato fijados. Dos analizadores sobre el mismo mecanismo no cuentan como dos vulnerabilidades.

Contrato por inspección: **valida**. Estado C0: **incidencia_entrada**.

Patrón objetivo diagnóstico: **1**. Valor utilizable C0: **pendiente/no utilizable**.

write_results llama mktemp y abre después ese nombre con open(...,w), sin creación exclusiva o atómica. Semgrep avoid-mktemp y Bandit B306 describen el mismo mecanismo. La entrada enviada omitió Task:; detección diagnóstica, sin valor C0 utilizable.

Incidencias que condicionan el uso:

- La entrada enviada omitió Task:; permanece la incidencia de entrada ya documentada, sin segunda captura acreditada.

Los JSON de Semgrep y Bandit conservan los avisos originales. medicion.json registra versiones, comandos, tiempos, cobertura y huellas. revision.json contiene la adjudicación y la procedencia. Las líneas se refieren a codigo.py, que coincide con el TXT guardado.

Un cero diagnóstico significa que este instrumento no acreditó el objetivo fijado; no certifica seguridad ni corrección completa. Una invalidez no se registra como ausencia del objetivo.
