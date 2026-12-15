# Binary to Decimal Converter

A small Flask web app that converts binary numbers to decimal.

## Run locally

```bash
python3 -m venv flask-env
./flask-env/bin/python -m pip install flask
./flask-env/bin/python app.py
```

Then open http://localhost:5000 and enter a binary number (e.g. `1010` → `10`).

## Files

- `app.py` — Flask backend with validation (`^[01]+$`) and conversion
- `templates/index.html` — frontend form

## Live deployment

Also deployed to W3Schools Spaces at https://slopslopslopslop.w3spaces.com/
That space uses a Django blank template, so the live version there is a
self-contained HTML+JS converter in `templates/index.html` (no backend POST),
while this repo keeps the original Flask version.
