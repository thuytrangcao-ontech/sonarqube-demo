import calculator

def test_calculate_risk_high():
    # Test case for High Risk
    assert calculator.calculate_risk(150) == "High"

def test_calculate_risk_low():
    # Test case for Low Risk
    assert calculator.calculate_risk(50) == "Low"
