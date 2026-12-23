# happens | env: base52 | same cause as 329
# A pristine method gets self as its first argument as soon as it is inherited:
# the copy in the child class (base.py:29-33) is no longer a static method.
from _case import check, last_line, run


def call(body):
    r = run('from configurations import Configuration, pristinemethod\n'
            + body, code='from django.conf import settings; '
                         'print(settings.TEST(4))')
    return r.stdout.strip() or last_line(r)


own = call("""
class Dev(Configuration):
    SECRET_KEY = 'x'

    @pristinemethod
    def TEST(x):
        return x
""")
inherited = call("""
class Base(Configuration):
    SECRET_KEY = 'x'

    @pristinemethod
    def TEST(x):
        return x

class Dev(Base):
    pass
""")
check(own == '4' and 'takes 1 positional argument but 2' in inherited,
      f'settings.TEST(4), defined in the used class: {own}; '
      f'inherited: {inherited}')
