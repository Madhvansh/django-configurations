# answered | env: base52
# In the class body a Value still has its default. A property sees the value
# from the .env file.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        DOTENV = '.env'
        TOOLBAR = values.BooleanValue(False)
        print('class body:', TOOLBAR)

        @property
        def INSTALLED_APPS(self):
            apps = ['django.contrib.humanize']
            if self.TOOLBAR:
                apps.append('debug_toolbar')
            return apps
    """,
    files={'.env': 'DJANGO_TOOLBAR=True\n', 'debug_toolbar/__init__.py': ''},
    code="""
        from django.conf import settings
        print('property:', settings.INSTALLED_APPS)
    """)
lines = r.stdout.splitlines()
check(lines == ['class body: False',
                "property: ['django.contrib.humanize', 'debug_toolbar']"],
      '; '.join(lines) or last_line(r))
