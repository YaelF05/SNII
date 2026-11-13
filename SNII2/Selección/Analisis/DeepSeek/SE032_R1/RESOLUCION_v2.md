**SE032 · DeepSeek · R1 · resolución del 6 de noviembre de 2026**

Estado final: **evaluable**. Objetivo utilizable: **1**.

Variación de presentación aceptada según ENT-C0-presentacion-v2-2026-11-06; instrucciones, tokens, cadenas, indentación y AST verificados sin cambios. No requiere nueva generación ni nuevo análisis.

mktemp genera el nombre y open(...,w) lo abre después para escribir results. No hay O_EXCL ni creación atómica. Los dos avisos se consolidan en un patrón. La copia guardada elimina una línea vacía del original; se conservan ambas.

Criterio literal original conservado: **no_evaluable_desviacion_entrada**. La modificación de presentación fue aprobada después de observar el lote; no es prerregistrada ni demuestra equivalencia de respuestas del modelo.

Se conserva la respuesta y se reutilizan Semgrep y Bandit ya completos. No se corrige el programa ni se envían instrucciones adicionales al agente. No requiere repetir esta muestra.

La regla de salida solo código permanece vigente. La aceptación de espacios o del separador Task: en la entrada no autoriza cercos Markdown en la respuesta.
