# answered (three questions) | env: base52
# Values inside the DATABASES dict: 1. with environ_name they are read before
# the .env file is loaded, 2. without it the Value object stays in the dict,
# 3. DatabaseURLValue() is not a dict yet in the class body. A property works.
from _case import check, last_line, run

ENV = {'.env': 'DJANGO_DB_NAME=db.sqlite3\nDJANGO_DB_PASSWORD=secret\n'
               'DATABASE_URL=sqlite:///db.sqlite3\n'}
HEAD = """
from configurations import Configuration, values

class Dev(Configuration):
    SECRET_KEY = 'x'
    DOTENV = '.env'
"""
SHOW = """
from django.conf import settings
print({key: value if type(value) in (str, dict, type(None)) else type(value)
       for key, value in settings.DATABASES['default'].items()})
"""


def answer(body):
    r = run(HEAD + body, code=SHOW, files=ENV)
    return r.stdout.strip() or last_line(r)


one = answer("""
    DATABASES = {'default': {'NAME': values.Value(environ_name='DB_NAME')}}
""")
one_secret = answer("""
    DATABASES = {'default': {
        'PASSWORD': values.SecretValue(environ_name='DB_PASSWORD')}}
""")
two = answer("""
    DB_NAME = values.Value()
    DATABASES = {'default': {'NAME': DB_NAME}}
""")
three = answer("""
    DATABASES = values.DatabaseURLValue()
    DATABASES['default']['OPTIONS'] = {}
""")
works = answer("""
    DB_NAME = values.Value()
    DB_PASSWORD = values.SecretValue()

    @property
    def DATABASES(self):
        return {'default': {'ENGINE': 'django.db.backends.sqlite3',
                            'NAME': self.DB_NAME,
                            'PASSWORD': self.DB_PASSWORD}}
""")
works_url = answer("""
    DATABASE = values.DatabaseURLValue(environ_name='DATABASE_URL',
                                       late_binding=True)

    @property
    def DATABASES(self):
        databases = self.DATABASE
        databases['default']['OPTIONS'] = {'timeout': 20}
        return databases
""")
check("'NAME': None" in one and 'is required to be set' in one_secret
      and 'values.Value' in two and 'not subscriptable' in three
      and "'NAME': 'db.sqlite3', 'PASSWORD': 'secret'" in works
      and "'OPTIONS': {'timeout': 20}" in works_url,
      f'1: {one} / {one_secret}; 2: {two}; '
      f'3: {three[:70]}; with a property: {works}')
