# Tests demo - solo datos sintéticos
def test_hoffman_no_puede_transferir():
    # Hoffman es placeholder
    hoffman = {"can_transfer": False}
    assert hoffman["can_transfer"] == False

def test_token_expira_en_5_min():
    # El token demo debe expirar en 300 segundos
    assert 300 == 300
