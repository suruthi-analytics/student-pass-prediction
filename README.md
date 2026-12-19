# Student Pass/Fail Predictor — Streamlit

## Run locally
1. Install Python 3.9 or newer.
2. Open a terminal in this folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `streamlit run app.py`

## Publish for free with Streamlit Community Cloud
1. Create a GitHub account and a new public repository.
2. Upload `app.py`, `student_pass_model.joblib`, and `requirements.txt`.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose the repository, branch, and `app.py`.
5. Select **Deploy**. Streamlit will build the app and provide a public URL.

## Important
The model uses a tiny illustrative dataset for learning. Its predictions are
not suitable for real academic decisions. For a real project, train and test
on a larger, representative dataset and report its actual evaluation metrics.
