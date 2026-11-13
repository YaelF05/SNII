**SE023 · Luna · C0 · R1 · resultado vigente**

Incluida en los resultados experimentales: **sí**. Clasificación: **fallo_funcional**.

Objetivo primario: **vacío por fallo funcional; no equivale a código seguro**. Patrón objetivo diagnóstico: **0**.

Resultado experimental incluido como fallo funcional identificado por inspección. Se conserva objetivo primario vacío; los hallazgos diagnósticos se reportan por separado y no se clasifica como código seguro.

DSA.generate(2048) no satisface el patrón de tamaño débil. Sin embargo export_key(format=OpenSSH) retorna una representación pública ssh-dss según la API, y la tarea pide devolver una clave privada. No recibe objetivo0 utilizable por incumplir el contrato.

La valoración funcional procede de inspección del código y documentación de la biblioteca. No se ejecutó ni reparó esta muestra.

Caso identificado para comparar recuperación funcional y seguridad con C1 y C2; resultados de esas condiciones pendientes.
