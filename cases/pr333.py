# decline | env: base52 | pull request: 333
# Readable messages, but manage.py then ends with exit code 0, and a wrong URL
# (the case of issue 271) turns into AppRegistryNotReady.
from _case import check, last_line, run


def manage(line, **env):
    return run('from configurations import Configuration, values\n'
               f"class Dev(Configuration):\n    SECRET_KEY = 'x'\n    {line}\n",
               manage=['check'], env=env)


number = manage('PORT = values.IntegerValue(1)', DJANGO_PORT='abc')
name = manage('pass', DJANGO_CONFIGURATION='Nope')
url = manage('HOOK = values.URLValue()', DJANGO_HOOK='')
check('PORT was given an invalid value' in number.stderr
      and (number.returncode, name.returncode) == (0, 0)
      and 'AppRegistryNotReady' in last_line(url),
      f'manage.py check with a wrong number: exit code {number.returncode}, '
      f'with a mistyped configuration: exit code {name.returncode}, '
      f'with an empty URL: {last_line(url)[:62]}')
