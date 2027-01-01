# import sys
# from importlib import import_module
# from pathlib import Path

# import pytest

# _SRC = Path(__file__).resolve().parents[3]
# if str(_SRC) not in sys.path:
#     sys.path.insert(0, str(_SRC))
# sev = import_module("ai_engineer_journey.day3.valid").sev

# def test_sev_val():
#     assert sev("High") =="High"
# def test_sev_err():
#     assert sev(ValueError)
#     with pytest.raises(ValueError):
#         sev("Unknown")  
