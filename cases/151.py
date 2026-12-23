# idea | env: base52
# DictValue replaces its default. Merging takes a second setting and a property.
from _case import check, last_line, run

r = run(
    """
    from configurations import Configuration, values

    class Dev(Configuration):
        SECRET_KEY = 'x'
        ONE = values.DictValue({'foo': 'val1', 'bar': 'val2'})
        TWO_CHANGES = values.DictValue()

        @property
        def TWO(self):
            return {'foo': 'val1', 'bar': 'val2', **self.TWO_CHANGES}
    """,
    env={'DJANGO_ONE': "{'foo': 'new'}", 'DJANGO_TWO_CHANGES': "{'foo': 'new'}"},
    code='from django.conf import settings; print(settings.ONE, settings.TWO)')
check(r.stdout == "{'foo': 'new'} {'foo': 'new', 'bar': 'val2'}\n",
      f'DictValue, property: {r.stdout.strip() or last_line(r)}')
