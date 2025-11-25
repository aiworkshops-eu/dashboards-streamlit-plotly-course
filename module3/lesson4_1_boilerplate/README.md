# Streamlit + Plotly App Boilerplate

A basic template for your Streamlit + Plotly App.

## Dependencies

I recommend to create a virtual environment with Python's `virtualenv` and then
install all dependencies with `pip`:

```bash
$ virtualenv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
```

## Run app

Run the app with `uv`:

```bash
$ uv run streamlit run app.py
```

## Docker

```bash
# Build image
$ docker build -t my-dashboard .

# Run container
$ docker run -p 8501:8501 my-dashboard
```
