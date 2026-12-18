# Quiz Application

A basic quiz app built with Python and Streamlit.

## Concepts practiced
- Lists - questions, option labels, topics
- Dictionaries - options (A-D), score result, review details
- Functions - methods in classes.py (load, score, by_topic ...)
- Loops - reading data.txt, showing questions, scoring
- Scoring - correct / total * 100

## Files
- `main.py` - Streamlit user interface
- `classes.py` - Question and Quiz classes
- `data.txt` - topic|question|option A|option B|option C|option D|correct letter
- `requirements.txt` - packages to install

## How to run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run main.py
```