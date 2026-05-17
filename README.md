# Langchain Document Ingestion (DataIngestion)

This small project demonstrates loading a local text file into LangChain document objects using the `TextLoader` loader. It includes a resilient notebook that attempts to import `TextLoader` from both `langchain.document_loaders` and `langchain_community.document_loaders` to handle different LangChain versions.

Prerequisites
- Windows (PowerShell)
- Python 3.10+ installed, or use Conda
- (Optional) Conda/Miniconda if you prefer conda environments

Quick setup (using venv)

Open PowerShell in the project root (`C:\HD\AI_Projects\Langchain`) and run:

```powershell
# create venv (if you don't already have one)
python -m venv .\venv

# activate the venv
.\venv\Scripts\Activate.ps1

# Upgrade pip and install requirements
python -m pip install --upgrade pip
pip install -r .\requirements.txt
```

If you prefer conda, create an env like this:

```powershell
conda create -n langchain-env python=3.10 -y
conda activate langchain-env
pip install -r .\requirements.txt
```

Run the notebook
1. Launch VS Code (recommended) and open the project folder.
2. Open `Langchain/DataIngestion/dataingestion.ipynb` and run the code cells.

What the notebook does
- Tries to import `TextLoader` from `langchain.document_loaders` first.
- If that fails, falls back to `langchain_community.document_loaders`.
- Loads `footballwiki.txt` and prints a preview of the first document.

Troubleshooting
- ModuleNotFoundError: If you still get `ModuleNotFoundError` for `langchain.document_loaders`, ensure your virtual environment is activated and run:

```powershell
python -m pip install -U langchain langchain_community
```

- If you see version conflicts or missing dependencies, try upgrading pip and reinstalling requirements. Consider creating a fresh venv.

Notes
- This README assumes Windows PowerShell usage; adapt activation commands for other shells.
- The notebook contains a robust import strategy to work across LangChain versions. If you want to pin a specific behavior, pin `langchain` and `langchain_community` versions in `requirements.txt`.

If you'd like, I can update `requirements.txt` to pin `langchain_community` and `langchain` versions used here.

Show which Python your notebook kernel uses (run in a notebook cell):
import sys
print(sys.executable)

Register the venv as a Jupyter kernel (so VS Code can select it)
----------------------------------------------------------------
If VS Code doesn't show your venv as a kernel in the notebook, register the venv with ipykernel.

Run these PowerShell commands with the venv activated from the project root:

```powershell
# Activate the venv first
.\venv\Scripts\Activate.ps1

# Ensure ipykernel is installed
python -m pip install --upgrade pip
python -m pip install ipykernel

# Register the venv as a kernel (give it a friendly name)
python -m ipykernel install --user --name langchain-venv --display-name "Python (langchain-venv)"
```

Then in VS Code:
- Open the notebook (`Langchain/DataIngestion/dataingestion.ipynb`).
- Click the kernel picker (upper-right) and choose "Python (langchain-venv)".

Verify inside the notebook by running:

```python
import sys, certifi
print('sys.executable =', sys.executable)
print('certifi bundle =', certifi.where())
```

If the printed `sys.executable` points to `...\venv\Scripts\python.exe` and `bs4` / other packages import correctly, you're all set.

Notebook kernel troubleshooting (project-specific)
-----------------------------------------------

- **Problem:** Notebook shows a different Python (for example Anaconda) while the terminal uses the project's `.venv`. This can cause `ModuleNotFoundError` for packages installed in the venv (for example `langchain_community`).
- **Cause:** VS Code's Jupyter server or notebook kernel is running a different interpreter than your project venv.
- **Quick fix (run from project root with the venv activated):**

```powershell
# activate the project's venv
.\venv\Scripts\Activate.ps1

# install project requirements (ensure `langchain_community` is in the venv)
python -m pip install --upgrade pip
pip install -r .\requirements.txt

# ensure ipykernel is installed and register the venv as a kernel
python -m pip install --upgrade ipykernel
python -m ipykernel install --user --name langchain-venv --display-name "Langchain (.venv)"

# verify the package is available in the venv
python -m pip show langchain-community
```

- **VS Code steps:**
	- Restart VS Code to clear any cached Jupyter server state.
	- Command Palette → `Jupyter: Select Interpreter to start Jupyter server` → choose the `.venv` interpreter for this project.
	- Open the notebook, click the kernel picker (upper-right) → `Select Another Kernel` → choose `Langchain (.venv)` / `langchain-venv`.

- **Project note:** The `kernelspec` for `Langchain/VectorStore/chroma.ipynb` was updated to prefer the `langchain-venv` kernel; close and re-open that notebook after restarting VS Code.

- **If problems persist:** run the install commands again and check `python -m pip list` to confirm packages are installed into `C:\HD\AI_Projects\Langchain\.venv\Lib\site-packages`.