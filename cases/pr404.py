# ask the author | env: base52 | pull request: 404
# Values from systemd credential files. It is always on, so a fixed value
# (environ=False) stops working as soon as a service uses credentials for
# something else, and the name of the file does not follow the variable.
from _case import check, last_line, run


def value(line, files, show='settings.X'):
    r = run('from configurations import Configuration, values\n'
            f"class Dev(Configuration):\n    SECRET_KEY = 'x'\n    {line}\n",
            files={f'credentials/{k}': v for k, v in files.items()},
            env={'CREDENTIALS_DIRECTORY': 'credentials'},
            code=f'from django.conf import settings; print({show})')
    return r.stdout.strip() or last_line(r)


works = value('X = values.SecretValue()', {'X': 'secret\n'})
fixed = value("X = values.Value('fixed', environ=False)", {'other': 'y'})
url = value('DATABASES = values.DatabaseURLValue()',
            {'DATABASE_URL': 'sqlite:///f.db'}, 'settings.DATABASES')
late = value("X = values.Value(environ_name='ABC', late_binding=True)",
             {'ABC': 'secret'})
check(works == 'secret' and fixed.startswith('TypeError') and url == '{}'
      and late == 'None',
      f'secret from a file: {works}; Value("fixed", environ=False): {fixed}; '
      f'file DATABASE_URL: {url}; environ_name="ABC", late_binding, file ABC: '
      f'{late}')
