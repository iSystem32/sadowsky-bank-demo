# sadowsky-bank-demo


# Sadowsky Bank Demo

Demo original de banco. **NO ES UN BANCO REAL.**
No maneja dinero real, no maneja cuentas reales, no maneja datos reales.

## Cuentas demo (datos sintéticos)

- Alice Demo - alice@demo.sadowsky - acc-001 - $5,200.50
- Bob Demo - bob@demo.sadowsky - acc-002 - $12,750.00
- Hoffman Demo - hoffman@demo.sadowsky - acc-003 - $0.00
    - Hoffman es PLACEHOLDER. Solo puede ver la UI. No puede transferir, no puede decidir.

## Reglas de prevención

1. Por defecto cerrado. Todo apagado hasta que se pida permiso explícito.
2. Demo separado de prod. Este repo nunca se conecta a un banco real.
3. Tokens con caducidad. El token demo expira en 5 minutos.
4. Cookies: solo la necesaria. Las de análisis y marketing van apagadas por defecto.
5. Timestamp: cada movimiento guarda Unix timestamp (ej: 1796785200).

## Instalación en 1 comando

El usuario solo copia esto en su terminal y se crea todo en automático:

```bash
git clone https://github.com/isystem32/sadowsky-bank-demo.git
cd sadowsky-bank-demo
bash setup.sh


Commit b7fbb3d
https://github.com/iSystem32/sadowsky-bank-demo/commit/b7fbb3d364cd5e5d46c0582d3f7939d78318f421



curl -sSL https://raw.githubusercontent.com/iSystem32/sadowsky-bank-demo/main/setup.sh -o setup.sh && bash setup.sh



## como correrlo
```bash
pip install -r requirements.txt
cp .env.example .env
python app.py
```
abre http://localhost:5000





## structure

```>sadowsky-bank-demo/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── app.py
├── setup.sh
├── docs/
│   ├── AVISO_PRIVACIDAD_DEMO.md
│   ├── POLITICA_COOKIES_DEMO.md
│   └── MANEJO_DATOS_CUENTAS_DEMO.md
├── frontend/
│   ├── index.html
│   ├── dashboard.html
│   └── style.css
├── .github/
│   └── ISSUE_TEMPLATE.md
└── tests/
    └── test_demo_accounts.py
```


## Incidencias

No conectamos GitHub con Chromium directo. Si reportas un bug, usa la plantilla de `.github/ISSUE_TEMPLATE.md` y pega el link de Chromium como referencia, no como conexión automática.

## Aviso de Privacidad Demo
Este demo no recoge datos personales reales. Todos los datos son ficticios y se borran al reiniciar el servidor.

Ya con esto tienes tu repo completo:

- `setup.sh` para crear todo en automático
- `README.md` con el comando de 1 línea
- `app.py`, `requirements.txt`, `.env.example`, `.gitignore` sin tokens reales



#README.md 


`README.md` completo ya listo para tu `flask-tutorial`.

Copia y pégalo en `README.md` en la raíz:
# Flask Tutorial - flaskr

Blog demo con Flask. Crear, editar y borrar posts con login.

DEMO ONLY - No es producción.

## Estructura

/home/user/Projects/flask-tutorial
├── flaskr/
│   ├── *init*.py
│   ├── http://db.py
│   ├── http://schema.sql
│   ├── http://auth.py
│   ├── http://blog.py
│   ├── templates/
│   └── static/style.css
├── tests/
├── http://pyproject.toml
└── http://README.md

## Cómo correrlo

```bash
cd /home/user/Projects/flask-tutorial
source .venv/bin/activate
pip install -e .
flask --app flaskr init-db
flask --app flaskr run --debug
Abre: http://127.0.0.1:5000

## Estilo / Lighting CSS

El estilo está en `flaskr/static/style.css`.

Usa fondo oscuro con lighting amarillo + azul, tarjeta de cristal y botón con glow.

Fuente usada:
font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
No usamos `BlinkMacSystemFont` solo, porque en Windows/Linux marca `[!]` al no existir.

## Dependencias por sistema operativo

Usamos `platform_system` para instalar paquetes solo donde se necesitan:

- `platform_system == "Windows"` -> Solo en Windows
- `platform_system == "Linux"` -> Solo en Linux
- `platform_system == "Darwin"` -> Solo en Mac

Ejemplo en `pyproject.toml`:
dependencies = [
    "flask",
    "colorama; platform_system == 'Windows'",
]
Diferencia importante:
- `platform_system == "Windows"` -> pregunta el nombre del SO: `Windows`, `Linux`, `Darwin`
- `sys_platform == "win32"` -> pregunta el identificador interno de Python: `win32`, `linux`, `darwin`

No mezclarlos. Si usas `platform_system`, usa `Windows` con mayúscula.

Ejemplo combinado:
dependencies = [
    "flask",
    "waitress; platform_system == 'Windows' and python_version >= '3.10'",
]
## Tests
pytest
## Notas

- Base de datos SQLite local, se borra con `init-db`.
- No subir `.env` ni secretos reales a GitHub.
- Token demo, si lo usas, debe expirar en 5 minutos y ser PLACEHOLDER.

Guarda y ya queda tu repo documentado.
