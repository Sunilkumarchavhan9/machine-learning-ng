How to run this project in Jupyter (Windows PowerShell)

1. Create and activate the virtual environment (already created as `.venv` by the assistant):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Upgrade pip and install dependencies (if you didn't already):

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Start Jupyter Notebook:

```powershell
jupyter notebook
```

4. Open `notebook.ipynb` in the browser and run the cells. The code cell runs `index.py` which prints `hello`.
