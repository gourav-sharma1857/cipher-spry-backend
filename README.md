# Cipher Spry backend

A small Flask API that picks a five-letter word and scrambles it with one of 30 cipher rules.
The [game](https://github.com/gourav-sharma1857/Cipher-spry) runs these rules in the browser, so it doesn't need this API to work.

## Running locally

```
python -m venv venv
venv\Scripts\activate        # Mac or Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:10000/get_patterned_word:

```json
{"original_word": "APPLE", "pattern_applied": "first_last_swap", "transformed_word": "EPPLA"}
```

Set `FLASK_DEBUG=1` to turn on debug mode while developing. Never set it on a live server.

Run the tests with `python -m unittest`.
