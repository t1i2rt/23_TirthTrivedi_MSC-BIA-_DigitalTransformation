# Daymark To-Do

A Django to-do application for Question 4. It supports creating, editing,
deleting, and completing tasks; searching task titles and descriptions; and
paginating the task list five items per page. Bootstrap and a small custom
stylesheet provide a responsive interface.

## Run locally

From the `Q4` directory in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Tasks are stored in the local SQLite database.
The list search matches either the task title or description. The complete
button toggles a task between active and completed. Deleting a task requires
confirmation.

Run the test suite with:

```powershell
python manage.py test tasks
```

## Deploy on PythonAnywhere

1. Push or upload this `Q4` project folder to your PythonAnywhere account.
2. Create a PythonAnywhere web app using a Python version compatible with
   `Django==6.0.6`. Create a virtual environment using that same Python version.
3. In a PythonAnywhere Bash console, install dependencies and initialize the
   database:

   ```bash
   cd /home/<username>/Digital_Transformation/Q4
   source /home/<username>/.virtualenvs/daymark/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

4. In the web app configuration, set the source code and working directories to
   `/home/<username>/Digital_Transformation/Q4`, and set the virtualenv path to
   `/home/<username>/.virtualenvs/daymark`.
5. In the web app's WSGI configuration file, set production settings before
   loading the application. Replace the example account and secret with your
   own values:

   ```python
   import os
   import sys

   project_path = '/home/<username>/Digital_Transformation/Q4'
   if project_path not in sys.path:
       sys.path.insert(0, project_path)

   os.environ['DJANGO_SECRET_KEY'] = '<generate-a-unique-secret>'
   os.environ['DJANGO_DEBUG'] = 'False'
   os.environ['DJANGO_ALLOWED_HOSTS'] = '<username>.pythonanywhere.com'

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

6. Add a PythonAnywhere static-files mapping from URL `/static/` to
   `/home/<username>/Digital_Transformation/Q4/staticfiles/`.
7. Reload the web app from the PythonAnywhere Web tab and visit its
   `pythonanywhere.com` address.

Do not use the development server for production. Keep the production secret
private and set `DJANGO_DEBUG=False` and the correct allowed host before
reloading the deployed app.

## Git history

The Q4 solution is recorded in three commits: project scaffold, to-do features,
and deployment documentation.
