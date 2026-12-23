# idea | env: base52 | pull request: 400
# There is no way to change the DJANGO_ prefix for all values at once; every
# value needs environ_prefix=None.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        ONE = values.Value()
        TWO = values.Value(environ_prefix=None)
        THREE = values.Value(environ_name='TWO')
    """,
    env={'ONE': '1', 'TWO': '2'},
    code="""
        from django.conf import settings
        print(settings.ONE, settings.TWO, settings.THREE)
    """)
check(r.stdout == 'None 2 None\n',
      f'without the prefix in the environment: Value(), '
      f'environ_prefix=None, environ_name: {r.stdout.strip() or last_line(r)}')
