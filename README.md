# Fuels and Gas - Local app

This project serves a simple form that loads option lists from the backend and saves entries to a local SQLite database.

Run locally (from `fuels and gas` folder):

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/ in your browser. The form will fetch select options from `/options`. Use the "View Saved Entries" button to fetch rows from `/list` (saved in `fuels.db`).
