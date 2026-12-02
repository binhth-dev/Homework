from grade_tools import reports

assert reports([(120, 40)]) == ['64:PASS']
assert reports([(20, 70), (40, 50)]) == ['50:PASS', '46:FAIL']