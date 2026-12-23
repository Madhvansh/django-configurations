# happens | env: base52
# --config of any management command is taken for --configuration, because
# argparse accepts shortened options (importer.py:101).
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        INSTALLED_APPS = ['app']
    """,
    manage=['queue_runner', '--config=./special.py'],
    files={
        'app/__init__.py': '',
        'app/management/commands/queue_runner.py': """
            from django.core.management.base import BaseCommand

            class Command(BaseCommand):
                def add_arguments(self, parser):
                    parser.add_argument('--config')

                def handle(self, **options):
                    print('config is', options['config'])
        """,
    })
check("Couldn't find configuration './special.py'" in last_line(r),
      f'queue_runner --config=./special.py: '
      f'{r.stdout.strip() or last_line(r)}')
