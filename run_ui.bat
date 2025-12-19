@echo off
echo ========================================
echo  Clinical Workflow Automation Agent
echo  Launching Web UI...
echo ========================================
echo.
echo Installing Streamlit if needed...
pip install streamlit --quiet
echo.
echo Starting UI server...
echo The browser will open automatically.
echo Press Ctrl+C to stop the server.
echo.
python -m streamlit run app.py --server.port 8501
pause

