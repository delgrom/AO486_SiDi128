# AO486 Boot Prep — recuperación local

Origen: `ao486prep-gui.exe` de `AO486-bootprep-windows.zip`. El ejecutable
contiene un archivo PyInstaller con bytecode CPython 3.12.

- `source/` contiene la salida de Decompyle++ (fork 0xSHAK1B), con
  `__main__.py` reconstruido a partir del desensamblado.
- `alternate/` contiene una segunda reconstrucción automática de `core`,
  `cli` y `gui` con py312-decompiler.
- `bytecode/` contiene los seis objetos de código originales del programa,
  con cabeceras `.pyc` añadidas y organizados como paquete.
- `disassembly/` contiene la desensamblación de los seis objetos con
  `dis` de Python 3.12. Sirve de referencia al revisar la reconstrucción.

La reconstrucción es parcial. `core.py` y `cli.py` tienen errores de
sintaxis. La salida de `gui.py` compila pero le faltan partes. Usa el
bytecode y el desensamblado para contrastar la lógica antes de reutilizarla.
