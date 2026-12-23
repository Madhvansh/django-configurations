# answered, one sentence is missing in the docs | env: base52
# The name of the configuration that is in use.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
    """,
    code="""
        from django.conf import settings
        print(settings.CONFIGURATION)
    """)
check(r.stdout == 'mysite.settings.Dev\n',
      f'settings.CONFIGURATION: {r.stdout.strip() or last_line(r)}')
