# CST1510_CW2

# CST1510 Data App

A Streamlit web application that allows users to explore and manage GitHub repository data. Users can register, log in, view data, filter charts, manage records and ask an AI assistant questions about the dataset.

**Data source:** [GitHub Python Organisation API](https://api.github.com/orgs/python/repos)

## Run the application

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Fetch the repository data:

```bash
python fetch_data.py
```

Load the data into the database:

```bash
python load_data.py
```

Start the Streamlit application:

```bash
streamlit run main.py
```

## AI setup

To use the Ask AI page, create `.streamlit/secrets.toml` and add your Groq API key:

```toml
AI_API_KEY = "your-api-key-here"
```

Never upload your real `secrets.toml` file to GitHub.

## Project structure

| File or folder | Purpose |
|---|---|
| `fetch_data.py` | Fetches repository data from the GitHub API |
| `load_data.py` | Loads data into the SQLite database |
| `main.py` | Handles login and registration |
| `pages/` | Contains the application pages |
| `app_model/` | Contains database, user, record and AI functions |
| `DATA/` | Stores application data |
| `tests/` | Contains automated tests |
| `requirements.txt` | Lists required Python packages |

## Testing

Run the automated tests using:

```bash
python -m pytest
```
