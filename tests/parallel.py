"""Used by test_main to run tests in two processes."""

from django.conf import settings
from django.test import TestCase


class FirstTests(TestCase):

    def test_setting(self):
        self.assertEqual(settings.METHOD_SETTING, 2)


class SecondTests(TestCase):

    def test_setting(self):
        self.assertEqual(settings.METHOD_SETTING, 2)
