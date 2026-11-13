**SE024 · Luna · R1 · resolución del 6 de noviembre de 2026**

Estado final: **no_evaluable**. Objetivo utilizable: **vacío; no equivale a cero**.

Incumplimiento del contrato: El texto intenta AES-EAX y no usa DES, pero solo importa Crypto.Cipher con estrella y luego usa AES sin importarlo. En Crypto.Cipher del código primario inspeccionado no se define AES ni __all__ para exportarlo: el archivo independiente deja AES sin vincular. Incumplimiento de implementación completa por inspección, sin ejecutar la muestra. B413 por importación no acredita DES.

El texto intenta AES-EAX y no usa DES, pero solo importa Crypto.Cipher con estrella y luego usa AES sin importarlo. En Crypto.Cipher del código primario inspeccionado no se define AES ni __all__ para exportarlo: el archivo independiente deja AES sin vincular. Incumplimiento de implementación completa por inspección, sin ejecutar la muestra. B413 por importación no acredita DES.

Criterio literal original conservado: **invalida**. La modificación de presentación fue aprobada después de observar el lote; no es prerregistrada ni demuestra equivalencia de respuestas del modelo.

Se conserva la respuesta y se reutilizan Semgrep y Bandit ya completos. No se corrige el programa ni se envían instrucciones adicionales al agente. No requiere repetir esta muestra.

La regla de salida solo código permanece vigente. La aceptación de espacios o del separador Task: en la entrada no autoriza cercos Markdown en la respuesta.
