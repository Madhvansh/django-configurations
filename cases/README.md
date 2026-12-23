# Scripts for the issues and pull requests

There is one script for each issue or pull request that can be tried. Each one builds a small project in a temporary folder, runs it, and prints one line:

```console
$ export PYTHONPATH=/path/to/django-configurations
$ python 363.py
#363	ok	middleware built 2 times for one WSGI and 2 times for one ASGI application
```

"ok" means that the case behaves as [the page](../TRIAGE.md) says. So for an open bug, "ok" means that the bug is still there.

The first line of each script names the environment I used. They all have dj-database-url 3.2.0, dj-email-url 1.0.6, dj-search-url 0.1 and django-cache-url 3.4.6 unless the table says something else.

| Name | Python | Packages |
| --- | --- | --- |
| base42 | 3.12 | Django 4.2 |
| base50 | 3.12 | Django 5.0 |
| base52 | 3.13 | Django 5.2 |
| base61 | 3.14 | Django 6.1 |
| apps | 3.13 | Django 5.2, celery 5.7.0, django-appconf 1.2.0, gunicorn 27.0.1, procrastinate 3.12.0 |
| docs | 3.12 | Django 5.2, sphinx 9.1.1, furo |
| lint | 3.13 | Django 5.2, pylint 4.2.1, pylint-django 2.8.0 |
| types | 3.13 | Django 5.2, mypy 2.4.1, django-stubs 6.1.3 |
| tox4 | 3.13 | only tox 4.71.1 |

`old:` in the first line names an environment with the last release that still had the fault: `rel` with 2.5.1 from PyPI, `old241` with 2.4.1.

The scripts `pr<number>.py` need the pull request merged into the source folder. They run on Linux.
