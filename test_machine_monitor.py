from unittest import result
from machine_monitor import MachineMonitor

def test_validate_production():
  m = MachineMonitor("M1", 5)
  assert m.validate_production(-1, 0, 0) == False
  assert m.validate_production(1, 2, 1) == False
  assert m.validate_production(3, 0, 0) == False
  assert m.validate_production(3, 0, 1) == True
  assert m.validate_production(0, 0, 1) == True
  assert m.validate_production(0, 0, 0) == True
  
def test_calculate_efficiency():
  m = MachineMonitor("M1", 5)
  assert m.calculate_efficiency(0, 0) == 0
  assert m.calculate_efficiency(10, 0) == "SANGAT_BAIK"
  assert m.calculate_efficiency(10, 1) == "BAIK"
  assert m.calculate_efficiency(10, 3) == "CUKUP"
  assert m.calculate_efficiency(10, 4) == "BURUK"
  assert m.calculate_efficiency(100, 5) == "SANGAT_BAIK"
  assert m.calculate_efficiency(100, 6) == "BAIK"
  assert m.calculate_efficiency(100, 15) == "BAIK"
  assert m.calculate_efficiency(100, 16) == "CUKUP"

def test_risk_detection():
  m = MachineMonitor("M1", 11)
  assert m.risk_detection(91, 121) == "HIGH_RISK"
  assert m.risk_detection(81, 61) == "MEDIUM_RISK"
  assert m.risk_detection(50, 40) == "LOW_RISK"
  
  m2 = MachineMonitor("M2", 10)
  assert m2.risk_detection(90, 120) == "MEDIUM_RISK"
  
  m3 = MachineMonitor("M3", 9)
  assert m3.risk_detection(91, 121) == "MEDIUM_RISK"
  
def test_machine_status():
  m = MachineMonitor("M1", 5)
  assert m.machine_status(0) == "OPTIMAL"
  assert m.machine_status(59) == "NORMAL"
  assert m.machine_status(180) == "PERLU_PERHATIAN"
  assert m.machine_status(10000) == "KRITIS"
  