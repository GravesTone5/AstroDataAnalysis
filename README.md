# AstroDataAnalysis

This repository contains Python scripts and Jupyter notebooks for interactive astronomy and astrophysics data analysis exercises.

## Structure

- **Base directory**: `.gitignore`, `README.md`, `requirements.txt`, and top-level Python scripts (e.g. `interactive_plot.py`, `hello_streamlit.py`, `schwarzschild_radius.py`).
- **`Exercises/`**: Jupyter notebooks, an `images/` folder for exercise assets, and a `.env` file for local environment variables (e.g. API keys). The `.env` file is gitignored.

## Getting started

1. **Create and activate a virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter**:
   ```bash
   jupyter notebook
   ```
   Then open any notebook in the `Exercises/` directory.

## GitHub repository

This project is intended to be hosted on GitHub as a repository named **AstroDataAnalysis**. After cloning or creating the repo on GitHub, you can push this local project there with:

```bash
git remote add origin https://github.com/<your-username>/AstroDataAnalysis.git
git branch -M main
git push -u origin main
```

