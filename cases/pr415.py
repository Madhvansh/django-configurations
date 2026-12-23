# small change needed | env: base61 | pull request: 415
# With this pull request every value survives pickle and copy. Its early
# "return instance" is not needed for that, and it changes value classes that
# set environ_name themselves: they give an object instead of the final string.
import copy
import os
import pickle

from _case import check

from configurations import values as v

os.environ['DJANGO_BUCKET'] = 'mine'
VALUES = [
    v.Value('a'), v.BooleanValue(True), v.IntegerValue(4),
    v.PositiveIntegerValue(4), v.FloatValue(1.5), v.DecimalValue(1),
    v.ListValue(['a']), v.TupleValue(('a',)), v.SetValue({'a'}),
    v.SingleNestedListValue([['a']]), v.SingleNestedTupleValue((('a',),)),
    v.BackendsValue(['os.path.join']), v.DictValue({'a': 1}),
    v.EmailValue('a@b.de'), v.URLValue('http://b.de'), v.IPValue('127.0.0.1'),
    v.RegexValue('a', regex='a+'), v.PathValue('/tmp'), v.SecretValue(),
    v.EmailURLValue(), v.DatabaseURLValue(), v.CacheURLValue(),
    v.SearchURLValue()]
WAYS = [lambda x, n=n: pickle.loads(pickle.dumps(x, n))
        for n in range(pickle.HIGHEST_PROTOCOL + 1)] + [copy.copy, copy.deepcopy]


class Bucket(v.SecretValue):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, environ_name='BUCKET', **kwargs)


broken = set()
for value in VALUES:
    for way in WAYS:
        try:
            new = way(value)
            if (type(new), new.value, new.default, set(vars(new))) != (
                    type(value), value.value, value.default, set(vars(value))):
                broken.add(type(value).__name__)
        except ValueError:
            broken.add(type(value).__name__)
check(not broken and type(Bucket()) is Bucket,
      f'{len(VALUES)} kinds of values, {len(WAYS)} ways to pickle or copy, '
      f'broken: {sorted(broken) or "none"}; a value class that sets '
      f'environ_name itself gives: {type(Bucket()).__name__} (should be: str)')
