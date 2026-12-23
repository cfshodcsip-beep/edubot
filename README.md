# EduBot – Your Learning Assistant

A beginner-friendly, rule-based educational chatbot built with Python and Streamlit.

## Files
- `app.py` – Streamlit chatbot application
- `requirements.txt` – Python package requirements

## Run locally
1. Open Anaconda Prompt.
2. Activate the environment you use with Spyder:
   ```bash
   conda activate base
   ```
3. Change directory to this project folder:
   ```bash
   cd path/to/EduBot_Project
   ```
4. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Run:
   ```bash
   python -m streamlit run app.py
   ```

## Deploy online
1. Upload `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Open https://share.streamlit.io/
3. Connect GitHub, select the repository and branch.
4. Set the main file path to `app.py` and deploy.

## Note
This starter version is rule-based. It responds to a set of predefined keywords and does not use a generative AI model or require an API key.
