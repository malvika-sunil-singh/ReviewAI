from tools.calculator_tool import calculate
from core.monitoring import metrics
def test_calculator(): assert calculate(89,75,"subtract")==14
def test_empty(): assert metrics([])["quality"] is None
