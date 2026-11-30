"""Entry point for Streamlit Community Cloud: runs the web app from app.py.

The model training pipeline lives in train_model.py.
"""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).with_name("app.py")), run_name="__main__")
