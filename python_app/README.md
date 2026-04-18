# Python/Colab UI (Gradio)

## Run locally

```bash
cd python_app
py -m pip install -r requirements.txt
cd ..
py -m python_app.app
```

## Run in Google Colab

In a Colab cell:

```python
!pip install -r python_app/requirements.txt
!python -m python_app.app
```

If you can’t access the UI, set `GRADIO_SHARE=true` (default in this app).

## Plug in your model

Edit `python_app/model.py` and replace `SolarEstimationModel.predict()`.

## CLI

```bash
py -m python_app.cli --image path/to/roof.jpg
```

Notes (Windows):

- If `python` opens the Microsoft Store, use `py` (Python Launcher) as shown above.

Expected input:

- `roof_image`: a `PIL.Image.Image`

Expected output:

- `EstimationOutput` (or any dict/image you prefer) — update `python_app/app.py` accordingly.
