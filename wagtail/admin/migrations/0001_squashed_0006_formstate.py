import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


# Functions from the following migrations need manual copying.
# Move them and any dependencies into this file, then update the
# RunPython operations to refer to the local versions:
# wagtail.admin.migrations.0001_create_admin_access_permissions

from importlib import import_module as _import_module
_sqfn_wagtail_admin_migrations_0001_create_admin_access_permissions = _import_module("wagtail.admin.migrations.0001_create_admin_access_permissions")


class Migration(migrations.Migration):

    replaces = [('wagtailadmin', '0001_create_admin_access_permissions'), ('wagtailadmin', '0002_admin'), ('wagtailadmin', '0003_admin_managed'), ('wagtailadmin', '0004_editingsession'), ('wagtailadmin', '0005_editingsession_is_editing'), ('wagtailadmin', '0006_formstate')]

    initial = True

    dependencies = [
        ('contenttypes', '0002_remove_content_type_name'),
        ('wagtailcore', '0026_group_collection_permission'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(
            code=_sqfn_wagtail_admin_migrations_0001_create_admin_access_permissions.create_admin_access_permissions,
            reverse_code=_sqfn_wagtail_admin_migrations_0001_create_admin_access_permissions.remove_admin_access_permissions,
        ),
        migrations.CreateModel(
            name='Admin',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ],
            options={
                'permissions': [('access_admin', 'Can access Wagtail admin')],
                'default_permissions': [],
            },
        ),
        migrations.CreateModel(
            name='EditingSession',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('object_id', models.CharField(max_length=255)),
                ('last_seen_at', models.DateTimeField()),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='editing_sessions', to=settings.AUTH_USER_MODEL)),
                ('is_editing', models.BooleanField(default=False)),
            ],
            options={
                'indexes': [models.Index(fields=['content_type', 'object_id'], name='wagtailadmi_content_717955_idx')],
            },
        ),
        migrations.CreateModel(
            name='FormState',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('data', models.TextField()),
                ('object_id', models.CharField(max_length=255)),
                ('parent_object_id', models.CharField(max_length=255)),
                ('last_updated_at', models.DateTimeField()),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wagtail_form_states', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-last_updated_at'],
                'indexes': [models.Index(fields=['user', 'content_type', 'object_id', 'parent_object_id'], name='formstate_user_object')],
            },
        ),
    ]
