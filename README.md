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
