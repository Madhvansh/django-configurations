# ask the author | env: base52 | pull request: 400
# @environ_prefix works for plain values. It is ignored without a word for
# environ_name, and a copied value loses its prefix even without the decorator.
from _case import check, last_line, run


def setting(line, variable, decorator='@environ_prefix(None)'):
    r = run('import copy\n'
            'from configurations import Configuration, environ_prefix, values\n'
            f"{decorator}\nclass Dev(Configuration):\n    SECRET_KEY = 'x'\n"
            f'    X = {line}\n', env={variable: 'found'},
            code='from django.conf import settings; print(settings.X)')
    return r.stdout.strip() or last_line(r)


plain = setting('values.Value()', 'X')
name = setting("values.Value(environ_name='ABC')", 'ABC')
copied = setting('copy.deepcopy(values.Value())', 'DJANGO_X', decorator='')
check((plain, name, copied) == ('found', 'None', 'None'),
      f'prefix None: Value(): {plain}, Value(environ_name="ABC"): {name}; '
      f'no decorator, copied Value(), DJANGO_X is set: {copied}')
