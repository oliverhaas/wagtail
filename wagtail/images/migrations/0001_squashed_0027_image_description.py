import django.db.models.deletion
import modelsearch.index
import taggit.managers
import wagtail.images.models
import wagtail.models.media
from django.conf import settings
from django.db import migrations, models


# Functions from the following migrations need manual copying.
# Move them and any dependencies into this file, then update the
# RunPython operations to refer to the local versions:
# wagtail.images.migrations.0001_squashed_0021
# wagtail.images.migrations.0023_add_choose_permissions

from importlib import import_module as _import_module
_sqfn_wagtail_images_migrations_0001_squashed_0021 = _import_module("wagtail.images.migrations.0001_squashed_0021")
_sqfn_wagtail_images_migrations_0023_add_choose_permissions = _import_module("wagtail.images.migrations.0023_add_choose_permissions")


class Migration(migrations.Migration):

    replaces = [('wagtailimages', '0001_squashed_0021'), ('wagtailimages', '0022_uploadedimage'), ('wagtailimages', '0023_add_choose_permissions'), ('wagtailimages', '0024_index_image_file_hash'), ('wagtailimages', '0025_alter_image_file_alter_rendition_file'), ('wagtailimages', '0026_delete_uploadedimage'), ('wagtailimages', '0027_image_description')]

    initial = True

    dependencies = [
        ('taggit', '0001_initial'),
        ('wagtailadmin', '0001_create_admin_access_permissions'),
        ('wagtailcore', '0002_initial_data'),
        ('wagtailcore', '0026_group_collection_permission'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Image',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='title')),
                ('file', models.ImageField(height_field='height', upload_to=wagtail.images.models.get_upload_to, verbose_name='file', width_field='width')),
                ('width', models.IntegerField(editable=False, verbose_name='width')),
                ('height', models.IntegerField(editable=False, verbose_name='height')),
                ('created_at', models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='created at')),
                ('focal_point_x', models.PositiveIntegerField(blank=True, null=True)),
                ('focal_point_y', models.PositiveIntegerField(blank=True, null=True)),
                ('focal_point_width', models.PositiveIntegerField(blank=True, null=True)),
                ('focal_point_height', models.PositiveIntegerField(blank=True, null=True)),
                ('tags', taggit.managers.TaggableManager(blank=True, help_text=None, through='taggit.TaggedItem', to='taggit.Tag', verbose_name='tags')),
                ('uploaded_by_user', models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL, verbose_name='uploaded by user')),
                ('file_size', models.PositiveIntegerField(editable=False, null=True)),
                ('collection', models.ForeignKey(default=wagtail.models.media.get_root_collection_id, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='wagtailcore.collection', verbose_name='collection')),
                ('file_hash', models.CharField(blank=True, editable=False, max_length=40)),
            ],
            options={
                'abstract': False,
                'verbose_name': 'image',
                'verbose_name_plural': 'images',
            },
            bases=(models.Model, modelsearch.index.Indexed),
        ),
        migrations.CreateModel(
            name='Rendition',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file', models.ImageField(height_field='height', upload_to=wagtail.images.models.get_rendition_upload_to, width_field='width')),
                ('width', models.IntegerField(editable=False)),
                ('height', models.IntegerField(editable=False)),
                ('focal_point_key', models.CharField(blank=True, default='', editable=False, max_length=16)),
                ('filter_spec', models.CharField(db_index=True, max_length=255)),
                ('image', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='renditions', to='wagtailimages.image')),
            ],
            options={
                'unique_together': {('image', 'filter_spec', 'focal_point_key')},
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_images_migrations_0001_squashed_0021.add_image_permissions_to_admin_groups,
            reverse_code=_sqfn_wagtail_images_migrations_0001_squashed_0021.remove_image_permissions,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_images_migrations_0001_squashed_0021.copy_image_permissions_to_collections,
            reverse_code=_sqfn_wagtail_images_migrations_0001_squashed_0021.remove_image_permissions_from_collections,
        ),
        migrations.CreateModel(
            name='UploadedImage',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file', models.ImageField(max_length=200, upload_to='uploaded_images')),
                ('uploaded_by_user', models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL, verbose_name='uploaded by user')),
            ],
        ),
        migrations.AlterModelOptions(
            name='image',
            options={'permissions': [('choose_image', 'Can choose image')], 'verbose_name': 'image', 'verbose_name_plural': 'images'},
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_images_migrations_0023_add_choose_permissions.add_choose_permission_to_admin_groups,
            reverse_code=_sqfn_wagtail_images_migrations_0023_add_choose_permissions.remove_choose_permission,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_images_migrations_0023_add_choose_permissions.copy_choose_permission_to_collections,
            reverse_code=_sqfn_wagtail_images_migrations_0023_add_choose_permissions.remove_choose_permission_from_collections,
        ),
        migrations.AlterField(
            model_name='image',
            name='file_hash',
            field=models.CharField(blank=True, db_index=True, editable=False, max_length=40),
        ),
        migrations.AlterField(
            model_name='image',
            name='file',
            field=wagtail.images.models.WagtailImageField(height_field='height', upload_to=wagtail.images.models.get_upload_to, verbose_name='file', width_field='width'),
        ),
        migrations.AlterField(
            model_name='rendition',
            name='file',
            field=wagtail.images.models.WagtailImageField(height_field='height', storage=wagtail.images.models.get_rendition_storage, upload_to=wagtail.images.models.get_rendition_upload_to, width_field='width'),
        ),
        migrations.DeleteModel(
            name='UploadedImage',
        ),
        migrations.AddField(
            model_name='image',
            name='description',
            field=models.CharField(blank=True, default='', max_length=255, verbose_name='description'),
        ),
    ]
