import os
import sys
import warnings

from importlib import import_module
from unittest import skipUnless
from unittest.mock import patch

import django
from django.conf import Settings
from django.test import TestCase

MODULE = 'tests.settings.deprecated'


class DeprecatedSettingsTests(TestCase):
    """
    Django warns about a deprecated setting as soon as it is set, so defaults
    that the project left alone must not reach the settings module
    """

    def load(self, configuration, **environ):
        # A module that is already imported keeps its first configuration
        sys.modules.pop(MODULE, None)
        with patch.dict(os.environ, clear=True,
                        DJANGO_CONFIGURATION=configuration,
                        DJANGO_SETTINGS_MODULE=MODULE,
                        **environ):
            return import_module(MODULE)

    @skipUnless(django.VERSION >= (6, 1), 'Deprecated in Django 6.1')
    def test_unset_settings_do_not_warn(self):
        self.load('Unset')
        with warnings.catch_warnings():
            warnings.simplefilter('error')
            Settings(MODULE)

    def test_unset_settings_have_djangos_defaults(self):
        self.load('Unset')
        settings = Settings(MODULE)
        self.assertFalse(settings.is_overridden('EMAIL_HOST'))
        self.assertEqual(settings.EMAIL_HOST, 'localhost')
        self.assertEqual(settings.EMAIL_PORT, 25)

    def test_changed_setting_is_kept(self):
        deprecated = self.load('Changed')
        self.assertEqual(deprecated.EMAIL_HOST, 'mail.example.com')
        self.assertFalse(hasattr(deprecated, 'EMAIL_PORT'))

    def test_environment_is_kept(self):
        deprecated = self.load('FromEnvironment',
                               DJANGO_EMAIL_HOST='mail.example.com')
        self.assertEqual(deprecated.EMAIL_HOST, 'mail.example.com')

    def test_default_is_readable_in_the_class(self):
        deprecated = self.load('UsesDefault')
        self.assertEqual(deprecated.SERVER_EMAIL, 'root@localhost')
