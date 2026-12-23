# answered | env: base52
# A configuration class from another package reads the .env file that the class
# of the project names in DOTENV.
from _case import check, last_line, run

r = run(
    """
    from pathlib import Path
    from core_package.settings import CoreConfiguration

    class Dev(CoreConfiguration):
        DOTENV = Path(__file__).parent.parent / '.env'
    """,
    files={
        '.env': 'DJANGO_SECRET_KEY=from-the-project\n',
        'core_package/__init__.py': '',
        'core_package/settings.py': """
            from configurations import Configuration, values

            class CoreConfiguration(Configuration):
                SECRET_KEY = values.SecretValue()
        """,
    },
    code='from django.conf import settings; print(settings.SECRET_KEY)')
check(r.stdout == 'from-the-project\n',
      f'SECRET_KEY of the external class: {r.stdout.strip() or last_line(r)}')
