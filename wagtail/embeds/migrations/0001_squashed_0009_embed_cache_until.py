import django.db.migrations.operations.special
from django.db import migrations, models


# Functions from the following migrations need manual copying.
# Move them and any dependencies into this file, then update the
# RunPython operations to refer to the local versions:
# wagtail.embeds.migrations.0007_populate_hash

from importlib import import_module as _import_module
_sqfn_wagtail_embeds_migrations_0007_populate_hash = _import_module("wagtail.embeds.migrations.0007_populate_hash")


class Migration(migrations.Migration):

    replaces = [('wagtailembeds', '0001_initial'), ('wagtailembeds', '0002_add_verbose_names'), ('wagtailembeds', '0003_capitalizeverbose'), ('wagtailembeds', '0004_embed_verbose_name_plural'), ('wagtailembeds', '0005_specify_thumbnail_url_max_length'), ('wagtailembeds', '0006_add_embed_hash'), ('wagtailembeds', '0007_populate_hash'), ('wagtailembeds', '0008_allow_long_urls'), ('wagtailembeds', '0009_embed_cache_until')]

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Embed',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('url', models.URLField()),
                ('max_width', models.SmallIntegerField(blank=True, null=True)),
                ('type', models.CharField(choices=[('video', 'Video'), ('photo', 'Photo'), ('link', 'Link'), ('rich', 'Rich')], max_length=10)),
                ('html', models.TextField(blank=True)),
                ('title', models.TextField(blank=True)),
                ('author_name', models.TextField(blank=True)),
                ('provider_name', models.TextField(blank=True)),
                ('thumbnail_url', models.URLField(blank=True, max_length=255, null=True)),
                ('width', models.IntegerField(blank=True, null=True)),
                ('height', models.IntegerField(blank=True, null=True)),
                ('last_updated', models.DateTimeField(auto_now=True)),
                ('hash', models.CharField(blank=True, max_length=32)),
            ],
            options={
                'unique_together': {('url', 'max_width')},
                'verbose_name': 'embed',
                'verbose_name_plural': 'embeds',
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_embeds_migrations_0007_populate_hash.migrate_forwards,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='embed',
            name='hash',
            field=models.CharField(db_index=True, max_length=32, unique=True),
        ),
        migrations.AlterUniqueTogether(
            name='embed',
            unique_together=set(),
        ),
        migrations.AlterField(
            model_name='embed',
            name='url',
            field=models.TextField(),
        ),
        migrations.AlterField(
            model_name='embed',
            name='thumbnail_url',
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='embed',
            name='cache_until',
            field=models.DateTimeField(blank=True, db_index=True, null=True),
        ),
    ]
