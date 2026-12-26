# NEPSE Financial Forecasting with Kronos-Finance

This repository processes Nepal Stock Exchange (NEPSE) market data and runs financial forecasting using the `kronos-finance` package.

## Project Structure

```text
.
├── data/                    # Input NEPSE datasets
├── results/                 # Generated outputs and forecast datasets
├── nepse_predictor.ipynb    # Jupyter Notebook for data preprocessing & exploration
├── script.py                # Main execution script for predictions
└── README.md                # Project documentation
```

## Setup & Installation

**Important:** Always create and activate a Python virtual environment before installing packages, running notebooks, or executing scripts to avoid system environment conflicts.

### 1. Create and Activate a Virtual Environment

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (Command Prompt / PowerShell):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install Dependencies

With your virtual environment active, install `kronos-finance` (and `jupyter` or `ipykernel` if you are running the notebook locally).

```bash
# Base installation
pip install kronos-finance

# Or install with global data connectors
pip install "kronos-finance[global]"

# Optional: Install Jupyter support for running the notebook
pip install jupyter ipykernel
```

## Usage

### 1. Preprocess the Data (`nepse_predictor.ipynb`)
1. Place your raw NEPSE dataset files inside the `data/` directory.
2. Open `nepse_predictor.ipynb` in Jupyter Notebook, JupyterLab, or VS Code.
3. Select your `.venv` Python environment as the notebook kernel.
4. Run the cells to clean, format, and preprocess the dataset for Kronos-Finance.

### 2. Run Predictions (`script.py`)
1. Ensure your virtual environment is active (you should see `(.venv)` in your terminal prompt).
2. Execute the main script:

```bash
python script.py
```

3. Check the `results/` folder for the generated forecast outputs and datasets.

