# answered | env: base52
# configurations.Settings was removed in 2.0; the class is called Configuration.
from _case import check, last_line, run

r = run(
    """
    from configurations import Settings

    class Dev(Settings):
        SECRET_KEY = 'x'
    """,
    manage=['migrate'])
check("cannot import name 'Settings' from 'configurations'" in last_line(r),
      last_line(r).split(' (')[0])
