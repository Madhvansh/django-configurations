# fixed by pull request 414 (c1593ec) | env: base61 | old: rel61
# MAILERS in Django 6.1 next to Django's own defaults for the EMAIL_* settings.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        MAILERS = {'default': {
            'BACKEND': 'django.core.mail.backends.console.EmailBackend',
        }}
    """,
    manage=['sendtestemail', 'someone@example.com'])
sent = 'To: someone@example.com' in r.stdout
check(r.returncode == 0 and sent,
      'a mail is sent through MAILERS' if sent else last_line(r)[:150])
