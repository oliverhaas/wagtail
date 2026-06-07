import django.db.models.deletion
import modelsearch.index
import taggit.managers
import wagtail.models.media
from django.conf import settings
from django.db import migrations, models


# Functions from the following migrations need manual copying.
# Move them and any dependencies into this file, then update the
# RunPython operations to refer to the local versions:
# wagtail.documents.migrations.0002_initial_data
# wagtail.documents.migrations.0006_copy_document_permissions_to_collections
# wagtail.documents.migrations.0011_add_choose_permissions

from importlib import import_module as _import_module
_sqfn_wagtail_documents_migrations_0002_initial_data = _import_module("wagtail.documents.migrations.0002_initial_data")
_sqfn_wagtail_documents_migrations_0006_copy_document_permissions_to_collections = _import_module("wagtail.documents.migrations.0006_copy_document_permissions_to_collections")
_sqfn_wagtail_documents_migrations_0011_add_choose_permissions = _import_module("wagtail.documents.migrations.0011_add_choose_permissions")


class Migration(migrations.Migration):

    replaces = [('wagtaildocs', '0001_initial'), ('wagtaildocs', '0002_initial_data'), ('wagtaildocs', '0003_add_verbose_names'), ('wagtaildocs', '0004_capitalizeverbose'), ('wagtaildocs', '0005_document_collection'), ('wagtaildocs', '0006_copy_document_permissions_to_collections'), ('wagtaildocs', '0005_alter_uploaded_by_user_on_delete_action'), ('wagtaildocs', '0007_merge'), ('wagtaildocs', '0008_document_file_size'), ('wagtaildocs', '0009_document_verbose_name_plural'), ('wagtaildocs', '0010_document_file_hash'), ('wagtaildocs', '0011_add_choose_permissions'), ('wagtaildocs', '0012_uploadeddocument'), ('wagtaildocs', '0013_delete_uploadeddocument'), ('wagtaildocs', '0014_alter_document_file_size')]

    initial = True

    dependencies = [
        ('taggit', '0001_initial'),
        ('wagtailadmin', '0001_create_admin_access_permissions'),
        ('wagtailcore', '0002_initial_data'),
        ('wagtailcore', '0025_collection_initial_data'),
        ('wagtailcore', '0026_group_collection_permission'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Document',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='Title')),
                ('file', models.FileField(upload_to='documents', verbose_name='File')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('tags', taggit.managers.TaggableManager(blank=True, help_text=None, through='taggit.TaggedItem', to='taggit.Tag', verbose_name='Tags')),
                ('uploaded_by_user', models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            bases=(models.Model, modelsearch.index.Indexed),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_documents_migrations_0002_initial_data.add_document_permissions_to_admin_groups,
            reverse_code=_sqfn_wagtail_documents_migrations_0002_initial_data.remove_document_permissions,
        ),
        migrations.AlterModelOptions(
            name='document',
            options={'verbose_name': 'Document'},
        ),
        migrations.AlterField(
            model_name='document',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, verbose_name='Created at'),
        ),
        migrations.AlterField(
            model_name='document',
            name='uploaded_by_user',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL, verbose_name='Uploaded by user'),
        ),
        migrations.AlterModelOptions(
            name='document',
            options={'verbose_name': 'document'},
        ),
        migrations.AlterField(
            model_name='document',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, verbose_name='created at'),
        ),
        migrations.AlterField(
            model_name='document',
            name='file',
            field=models.FileField(upload_to='documents', verbose_name='file'),
        ),
        migrations.AlterField(
            model_name='document',
            name='tags',
            field=taggit.managers.TaggableManager(blank=True, help_text=None, through='taggit.TaggedItem', to='taggit.Tag', verbose_name='tags'),
        ),
        migrations.AlterField(
            model_name='document',
            name='title',
            field=models.CharField(max_length=255, verbose_name='title'),
        ),
        migrations.AlterField(
            model_name='document',
            name='uploaded_by_user',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL, verbose_name='uploaded by user'),
        ),
        migrations.AddField(
            model_name='document',
            name='collection',
            field=models.ForeignKey(default=wagtail.models.media.get_root_collection_id, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='wagtailcore.collection', verbose_name='collection'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_documents_migrations_0006_copy_document_permissions_to_collections.copy_document_permissions_to_collections,
            reverse_code=_sqfn_wagtail_documents_migrations_0006_copy_document_permissions_to_collections.remove_document_permissions_from_collections,
        ),
        migrations.AlterField(
            model_name='document',
            name='uploaded_by_user',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL, verbose_name='uploaded by user'),
        ),
        migrations.AddField(
            model_name='document',
            name='file_size',
            field=models.PositiveIntegerField(editable=False, null=True),
        ),
        migrations.AlterModelOptions(
            name='document',
            options={'verbose_name': 'document', 'verbose_name_plural': 'documents'},
        ),
        migrations.AddField(
            model_name='document',
            name='file_hash',
            field=models.CharField(blank=True, editable=False, max_length=40),
        ),
        migrations.AlterModelOptions(
            name='document',
            options={'permissions': [('choose_document', 'Can choose document')], 'verbose_name': 'document', 'verbose_name_plural': 'documents'},
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_documents_migrations_0011_add_choose_permissions.add_choose_permission_to_admin_groups,
            reverse_code=_sqfn_wagtail_documents_migrations_0011_add_choose_permissions.remove_choose_permission,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_documents_migrations_0011_add_choose_permissions.copy_choose_permission_to_collections,
            reverse_code=_sqfn_wagtail_documents_migrations_0011_add_choose_permissions.remove_choose_permission_from_collections,
        ),
        migrations.AlterField(
            model_name='document',
            name='file_size',
            field=models.PositiveBigIntegerField(editable=False, null=True),
        ),
    ]
