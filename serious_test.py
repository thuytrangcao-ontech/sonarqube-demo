import calculator

def test_calculate_risk_high():
    # Test case for High Risk
    assert calculator.calculate_risk(150) == "High"

def test_calculate_risk_low():
    # Test case for Low Risk
    assert calculator.calculate_risk(50) == "Low"

def test_duplicate_logic():
    # Intentional Error: Duplication (Same as test_calculate_risk_high)
    # this block is identical to the first test
    assert calculator.calculate_risk(150) == "High"

def test_no_assertions():
    # Intentional Error: Test without assertions (SonarQube Rule: python:S1186)
    value = calculator.calculate_risk(100)
    print(f"Calculated value: {value}") # Intentional Error: Using print 
