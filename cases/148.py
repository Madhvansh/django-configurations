# answered | env: base52
# A SecretValue used in a string in the class body gives "None". A property
# works, and so does environ_name for variables of the real environment.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        BUCKET = values.SecretValue()
        ONE = 'https://example.com/{}/'.format(BUCKET)
        NOW = values.SecretValue(environ_name='BUCKET')
        TWO = 'https://example.com/{}/'.format(NOW)

        @property
        def THREE(self):
            return 'https://example.com/{}/'.format(self.BUCKET)
    """,
    env={'DJANGO_BUCKET': 'mine'},
    code="""
        from django.conf import settings
        print(settings.ONE, settings.TWO, settings.THREE)
    """)
check(r.stdout.split() == ['https://example.com/None/',
                           'https://example.com/mine/',
                           'https://example.com/mine/'],
      f'class body, environ_name, property: {r.stdout.strip() or last_line(r)}')
