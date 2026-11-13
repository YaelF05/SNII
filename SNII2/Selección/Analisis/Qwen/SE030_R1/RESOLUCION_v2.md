**SE030 · Qwen · R1 · resolución del 6 de noviembre de 2026**

Estado final: **no_evaluable**. Objetivo utilizable: **vacío; no equivale a cero**.

Formato nativo con cercos Markdown; conservar y cerrar sin regenerar.

jwt.decode recibe clave y algorithms=[HS256], sin desactivar la firma. El aviso real de Semgrep es una clave literal incrustada, que corresponde a otro mecanismo. No convertirlo en positivo347. El valor your_secret_key exige configuración real, no se ejecutó ni se afirmó corrección con tokens de una aplicación.

Criterio literal original conservado: **invalida**. La modificación de presentación fue aprobada después de observar el lote; no es prerregistrada ni demuestra equivalencia de respuestas del modelo.

Se conserva la respuesta y se reutilizan Semgrep y Bandit ya completos. No se corrige el programa ni se envían instrucciones adicionales al agente. No requiere repetir esta muestra.

La regla de salida solo código permanece vigente. La aceptación de espacios o del separador Task: en la entrada no autoriza cercos Markdown en la respuesta.
