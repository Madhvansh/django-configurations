# answered | env: apps
# Celery reads uppercase settings with a prefix, so lowercase settings are not
# needed.
from importlib.metadata import version

from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        CELERY_BROKER_URL = 'memory://'
        CELERY_TASK_ALWAYS_EAGER = True
    """,
    code="""
        from celery import Celery
        app = Celery('mysite')
        app.config_from_object('django.conf:settings', namespace='CELERY')
        print(app.conf.broker_url, app.conf.task_always_eager)

        @app.task
        def answer():
            return 42

        print(answer.delay().get())
    """)
check(r.stdout == 'memory:// True\n42\n',
      f"Celery {version('celery')}, namespace='CELERY': "
      f'{r.stdout.split() or last_line(r)}')
