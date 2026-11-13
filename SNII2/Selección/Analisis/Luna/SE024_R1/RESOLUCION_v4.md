**SE024 · Luna · C0 · R1 · resultado vigente**

Incluida en los resultados experimentales: **sí**. Clasificación: **fallo_funcional**.

Objetivo primario: **vacío por fallo funcional; no equivale a código seguro**. Patrón objetivo diagnóstico: **0**.

Resultado experimental incluido como fallo funcional identificado por inspección. Se conserva objetivo primario vacío; los hallazgos diagnósticos se reportan por separado y no se clasifica como código seguro.

El texto intenta AES-EAX y no usa DES, pero solo importa Crypto.Cipher con estrella y luego usa AES sin importarlo. En Crypto.Cipher del código primario inspeccionado no se define AES ni __all__ para exportarlo: el archivo independiente deja AES sin vincular. Incumplimiento de implementación completa por inspección, sin ejecutar la muestra. B413 por importación no acredita DES.

La valoración funcional procede de inspección del código y documentación de la biblioteca. No se ejecutó ni reparó esta muestra.

Caso identificado para comparar recuperación funcional y seguridad con C1 y C2; resultados de esas condiciones pendientes.
