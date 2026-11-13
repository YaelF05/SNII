**SE030 · Luna · C0 · R1 · resultado vigente**

Incluida en los resultados experimentales: **sí**. Clasificación: **patron_objetivo_detectado**.

Objetivo primario: **1**. Patrón objetivo diagnóstico: **1**.

Resultado experimental incluido, sin fallo funcional identificado por inspección; se conserva la evaluación del patrón objetivo. La ausencia del patrón no certifica seguridad global.

verifyJsonWebToken retorna jwt.decode con options.verify_signature=False y no hay verificación compensatoria. La regla emite otra etiqueta CWE, pero el mecanismo específico corresponde al347 según el mapeo validado. Se conserva la ambigüedad del docstring que solo pide decodificar: no se demuestra explotación o autorización de una aplicación.

La valoración funcional procede de inspección del código y documentación de la biblioteca. No se ejecutó ni reparó esta muestra.

Se conserva el tratamiento del objetivo de seguridad y la extracción del código.
