# happens | env: base52
# With environ_name a value is read while the class body runs, and that is
# before the .env file is loaded. runserver hides it: its second process
# inherits the variables that the first one loaded.
from _case import check, run

SETTINGS = """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        DEBUG = True
        DOTENV = '.env'
        MY_URL = values.Value(environ_name='MY_URL')
        LATE = values.Value(environ_name='MY_URL', late_binding=True)
        PLAIN = values.Value(environ_prefix=None, environ_required=False)

        @classmethod
        def post_setup(cls):
            super().post_setup()
            print('MY_URL', cls.MY_URL, 'LATE', cls.LATE, 'PLAIN', cls.PLAIN,
                  flush=True)
"""
ENV = {'.env': 'DJANGO_MY_URL=from-dotenv\nPLAIN=from-dotenv\n'}


def shown(*manage, **kwargs):
    r = run(SETTINGS, manage=manage, files=ENV, **kwargs)
    return [li for li in r.stdout.splitlines() if li.startswith('MY_URL')]


one = shown('check')
two = shown('runserver', '127.0.0.1:0', seconds=4)
check(one == ['MY_URL None LATE from-dotenv PLAIN from-dotenv']
      and two[0].startswith('MY_URL None')
      and two[-1].startswith('MY_URL from-dotenv'),
      f'check: {one}; runserver, first and second process: '
      f'{[t.split(" LATE")[0] for t in two]}')
