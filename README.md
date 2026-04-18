This repo contains a Python/Colab UI (Gradio) plus a stub model you can replace.

## Python (Google Colab / local)

- Entry point: python_app/app.py
- Model stub: python_app/model.py

Run locally:

```bash
cd python_app
py -m pip install -r requirements.txt
cd ..
py -m python_app.app
```

Run in Google Colab:

```python
!pip install -r python_app/requirements.txt
!python -m python_app.app
```

Notes (Windows):

- If `python` says it will open the Microsoft Store, use `py` instead (Python Launcher).
- If you prefer `python` to work, disable the Windows “App execution aliases” for `python.exe`/`python3.exe` or add your Python install directory to PATH.

Replace the placeholder model in python_app/model.py with your own.
