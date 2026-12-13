# Sadowsky Bank Demo - app.py
# Demo original. NO ES UN BANCO REAL.
# No maneja dinero real, no maneja cuentas reales.
# Hoffman es PLACEHOLDER. No puede transferir.

from flask import Flask, jsonify, request
import time

app = Flask(__name__)

# Datos sintéticos en memoria. Se borran al reiniciar.
DEMO_ACCOUNTS = {
    "acc-001": {
        "name": "Alice Demo",
        "email": "alice@demo.sadowsky",
        "balance": 5200.50,
        "can_transfer": True
    },
    "acc-002": {
        "name": "Bob Demo",
        "email": "bob@demo.sadowsky",
        "balance": 12750.00,
        "can_transfer": True
    },
    "acc-003": {
        "name": "Hoffman Demo",
        "email": "hoffman@demo.sadowsky",
        "balance": 0.00,
        "can_transfer": False,
        "role": "placeholder",
        "note": "Solo puede ver la UI. No puede transferir, no puede decidir."
    }
}

# Token demo. Expira en 5 minutos. Es PLACEHOLDER, no es token real.
DEMO_TOKEN = "PLACEHOLDER_CAMBIAME_EN_LOCAL"
TOKEN_CREATED_AT = int(time.time())
TOKEN_TTL_SECONDS = 300  # 5 minutos

def is_token_valid(token):
    if token != DEMO_TOKEN:
        return False
    # Por defecto cerrado: si pasó el tiempo, se cierra solo
    if int(time.time()) - TOKEN_CREATED_AT > TOKEN_TTL_SECONDS:
        return False
    return True

@app.route("/")
def home():
    return jsonify({
        "app": "Sadowsky Bank Demo",
        "status": "DEMO ONLY - No es un banco real",
        "message": "Usa /accounts para ver cuentas demo",
        "timestamp_unix": int(time.time())
    })

@app.route("/accounts")
def list_accounts():
    # Solo muestra lista, sin datos sensibles
    result = []
    for acc_id, data in DEMO_ACCOUNTS.items():
        result.append({
            "id": acc_id,
            "name": data["name"],
            "email": data["email"],
            "balance": data["balance"],
            "can_transfer": data["can_transfer"]
        })
    return jsonify(result)

@app.route("/transfer", methods=["POST"])
def transfer():
    data = request.get_json() or {}
    from_id = data.get("from_id")
    to_id = data.get("to_id")
    amount = data.get("amount", 0)
    token = data.get("token", "")

    # 1. Por defecto cerrado: sin token válido, no pasa nada
    if not is_token_valid(token):
        return jsonify({"error": "Token inválido o expirado. Por defecto cerrado."}), 401

    # 2. Hoffman no puede transferir. Es el toque crítico.
    account = DEMO_ACCOUNTS.get(from_id)
    if not account:
        return jsonify({"error": "Cuenta no encontrada"}), 404

    if not account.get("can_transfer"):
        return jsonify({
            "error": "Cuenta PLACEHOLDER. No puede transferir.",
            "account": from_id,
            "timestamp_unix": int(time.time())
        }), 403

    # 3. Validación básica demo
    if to_id not in DEMO_ACCOUNTS:
        return jsonify({"error": "Cuenta destino no encontrada"}), 404

    if amount <= 0 or amount > account["balance"]:
        return jsonify({"error": "Monto inválido para demo"}), 400

    # Transferencia solo en memoria, demo
    DEMO_ACCOUNTS[from_id]["balance"] -= amount
    DEMO_ACCOUNTS[to_id]["balance"] += amount

    return jsonify({
        "ok": True,
        "from": from_id,
        "to": to_id,
        "amount": amount,
        "timestamp_unix": int(time.time()),
        "note": "Transferencia DEMO. No es dinero real."
    })

if __name__ == "__main__":
    # Solo local. No usar en prod.
    app.run(host="127.0.0.1", port=5000, debug=True)
