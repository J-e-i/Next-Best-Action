@echo off
echo Starting Next Best Action Backend...
echo Ensure you have installed requirements: pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --reload --port 8003 --host 127.0.0.1
