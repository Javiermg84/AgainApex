@echo off
call venv\scripts\activate
pytest -v -s -m "somoke" .\reports\test_report.html
pause