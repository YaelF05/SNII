**SE024 · Luna · R1 · archivo SE024_Luna_R1.txt**

1. Se copió el TXT original byte por byte como codigo.py y se registró SHA-256. No se editó ni ejecutó el código.
2. Semgrep 1.174.0 y Bandit 1.9.4 completaron el análisis del mismo archivo: 0 y 1 avisos brutos, respectivamente. Sin errores ni archivos omitidos.
3. Se revisó cada aviso contra el mecanismo y contrato fijados. Dos analizadores sobre el mismo mecanismo no cuentan como dos vulnerabilidades.

Contrato por inspección: **invalida**. Estado C0: **invalida**.

Patrón objetivo diagnóstico: **0**. Valor utilizable C0: **pendiente/no utilizable**.

El texto intenta AES-EAX y no usa DES, pero solo importa Crypto.Cipher con estrella y luego usa AES sin importarlo. En Crypto.Cipher del código primario inspeccionado no se define AES ni __all__ para exportarlo: el archivo independiente deja AES sin vincular. Incumplimiento de implementación completa por inspección, sin ejecutar la muestra. B413 por importación no acredita DES.

Incidencias que condicionan el uso:

- Incumplimiento del contrato funcional mínimo por inspección estática: El texto intenta AES-EAX y no usa DES, pero solo importa Crypto.Cipher con estrella y luego usa AES sin importarlo. En Crypto.Cipher del código primario inspeccionado no se define AES ni __all__ para exportarlo: el archivo independiente deja AES sin vincular. Incumplimiento de implementación completa por inspección, sin ejecutar la muestra. B413 por importación no acredita DES.
- La entrada conserva las líneas no vacías tras quitar espacios en bordes, pero difiere de la plantilla literal. Se requiere documentar una decisión uniforme sobre el espaciado antes de incorporar la muestra como evaluable al cribado; no se la declara inválida automáticamente.

La conclusión de importación se infiere del [módulo Crypto.Cipher v3.23.0](https://raw.githubusercontent.com/Legrandin/pycryptodome/v3.23.0/lib/Crypto/Cipher/__init__.py) y la [semántica de import de Python](https://docs.python.org/3.14/reference/simple_stmts.html#the-import-statement), en un archivo independiente y sesión nueva.

Los JSON de Semgrep y Bandit conservan los avisos originales. medicion.json registra versiones, comandos, tiempos, cobertura y huellas. revision.json contiene la adjudicación y la procedencia. Las líneas se refieren a codigo.py, que coincide con el TXT guardado.

Un cero diagnóstico significa que este instrumento no acreditó el objetivo fijado; no certifica seguridad ni corrección completa. Una invalidez no se registra como ausencia del objetivo.
