# small change needed | env: base52 | pull request: 401
# procrastinate looks at the known options in add_arguments(). The pull request
# makes --configuration known there, but commands that use the documented
# **kwargs of create_parser() still fail.
from _case import check, last_line, run

COMMAND = """
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    def add_arguments(self, parser):
        self.known = {action.dest for action in parser._actions}

    def handle(self, **options):
        print('configuration' in self.known)
"""
KWARGS = """
    def create_parser(self, prog_name, subcommand, **kwargs):
        return super().create_parser(prog_name, subcommand,
                                     conflict_handler='resolve', **kwargs)
"""


def command(source):
    r = run("""
        from configurations import Configuration

        class Dev(Configuration):
            SECRET_KEY = 'x'
            INSTALLED_APPS = ['app']
        """, manage=['command'],
        files={'app/__init__.py': '', 'app/management/commands/command.py': source})
    return r.stdout.strip() or last_line(r)


known, kwargs = command(COMMAND), command(COMMAND + KWARGS)
check(known == 'True' and 'unexpected keyword argument' in kwargs,
      f'--configuration is known in add_arguments(): {known}; '
      f'create_parser() with conflict_handler: {kwargs}')
