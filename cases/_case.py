"""Helpers for the case scripts: a throwaway project and one line of output.

run() writes mysite/settings.py and manage.py to a temporary folder and runs
Python code or a manage.py command there in a new process. check() prints the
result line of a case and sets the exit code: 0 if the case behaved as its
verdict in TRIAGE.md says, 1 if not.
"""
import os
import signal
import subprocess
import sys
import tempfile
from pathlib import Path
from textwrap import dedent

# The manage.py from the project's documentation (README.rst).
MANAGE = """
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    os.environ.setdefault('DJANGO_CONFIGURATION', 'Dev')

    from configurations.management import execute_from_command_line

    execute_from_command_line(sys.argv)
"""


def run(settings, code=None, manage=None, env=None, files=None, options=(),
        setup=True, seconds=40):
    """
    Give either `code` (runs after configurations.setup(), unless setup is
    False) or `manage` (a list of arguments for manage.py). `files` maps more
    file names to their content. A run that takes longer than `seconds` is
    stopped with everything it started, and its return code is None.
    """
    with tempfile.TemporaryDirectory(prefix='djb-') as folder:
        everything = {
            'manage.py': MANAGE,
            'mysite/__init__.py': '',
            'mysite/settings.py': settings,
            **(files or {}),
        }
        for name, content in everything.items():
            if content is None:
                continue
            path = Path(folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(dedent(content))
        environ = {
            'PATH': os.environ['PATH'],
            'HOME': folder,
            'PYTHONPATH': os.pathsep.join(
                filter(None, [folder, os.environ.get('PYTHONPATH')])),
            'DJANGO_SETTINGS_MODULE': 'mysite.settings',
            'DJANGO_CONFIGURATION': 'Dev',
            **(env or {}),
        }
        environ = {k: v for k, v in environ.items() if v is not None}
        if code is not None:
            start = ('import configurations\nconfigurations.setup()\n'
                     if setup else '')
            args = ['-c', start + dedent(code)]
        else:
            args = ['manage.py', *manage]
        process = subprocess.Popen(
            [sys.executable, *options, *args], cwd=folder, env=environ,
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            out, err = process.communicate(timeout=seconds)
            code = process.returncode
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
            out, err = process.communicate()
            code = None
        return subprocess.CompletedProcess(args, code, out, err)


def last_line(result):
    """The last line on stderr, which is the error a user reads first."""
    lines = result.stderr.strip().splitlines()
    return lines[-1] if lines else '(no error)'


def check(as_expected, evidence):
    """Print the result line of the case; the exit code says if it held."""
    name = Path(sys.argv[0]).stem
    name = f'PR {name[2:]}' if name.startswith('pr') else f'#{name}'
    print(f"{name}\t{'ok' if as_expected else 'DIFFERENT'}\t{evidence}",
          flush=True)
    sys.exit(0 if as_expected else 1)


def project_tests(*labels):
    """Run tests of django-configurations itself, from the source folder."""
    import configurations
    root = Path(configurations.__file__).parent.parent
    return subprocess.run(
        [sys.executable, '-m', 'configurations', 'test', '-v1', *labels],
        cwd=root, capture_output=True, text=True, timeout=50,
        env={'PATH': os.environ['PATH'], 'PYTHONPATH': str(root),
             'PYTHONDONTWRITEBYTECODE': '1',
             'DJANGO_SETTINGS_MODULE': 'tests.settings.main',
             'DJANGO_CONFIGURATION': 'Test'})
