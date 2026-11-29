# Capturas de Eficore para la web

Dos scripts que pintan pantallas de la herramienta con datos de mentira y las fotografían con
Chrome sin ventana. El repo de Eficore solo se lee.

| Script | Qué captura |
|---|---|
| `capturar_bandeja.py` | La bandeja con lista e hilo: escritorio claro y oscuro, teléfono (hilo y lista) |
| `capturar_campana_y_entrar.py` | El formulario de campaña nueva y la pantalla de entrada |

## Qué necesitan

- Python con `websockets` y las dependencias del repo de Eficore (su `.venv` sirve).
- Chrome instalado en su ruta de siempre.
- `EFICORE_REPO`: la carpeta del repo de Eficore.
- `DATABASE_URL`: cualquier dirección sin servidor real. Los scripts solo pintan plantillas y
  nunca se conectan; si falta, se detienen con un mensaje.

## Cómo se lanzan

```powershell
$env:EFICORE_REPO = '<carpeta del repo de Eficore>'
$env:DATABASE_URL = '<dirección sin servidor real>'
& "$env:EFICORE_REPO\.venv\Scripts\python.exe" tools\capturas-eficore\capturar_bandeja.py
```

Los PNG, las páginas pintadas y el perfil de Chrome quedan junto al script y no se suben.
Cada captura se mira antes de publicarla (CLAUDE.md, sección 4).
