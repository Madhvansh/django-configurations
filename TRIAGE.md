# django-configurations: open issues and pull requests

I went through everything that was open in [jazzband/django-configurations](https://github.com/jazzband/django-configurations) on 23 December 2026: 57 issues and 9 pull requests. Where a report can be tried, I tried it on `master` ([2274641](https://github.com/jazzband/django-configurations/commit/2274641)), mostly with Django 5.2 and Python 3.13. The scripts are in [`cases`](cases), so you can repeat them.

I used Claude Code to run the tests and to write this page. What I suggest here is only a proposal, the maintainers decide.

## In short

- **11 reports are bugs that still happen.** 9 are fixed already, 20 are questions that have an answer, 1 I could not repeat, and 16 are ideas or requests for the docs.
- **27 issues could be closed now.** 13 more could follow: 6 with the next release, 4 when the docs are corrected, 3 with the move to Django Commons. 17 should stay open.
- **I reviewed six pull requests.** [#415](https://github.com/jazzband/django-configurations/issues/415), [#401](https://github.com/jazzband/django-configurations/issues/401), [#364](https://github.com/jazzband/django-configurations/issues/364) and [#330](https://github.com/jazzband/django-configurations/issues/330) need a small change, [#404](https://github.com/jazzband/django-configurations/issues/404) and [#400](https://github.com/jazzband/django-configurations/issues/400) a bit more.
- **[#330](https://github.com/jazzband/django-configurations/issues/330) must not go in as it is.** Projects would lose every Django setting that a parent class sets, and all tests still pass. My review has a fix and a test for it.

## Before the next release

1. Merge [#418](https://github.com/jazzband/django-configurations/issues/418), which makes the package build again. It is approved.
2. Stop the 12 warnings that every project gets on Django 6.1. I have a tested change that builds on [#418](https://github.com/jazzband/django-configurations/issues/418).
3. Correct the message for a mistyped configuration name. On `master` it now ends with "(most likely due to a circular import)", which sends people in the wrong direction. 2.5.1 doesn't say that.
4. Make `manage.py test --parallel` work on Python 3.14 ([#413](https://github.com/jazzband/django-configurations/issues/413)). It needs [#415](https://github.com/jazzband/django-configurations/issues/415) and a second small change, because the new processes have no settings importer.

## Pull requests

| Pull request | State | What is missing |
| --- | --- | --- |
| [#418](https://github.com/jazzband/django-configurations/issues/418) Package build, Python 3.15 | ready, approved | the merge |
| [#415](https://github.com/jazzband/django-configurations/issues/415) Pickling and copying values | [small change](https://github.com/jazzband/django-configurations/pull/415#pullrequestreview-6485880664) | Two lines should go, they change value classes that set `environ_name` themselves. |
| [#401](https://github.com/jazzband/django-configurations/issues/401) Commands of procrastinate | [small change](https://github.com/jazzband/django-configurations/pull/401#pullrequestreview-6485882919) | A parent parser is simpler and also helps commands that pass arguments on to `create_parser()`. Needs a test. |
| [#364](https://github.com/jazzband/django-configurations/issues/364) `DOTENV` as a dictionary | [small change](https://github.com/jazzband/django-configurations/pull/364#pullrequestreview-6485883931) | `reload` has no effect and can go. The docs don't build. |
| [#330](https://github.com/jazzband/django-configurations/issues/330) Inheritance in Python's order | [small change](https://github.com/jazzband/django-configurations/pull/330#pullrequestreview-6485881784) | One condition and one test, see above. Better in the release after the next one, because some projects will see other values. |
| [#404](https://github.com/jazzband/django-configurations/issues/404) Secrets from systemd | [questions](https://github.com/jazzband/django-configurations/pull/404#pullrequestreview-6485885125) | It's always on, and URL values look for a file with another name. Needs tests and docs. |
| [#400](https://github.com/jazzband/django-configurations/issues/400) `environ_prefix` for a class | [questions](https://github.com/jazzband/django-configurations/pull/400#pullrequestreview-6485886134) | Copied values lose their prefix, and values with `environ_name` don't get it. Needs docs. |
| [#333](https://github.com/jazzband/django-configurations/issues/333) Other error messages | I would decline it | With it, `manage.py` ends with exit code 0 after a wrong value, so a deployment doesn't notice. A small change for [#271](https://github.com/jazzband/django-configurations/issues/271) gives the useful part. |
| [#411](https://github.com/jazzband/django-configurations/issues/411) Updates of GitHub Actions | with the move | The release workflow changes there anyway. |

## Bugs that still happen (11)

| Issue | What happens | Next step |
| --- | --- | --- |
| [#413](https://github.com/jazzband/django-configurations/issues/413) Parallel tests on Python 3.14 | With Django 6.0 or newer the test run fails or never ends. A `BooleanValue` can't be sent to the new processes. | [#415](https://github.com/jazzband/django-configurations/issues/415) and a second change, see above. Until then this line in `manage.py` helps on Linux: `multiprocessing.set_start_method('fork')`. |
| [#380](https://github.com/jazzband/django-configurations/issues/380) `.env` with `environ_name` | The value is read in the class body, before the `.env` file is loaded, so it's `None`. `runserver` hides that, because its second process inherits the variables. | `late_binding=True` solves it, but the docs don't mention it. |
| [#363](https://github.com/jazzband/django-configurations/issues/363) WSGI application is built twice | Importing `configurations.wsgi` builds an application, `get_wsgi_application()` builds another one. The same for ASGI. | Small fix. Until then, `from configurations.wsgi import application` builds only one. |
| [#343](https://github.com/jazzband/django-configurations/issues/343) `--config` of other commands | It's taken for `--configuration`, because argparse accepts shortened options. | Small fix. Until then it helps to add `--configuration=...` at the end. |
| [#329](https://github.com/jazzband/django-configurations/issues/329) Order of inheritance | Every class gets a copy of its parents' settings. With two parents that share a base class, the base class wins. | [#330](https://github.com/jazzband/django-configurations/issues/330) with one more condition. |
| [#257](https://github.com/jazzband/django-configurations/issues/257) Pristine methods | They work in the class that defines them, but not when they are inherited. | [#330](https://github.com/jazzband/django-configurations/issues/330) fixes this too. |
| [#271](https://github.com/jazzband/django-configurations/issues/271) Errors in values | "Cannot interpret URL value ''" names neither the setting nor the variable. | Small fix: add both names. |
| [#149](https://github.com/jazzband/django-configurations/issues/149) A value as default of another value | `Value(CITY)` takes the default of `CITY` and not its final value. The example in the docs is wrong as well. | Correct the docs first. A method that returns a `Value` works. |
| [#348](https://github.com/jazzband/django-configurations/issues/348) tox 4 | `skipsdist` in `tox.ini` keeps tox 4 from installing the project. | Remove it, then the pins `tox<4` and `tox-gh-actions<3` can go. |
| [#362](https://github.com/jazzband/django-configurations/issues/362) `STATICFILES_STORAGE` and `STORAGES` | Only on Django 4.2 and 5.0: projects that set one of the old settings can't start, because Django's default for `STORAGES` is passed on too. | Low priority, both versions are out of support. |
| [#373](https://github.com/jazzband/django-configurations/issues/373) Warnings for `USE_L10N` and two others | Only on Django 4.2. | Same cause as [#362](https://github.com/jazzband/django-configurations/issues/362). |

## Could be closed now (27)

| Issue | Why |
| --- | --- |
| [#387](https://github.com/jazzband/django-configurations/issues/387) Test failure with dj-database-url 2.2 | Fixed on `master` by [#392](https://github.com/jazzband/django-configurations/issues/392). |
| [#332](https://github.com/jazzband/django-configurations/issues/332) Tests for redis and email URLs | Fixed in 2.4 by [#337](https://github.com/jazzband/django-configurations/issues/337). |
| [#236](https://github.com/jazzband/django-configurations/issues/236) `find_spec` is missing | Fixed in 2.4.2. |
| [#407](https://github.com/jazzband/django-configurations/issues/407) Tests need django-redis | They pass on Django 5.0 without it. Only the old django-cache-url 3.2.3 needs it. |
| [#382](https://github.com/jazzband/django-configurations/issues/382) Docs don't build | The report used Django 5.0 on Python 3.9, which Django 5.0 doesn't support. On Python 3.12 the same command works. |
| [#379](https://github.com/jazzband/django-configurations/issues/379), [#238](https://github.com/jazzband/django-configurations/issues/238) Values inside a dictionary | Only settings themselves are replaced, not values inside them. A property works. |
| [#235](https://github.com/jazzband/django-configurations/issues/235), [#148](https://github.com/jazzband/django-configurations/issues/148) Values in the class body | There a value isn't final yet. A property sees the final one. |
| [#359](https://github.com/jazzband/django-configurations/issues/359), [#152](https://github.com/jazzband/django-configurations/issues/152) Scripts without `manage.py` | `configurations.setup()` takes the place of `django.setup()`. The docs have it under "Standalone scripts". |
| [#334](https://github.com/jazzband/django-configurations/issues/334) `modify_settings` | It only works with lists, plain Django gives the same error. `override_settings(DEBUG=True)` works. |
| [#276](https://github.com/jazzband/django-configurations/issues/276) pylint-django | It works with `--init-hook="import configurations; configurations.setup()"`. |
| [#269](https://github.com/jazzband/django-configurations/issues/269) Lowercase settings for Celery | Celery reads uppercase settings with `namespace='CELERY'`. |
| [#260](https://github.com/jazzband/django-configurations/issues/260) gunicorn: configuration not found | The module in `DJANGO_SETTINGS_MODULE` has to import the class. |
| [#193](https://github.com/jazzband/django-configurations/issues/193) Configuration from another package | The project's own class can set `DOTENV`, the class from the package then reads that file. |
| [#192](https://github.com/jazzband/django-configurations/issues/192) "cannot import name 'Settings'" | `configurations.Settings` was removed in 2.0, the other app has to change. |
| [#188](https://github.com/jazzband/django-configurations/issues/188) Changes in `post_setup()` | It runs after the settings are copied. `setup()`, `pre_setup()` or a property work. |
| [#187](https://github.com/jazzband/django-configurations/issues/187) A package with mixins | django-kaio offers that. |
| [#151](https://github.com/jazzband/django-configurations/issues/151) Merging a `DictValue` with its default | A property with two lines does it. |
| [#87](https://github.com/jazzband/django-configurations/issues/87) Variables with mod_wsgi | Variables that are set at the top of the WSGI file work. I tried that without Apache. |
| [#63](https://github.com/jazzband/django-configurations/issues/63) Mixins that extend lists | A property with `super().INSTALLED_APPS + [...]` joins them. |
| [#313](https://github.com/jazzband/django-configurations/issues/313), [#312](https://github.com/jazzband/django-configurations/issues/312) Black, .editorconfig | Same decision as [#317](https://github.com/jazzband/django-configurations/issues/317). |
| [#175](https://github.com/jazzband/django-configurations/issues/175) Simpler usage | Same goal as [#360](https://github.com/jazzband/django-configurations/issues/360). |
| [#166](https://github.com/jazzband/django-configurations/issues/166) Templates for Django 2 | Same request as [#184](https://github.com/jazzband/django-configurations/issues/184). |
| [#36](https://github.com/jazzband/django-configurations/issues/36) Tutorial | [#388](https://github.com/jazzband/django-configurations/issues/388) says exactly what is missing. |

## Could be closed later (13)

- **With the next release:** [#416](https://github.com/jazzband/django-configurations/issues/416) and [#406](https://github.com/jazzband/django-configurations/issues/406) (fixed by [#414](https://github.com/jazzband/django-configurations/issues/414)), [#405](https://github.com/jazzband/django-configurations/issues/405) and [#403](https://github.com/jazzband/django-configurations/issues/403) ([#386](https://github.com/jazzband/django-configurations/issues/386)), [#402](https://github.com/jazzband/django-configurations/issues/402) ([#384](https://github.com/jazzband/django-configurations/issues/384) and [#389](https://github.com/jazzband/django-configurations/issues/389)), [#394](https://github.com/jazzband/django-configurations/issues/394) ([#418](https://github.com/jazzband/django-configurations/issues/418)).
- **When the docs are corrected:** [#280](https://github.com/jazzband/django-configurations/issues/280) (`settings.CONFIGURATION` has the name of the active class), [#267](https://github.com/jazzband/django-configurations/issues/267) (mypy needs a small plugin file), [#262](https://github.com/jazzband/django-configurations/issues/262) (`cls().x` in `post_setup()`), [#184](https://github.com/jazzband/django-configurations/issues/184) (the template is for Django 1.8 and doesn't start any more, so that section can go).
- **With the move:** [#390](https://github.com/jazzband/django-configurations/issues/390) and [#314](https://github.com/jazzband/django-configurations/issues/314) (Codecov), [#348](https://github.com/jazzband/django-configurations/issues/348) (tox 4).

## Should stay open (17)

- The bugs above, except [#348](https://github.com/jazzband/django-configurations/issues/348).
- [#167](https://github.com/jazzband/django-configurations/issues/167): settings of django-appconf disappear. I could not repeat it with django-appconf 1.2, so it needs a small project that shows it.
- Ideas: [#388](https://github.com/jazzband/django-configurations/issues/388) (guide for converting a project), [#360](https://github.com/jazzband/django-configurations/issues/360) (work without the import hook), [#350](https://github.com/jazzband/django-configurations/issues/350) (`.env` file that may be missing, see [#364](https://github.com/jazzband/django-configurations/issues/364)), [#317](https://github.com/jazzband/django-configurations/issues/317) (pre-commit), [#306](https://github.com/jazzband/django-configurations/issues/306) (tests for WSGI and ASGI), [#240](https://github.com/jazzband/django-configurations/issues/240) (prefix for a class, see [#400](https://github.com/jazzband/django-configurations/issues/400)).

## Found on the way

- Parallel tests also never end with the start method `spawn`, the default on macOS and Windows. That is so with 2.5.1 and Django 4.2 too. I tried it on Linux.
- `PathValue('~')` leaves `'~'` in the settings, although the docs say that the path is expanded.
- Commands that pass arguments on to `create_parser()`, as Django describes it, stop with a `TypeError`.
- Some examples in the docs don't work: the variables in the `.env` example need the prefix `DJANGO_`, `checks_exists` should be `check_exists`, `TEMPLATE_CONTEXT_PROCESSORS` is gone from Django, and so is the module that `configurations/fastcgi.py` imports.

## Not tested

Windows, macOS, Apache with mod_wsgi, and a real Redis or PostgreSQL server.
