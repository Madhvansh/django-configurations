# answered, documented in docs/patterns.rst | env: base52
# post_setup() runs when all settings are copied already. The same change in
# setup() or pre_setup(), or a property, works.
from _case import check, last_line, run


def debug(body):
    r = run('from configurations import Configuration\n'
            'class Dev(Configuration):\n'
            "    SECRET_KEY = 'x'\n    ENV = 'Dev'\n    DEBUG = False\n" + body,
            code='from django.conf import settings; print(settings.DEBUG)')
    return r.stdout.strip() or last_line(r)


HOOK = """
    @classmethod
    def {0}(cls):
        super().{0}()
        cls.DEBUG = cls.ENV == 'Dev'
"""
results = {name: debug(HOOK.format(name))
           for name in ('pre_setup', 'setup', 'post_setup')}
results['property'] = debug(
    "    @property\n    def DEBUG(self):\n        return self.ENV == 'Dev'\n")
check(results == {'pre_setup': 'True', 'setup': 'True', 'post_setup': 'False',
                  'property': 'True'}, f'DEBUG set in: {results}')
