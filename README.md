<div align="center">

# CST1510 Data App

**A Streamlit app that loads COVID-19 data into a database, lets logged-in users explore and edit it, and ask an AI assistant questionsa about it.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://shauntamalecst1510cw2.streamlit.app/)

[Github repo](https://github.com/kwizerra/CST1510_CW2)



<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This app is for data analysts who want to explore COVID-19 statistics by country and continent.
Data in the public API is hard to analyze and compare. This app solves that by fetching and cleaning the data into a tidy table ready for analysts to easily search, filter and chart it.
Data source : https://disease.sh/v3/covid-19/countries

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using Groq.
- **External data** – fetched and loaded automatically from disease.sh/v3/covid-19/countries API

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API ('openai' library)|
| Testing | pytest |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/kwizerra/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```
Without a key, every page except Ask AI still works.

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and sort the data.
3. Open **Dashboard** page to see charts and the death rate by continent.
4. Open **Manage** page to add, edit or delete records.
5. Open the **Ask AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Testing

```bash
python -m pytest
```

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / register)
├── pages/
│   ├── 1_Data.py        # Search, filter and view data
│   ├── 2_Dashboard.py   # Metrics, charts and death rate
│   ├── 3_Manage.py      # Add, edit and delete records
│   └── 4_Ask_AI.py      # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Users table definition
│   ├── users.py         # Registration, login, hashing
│   ├── models.py        # User class
│   ├── records.py       # CRUD functions for records
│   ├── session.py       # Login state and page protection
│   └── ai.py            # AI client and data summary
├── tests/
│   └── test_project.py  # pytest tests
├── DATA/                # raw.csv and the SQLite file
├── fetch_data.py        # Downloads data from the API
├── load_data.py         # Loads the CSV into SQLite
├── .streamlit/
│   ├── secrets.toml.example  # Template for the API key
│   └── secrets.toml          # Real key (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and directs logged-out users to the login page with a warning.

## Deployment (optional)

The app is deployed on **Streamlit Community Cloud**:https://shauntamalecst1510cw2.streamlit.app/

The API key is stored under the app's **Settings -> Secrets**.

## Author

**Shaun Michael Tamale** · M01135912 · [GitHub](https://github.com/kwizerra)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh COVID-19 API](https://disease.sh/)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Claude was used for explanation of code and debug help(setup errors, AI model name, empty database on streamlit deployment).