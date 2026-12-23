# happens | env: base52
# configurations/wsgi.py and asgi.py build an application when they are
# imported, and get_wsgi_application() then builds a second one.
from _case import check, run

r = run(
    """
    from configurations import Configuration

    class Dev(Configuration):
        SECRET_KEY = 'x'
        MIDDLEWARE = ['mysite.middleware.Counted']
    """,
    files={'mysite/middleware.py': """
        class Counted:
            def __init__(self, get_response):
                print('built')
    """},
    code="""
        from configurations.wsgi import get_wsgi_application
        application = get_wsgi_application()
        print('--')
        from configurations.asgi import get_asgi_application
        application = get_asgi_application()
    """, setup=False)
wsgi, _, asgi = r.stdout.partition('--')
check(wsgi.count('built') == asgi.count('built') == 2,
      f'middleware built {wsgi.count("built")} times for one WSGI and '
      f'{asgi.count("built")} times for one ASGI application')
