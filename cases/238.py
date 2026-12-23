# answered, same question as 379 | env: base52
# A SecretValue used inside a dict stays an object there. A property works.
from _case import check, last_line, run


def dumps(body):
    r = run('from configurations import Configuration, values\n' + body,
            env={'KEY': 'secret'},
            code='import json\nfrom django.conf import settings\n'
                 'print(json.dumps(settings.OPTIONS))')
    return r.stdout.strip() or last_line(r)


inside = dumps("""
class Dev(Configuration):
    SECRET_KEY = 'x'
    KEY = values.SecretValue(environ_prefix='')
    OPTIONS = {'key': KEY}
""")
prop = dumps("""
class Dev(Configuration):
    SECRET_KEY = 'x'
    KEY = values.SecretValue(environ_prefix='')

    @property
    def OPTIONS(self):
        return {'key': self.KEY}
""")
check('SecretValue is not JSON serializable' in inside
      and prop == '{"key": "secret"}',
      f'in the class body: {inside}; as a property: {prop}')
