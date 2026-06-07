import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    replaces = [('wagtailredirects', '0001_initial'), ('wagtailredirects', '0002_add_verbose_names'), ('wagtailredirects', '0003_make_site_field_editable'), ('wagtailredirects', '0004_set_unique_on_path_and_site'), ('wagtailredirects', '0005_capitalizeverbose'), ('wagtailredirects', '0006_redirect_increase_max_length'), ('wagtailredirects', '0007_add_autocreate_fields'), ('wagtailredirects', '0008_add_verbose_name_plural')]

    initial = True

    dependencies = [
        ('contenttypes', '0002_remove_content_type_name'),
        ('wagtailcore', '0002_initial_data'),
    ]

    operations = [
        migrations.CreateModel(
            name='Redirect',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('old_path', models.CharField(db_index=True, max_length=255, verbose_name='redirect from')),
                ('is_permanent', models.BooleanField(default=True, help_text="Recommended. Permanent redirects ensure search engines forget the old page (the 'Redirect from') and index the new page instead.", verbose_name='permanent')),
                ('redirect_link', models.URLField(blank=True, max_length=255, verbose_name='redirect to any URL')),
                ('redirect_page', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='wagtailcore.page', verbose_name='redirect to a page')),
                ('site', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='redirects', to='wagtailcore.site', verbose_name='site')),
                ('automatically_created', models.BooleanField(default=False, editable=False, verbose_name='automatically created')),
                ('created_at', models.DateTimeField(auto_now_add=True, null=True, verbose_name='created at')),
                ('redirect_page_route_path', models.CharField(blank=True, help_text='Optionally specify a route on the target page to redirect to. Leave blank to redirect to the default page route.', max_length=255, verbose_name='target page route')),
            ],
            options={
                'verbose_name': 'redirect',
                'unique_together': {('old_path', 'site')},
                'verbose_name_plural': 'redirects',
            },
        ),
    ]
