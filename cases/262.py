# answered, one sentence is missing in the docs | env: base52
# post_setup() is a class method, so a property needs an instance: cls().
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'

        @property
        def my_computed_value(self):
            return False

        @classmethod
        def post_setup(cls):
            super().post_setup()
            print(type(cls.my_computed_value).__name__,
                  cls().my_computed_value)
    """,
    manage=['check'])
check(r.stdout.startswith('property False\n'),
      f'in post_setup(): cls.x is a {r.stdout.split()[0]} object, '
      f'cls().x is {r.stdout.split()[1]}' if r.stdout else last_line(r))
