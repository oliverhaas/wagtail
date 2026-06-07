"""Settings approximating a real application that uses Wagtail.

Identical to Wagtail's own test settings, but with the internal test apps
(wagtail.test.*) removed from INSTALLED_APPS. So `migrate` here builds only the
*shipped* Wagtail schema that an end-user project actually gets, with none of
the test scaffolding that dominates the regular test database.
"""

from wagtail.test.settings import *  # noqa: F401,F403

_TEST_ONLY_APPS = {
    "wagtail.test.earlypage",
    "wagtail.test.testapp",
    "wagtail.test.demosite",
    "wagtail.test.snippets",
    "wagtail.test.routablepage",
    "wagtail.test.i18n",
    "wagtail.test.streamfield_migrations",
    # the test settings replace the real users app with a custom-user test app
    "wagtail.test.customuser",
    "wagtail.test.emailuser",
    "wagtail.test.apps.CustomUsersAppConfig",
}

INSTALLED_APPS = [app for app in INSTALLED_APPS if app not in _TEST_ONLY_APPS]  # noqa: F405

# A standard Wagtail app uses the real users app and Django's default user model.
if "wagtail.users" not in INSTALLED_APPS:
    INSTALLED_APPS.append("wagtail.users")
AUTH_USER_MODEL = "auth.User"
