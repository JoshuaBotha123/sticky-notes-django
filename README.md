# Sticky Notes Application (Django)

A simple Django app to create, view, edit and delete sticky notes.

## How to run

```bash
python -m venv venv
# Windows:  venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

## Structure

- `sticky_notes/` - project settings and main `urls.py`
- `notes/` - the app (model, form, views, urls, templates, static CSS)
- `diagrams/` - use case, sequence and class diagrams
- `research_answers.md` - Part 2 answers
