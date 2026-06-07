import django.core.serializers.json
import django.db.migrations.operations.special
import django.db.models.deletion
import modelcluster.fields
import modelsearch.index
import uuid
import wagtail.models.content_types
import wagtail.models.i18n
from django.conf import settings
from django.db import migrations, models


# Functions from the following migrations need manual copying.
# Move them and any dependencies into this file, then update the
# RunPython operations to refer to the local versions:
# wagtail.migrations.0001_squashed_0016_change_page_url_path_to_text_field
# wagtail.migrations.0025_collection_initial_data
# wagtail.migrations.0027_fix_collection_path_collation
# wagtail.migrations.0036_populate_page_last_published_at
# wagtail.migrations.0040_page_draft_title
# wagtail.migrations.0045_assign_unlock_grouppagepermission
# wagtail.migrations.0048_add_default_workflows
# wagtail.migrations.0054_initial_locale
# wagtail.migrations.0059_apply_collection_ordering
# wagtail.migrations.0066_collection_management_permissions
# wagtail.migrations.0068_log_entry_empty_object
# wagtail.migrations.0070_rename_pagerevision_revision
# wagtail.migrations.0071_populate_revision_content_type
# wagtail.migrations.0075_populate_latest_revision_and_revision_object_str
# wagtail.migrations.0081_populate_workflowstate_content_type
# wagtail.migrations.0086_populate_grouppagepermission_permission
# wagtail.migrations.0088_fix_log_entry_json_timestamps
# wagtail.migrations.0089_log_entry_data_json_null_to_object

from importlib import import_module as _import_module
_sqfn_wagtail_migrations_0001_squashed_0016_change_page_url_path_to_text_field = _import_module("wagtail.migrations.0001_squashed_0016_change_page_url_path_to_text_field")
_sqfn_wagtail_migrations_0025_collection_initial_data = _import_module("wagtail.migrations.0025_collection_initial_data")
_sqfn_wagtail_migrations_0027_fix_collection_path_collation = _import_module("wagtail.migrations.0027_fix_collection_path_collation")
_sqfn_wagtail_migrations_0036_populate_page_last_published_at = _import_module("wagtail.migrations.0036_populate_page_last_published_at")
_sqfn_wagtail_migrations_0040_page_draft_title = _import_module("wagtail.migrations.0040_page_draft_title")
_sqfn_wagtail_migrations_0045_assign_unlock_grouppagepermission = _import_module("wagtail.migrations.0045_assign_unlock_grouppagepermission")
_sqfn_wagtail_migrations_0048_add_default_workflows = _import_module("wagtail.migrations.0048_add_default_workflows")
_sqfn_wagtail_migrations_0054_initial_locale = _import_module("wagtail.migrations.0054_initial_locale")
_sqfn_wagtail_migrations_0059_apply_collection_ordering = _import_module("wagtail.migrations.0059_apply_collection_ordering")
_sqfn_wagtail_migrations_0066_collection_management_permissions = _import_module("wagtail.migrations.0066_collection_management_permissions")
_sqfn_wagtail_migrations_0068_log_entry_empty_object = _import_module("wagtail.migrations.0068_log_entry_empty_object")
_sqfn_wagtail_migrations_0070_rename_pagerevision_revision = _import_module("wagtail.migrations.0070_rename_pagerevision_revision")
_sqfn_wagtail_migrations_0071_populate_revision_content_type = _import_module("wagtail.migrations.0071_populate_revision_content_type")
_sqfn_wagtail_migrations_0075_populate_latest_revision_and_revision_object_str = _import_module("wagtail.migrations.0075_populate_latest_revision_and_revision_object_str")
_sqfn_wagtail_migrations_0081_populate_workflowstate_content_type = _import_module("wagtail.migrations.0081_populate_workflowstate_content_type")
_sqfn_wagtail_migrations_0086_populate_grouppagepermission_permission = _import_module("wagtail.migrations.0086_populate_grouppagepermission_permission")
_sqfn_wagtail_migrations_0088_fix_log_entry_json_timestamps = _import_module("wagtail.migrations.0088_fix_log_entry_json_timestamps")
_sqfn_wagtail_migrations_0089_log_entry_data_json_null_to_object = _import_module("wagtail.migrations.0089_log_entry_data_json_null_to_object")


class Migration(migrations.Migration):

    replaces = [('wagtailcore', '0001_squashed_0016_change_page_url_path_to_text_field'), ('wagtailcore', '0017_change_edit_page_permission_description'), ('wagtailcore', '0018_pagerevision_submitted_for_moderation_index'), ('wagtailcore', '0019_verbose_names_cleanup'), ('wagtailcore', '0020_add_index_on_page_first_published_at'), ('wagtailcore', '0021_capitalizeverbose'), ('wagtailcore', '0022_add_site_name'), ('wagtailcore', '0023_alter_page_revision_on_delete_behaviour'), ('wagtailcore', '0024_collection'), ('wagtailcore', '0025_collection_initial_data'), ('wagtailcore', '0026_group_collection_permission'), ('wagtailcore', '0027_fix_collection_path_collation'), ('wagtailcore', '0024_alter_page_content_type_on_delete_behaviour'), ('wagtailcore', '0028_merge'), ('wagtailcore', '0029_unicode_slugfield_dj19'), ('wagtailcore', '0030_index_on_pagerevision_created_at'), ('wagtailcore', '0031_add_page_view_restriction_types'), ('wagtailcore', '0032_add_bulk_delete_page_permission'), ('wagtailcore', '0033_remove_golive_expiry_help_text'), ('wagtailcore', '0034_page_live_revision'), ('wagtailcore', '0035_page_last_published_at'), ('wagtailcore', '0036_populate_page_last_published_at'), ('wagtailcore', '0037_set_page_owner_editable'), ('wagtailcore', '0038_make_first_published_at_editable'), ('wagtailcore', '0039_collectionviewrestriction'), ('wagtailcore', '0040_page_draft_title'), ('wagtailcore', '0041_group_collection_permissions_verbose_name_plural'), ('wagtailcore', '0042_index_on_pagerevision_approved_go_live_at'), ('wagtailcore', '0043_lock_fields'), ('wagtailcore', '0044_add_unlock_grouppagepermission'), ('wagtailcore', '0045_assign_unlock_grouppagepermission'), ('wagtailcore', '0046_site_name_remove_null'), ('wagtailcore', '0047_add_workflow_models'), ('wagtailcore', '0048_add_default_workflows'), ('wagtailcore', '0049_taskstate_finished_by'), ('wagtailcore', '0050_workflow_rejected_to_needs_changes'), ('wagtailcore', '0051_taskstate_comment'), ('wagtailcore', '0052_pagelogentry'), ('wagtailcore', '0053_locale_model'), ('wagtailcore', '0054_initial_locale'), ('wagtailcore', '0055_page_locale_fields'), ('wagtailcore', '0056_page_locale_fields_populate'), ('wagtailcore', '0057_page_locale_fields_notnull'), ('wagtailcore', '0058_page_alias_of'), ('wagtailcore', '0059_apply_collection_ordering'), ('wagtailcore', '0060_fix_workflow_unique_constraint'), ('wagtailcore', '0061_change_promote_tab_helpt_text_and_verbose_names'), ('wagtailcore', '0062_comment_models_and_pagesubscription'), ('wagtailcore', '0063_modellogentry'), ('wagtailcore', '0064_log_timestamp_indexes'), ('wagtailcore', '0065_log_entry_uuid'), ('wagtailcore', '0066_collection_management_permissions'), ('wagtailcore', '0067_alter_pagerevision_content_json'), ('wagtailcore', '0068_log_entry_empty_object'), ('wagtailcore', '0069_log_entry_jsonfield'), ('wagtailcore', '0070_rename_pagerevision_revision'), ('wagtailcore', '0071_populate_revision_content_type'), ('wagtailcore', '0072_alter_revision_content_type_notnull'), ('wagtailcore', '0073_page_latest_revision'), ('wagtailcore', '0074_revision_object_str'), ('wagtailcore', '0075_populate_latest_revision_and_revision_object_str'), ('wagtailcore', '0076_modellogentry_revision'), ('wagtailcore', '0077_alter_revision_user'), ('wagtailcore', '0078_referenceindex'), ('wagtailcore', '0079_rename_taskstate_page_revision'), ('wagtailcore', '0080_generic_workflowstate'), ('wagtailcore', '0081_populate_workflowstate_content_type'), ('wagtailcore', '0082_alter_workflowstate_content_type_notnull'), ('wagtailcore', '0083_workflowcontenttype'), ('wagtailcore', '0084_add_default_page_permissions'), ('wagtailcore', '0085_add_grouppagepermission_permission'), ('wagtailcore', '0086_populate_grouppagepermission_permission'), ('wagtailcore', '0087_alter_grouppagepermission_unique_together_and_more'), ('wagtailcore', '0088_fix_log_entry_json_timestamps'), ('wagtailcore', '0089_log_entry_data_json_null_to_object'), ('wagtailcore', '0090_remove_grouppagepermission_permission_type'), ('wagtailcore', '0091_remove_revision_submitted_for_moderation'), ('wagtailcore', '0092_alter_collectionviewrestriction_password_and_more'), ('wagtailcore', '0093_uploadedfile'), ('wagtailcore', '0094_alter_page_locale'), ('wagtailcore', '0095_groupsitepermission'), ('wagtailcore', '0096_referenceindex_referenceindex_source_object_and_more'), ('wagtailcore', '0097_baselogentry_uuid_action_timestamp_indexes')]

    initial = True

    dependencies = [
        ('auth', '0001_initial'),
        ('auth', '0011_update_proxy_permissions'),
        ('auth', '0012_alter_user_first_name_max_length'),
        ('contenttypes', '0001_initial'),
        ('contenttypes', '0002_remove_content_type_name'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Page',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('path', models.CharField(max_length=255, unique=True)),
                ('depth', models.PositiveIntegerField()),
                ('numchild', models.PositiveIntegerField(default=0)),
                ('title', models.CharField(help_text="The page title as you'd like it to be seen by the public", max_length=255, verbose_name='Title')),
                ('slug', models.SlugField(help_text='The name of the page as it will appear in URLs e.g http://domain.com/blog/[my-slug]/', max_length=255, verbose_name='Slug')),
                ('live', models.BooleanField(default=True, editable=False, verbose_name='Live')),
                ('has_unpublished_changes', models.BooleanField(default=False, editable=False, verbose_name='Has unpublished changes')),
                ('url_path', models.TextField(blank=True, editable=False, verbose_name='URL path')),
                ('seo_title', models.CharField(blank=True, help_text="Optional. 'Search Engine Friendly' title. This will appear at the top of the browser window.", max_length=255, verbose_name='Page title')),
                ('show_in_menus', models.BooleanField(default=False, help_text='Whether a link to this page will appear in automatically generated menus', verbose_name='Show in menus')),
                ('search_description', models.TextField(blank=True, verbose_name='Search description')),
                ('go_live_at', models.DateTimeField(blank=True, help_text='Please add a date-time in the form YYYY-MM-DD hh:mm.', null=True, verbose_name='Go live date/time')),
                ('expire_at', models.DateTimeField(blank=True, help_text='Please add a date-time in the form YYYY-MM-DD hh:mm.', null=True, verbose_name='Expiry date/time')),
                ('expired', models.BooleanField(default=False, editable=False, verbose_name='Expired')),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pages', to='contenttypes.contenttype', verbose_name='Content type')),
                ('owner', models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='owned_pages', to=settings.AUTH_USER_MODEL, verbose_name='Owner')),
                ('locked', models.BooleanField(default=False, editable=False, verbose_name='Locked')),
                ('latest_revision_created_at', models.DateTimeField(editable=False, null=True, verbose_name='Latest revision created at')),
                ('first_published_at', models.DateTimeField(editable=False, null=True, verbose_name='First published at')),
            ],
            options={
                'abstract': False,
            },
            bases=(modelsearch.index.Indexed, models.Model),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0001_squashed_0016_change_page_url_path_to_text_field.set_page_path_collation,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.CreateModel(
            name='GroupPagePermission',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('permission_type', models.CharField(choices=[('add', 'Add/edit pages you own'), ('edit', 'Add/edit any page'), ('publish', 'Publish any page'), ('lock', 'Lock/unlock any page')], max_length=20, verbose_name='Permission type')),
                ('group', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='page_permissions', to='auth.group', verbose_name='Group')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='group_permissions', to='wagtailcore.page', verbose_name='Page')),
            ],
            options={
                'unique_together': {('group', 'page', 'permission_type')},
                'verbose_name': 'Group Page Permission',
            },
        ),
        migrations.CreateModel(
            name='PageRevision',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('submitted_for_moderation', models.BooleanField(default=False, verbose_name='Submitted for moderation')),
                ('created_at', models.DateTimeField(verbose_name='Created at')),
                ('content_json', models.TextField(verbose_name='Content JSON')),
                ('approved_go_live_at', models.DateTimeField(blank=True, null=True, verbose_name='Approved go live at')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='revisions', to='wagtailcore.page', verbose_name='Page')),
                ('user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL, verbose_name='User')),
            ],
            options={
                'verbose_name': 'Page Revision',
            },
        ),
        migrations.CreateModel(
            name='PageViewRestriction',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('password', models.CharField(max_length=255, verbose_name='Password')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='view_restrictions', to='wagtailcore.page', verbose_name='Page')),
            ],
            options={
                'verbose_name': 'Page View Restriction',
            },
        ),
        migrations.CreateModel(
            name='Site',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('hostname', models.CharField(db_index=True, max_length=255, verbose_name='Hostname')),
                ('port', models.IntegerField(default=80, help_text='Set this to something other than 80 if you need a specific port number to appear in URLs (e.g. development on port 8000). Does not affect request handling (so port forwarding still works).', verbose_name='Port')),
                ('is_default_site', models.BooleanField(default=False, help_text='If true, this site will handle requests for all other hostnames that do not have a site entry of their own', verbose_name='Is default site')),
                ('root_page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sites_rooted_here', to='wagtailcore.page', verbose_name='Root page')),
            ],
            options={
                'unique_together': {('hostname', 'port')},
                'verbose_name': 'Site',
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0001_squashed_0016_change_page_url_path_to_text_field.initial_data,
            reverse_code=_sqfn_wagtail_migrations_0001_squashed_0016_change_page_url_path_to_text_field.remove_initial_data,
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission_type',
            field=models.CharField(choices=[('add', 'Add/edit pages you own'), ('edit', 'Edit any page'), ('publish', 'Publish any page'), ('lock', 'Lock/unlock any page')], max_length=20, verbose_name='Permission type'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='submitted_for_moderation',
            field=models.BooleanField(db_index=True, default=False, verbose_name='Submitted for moderation'),
        ),
        migrations.AlterModelOptions(
            name='grouppagepermission',
            options={'verbose_name': 'group page permission', 'verbose_name_plural': 'group page permissions'},
        ),
        migrations.AlterModelOptions(
            name='page',
            options={'verbose_name': 'page', 'verbose_name_plural': 'pages'},
        ),
        migrations.AlterModelOptions(
            name='pagerevision',
            options={'verbose_name': 'page revision', 'verbose_name_plural': 'page revisions'},
        ),
        migrations.AlterModelOptions(
            name='pageviewrestriction',
            options={'verbose_name': 'page view restriction', 'verbose_name_plural': 'page view restrictions'},
        ),
        migrations.AlterModelOptions(
            name='site',
            options={'verbose_name': 'site', 'verbose_name_plural': 'sites'},
        ),
        migrations.AlterField(
            model_name='page',
            name='first_published_at',
            field=models.DateTimeField(db_index=True, editable=False, null=True, verbose_name='first published at'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='group',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='page_permissions', to='auth.group', verbose_name='group'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='page',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='group_permissions', to='wagtailcore.page', verbose_name='page'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission_type',
            field=models.CharField(choices=[('add', 'Add/edit pages you own'), ('edit', 'Edit any page'), ('publish', 'Publish any page'), ('lock', 'Lock/unlock any page')], max_length=20, verbose_name='permission type'),
        ),
        migrations.AlterField(
            model_name='page',
            name='content_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='pages', to='contenttypes.contenttype', verbose_name='content type'),
        ),
        migrations.AlterField(
            model_name='page',
            name='expire_at',
            field=models.DateTimeField(blank=True, help_text='Please add a date-time in the form YYYY-MM-DD hh:mm.', null=True, verbose_name='expiry date/time'),
        ),
        migrations.AlterField(
            model_name='page',
            name='expired',
            field=models.BooleanField(default=False, editable=False, verbose_name='expired'),
        ),
        migrations.AlterField(
            model_name='page',
            name='go_live_at',
            field=models.DateTimeField(blank=True, help_text='Please add a date-time in the form YYYY-MM-DD hh:mm.', null=True, verbose_name='go live date/time'),
        ),
        migrations.AlterField(
            model_name='page',
            name='has_unpublished_changes',
            field=models.BooleanField(default=False, editable=False, verbose_name='has unpublished changes'),
        ),
        migrations.AlterField(
            model_name='page',
            name='latest_revision_created_at',
            field=models.DateTimeField(editable=False, null=True, verbose_name='latest revision created at'),
        ),
        migrations.AlterField(
            model_name='page',
            name='live',
            field=models.BooleanField(default=True, editable=False, verbose_name='live'),
        ),
        migrations.AlterField(
            model_name='page',
            name='locked',
            field=models.BooleanField(default=False, editable=False, verbose_name='locked'),
        ),
        migrations.AlterField(
            model_name='page',
            name='owner',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='owned_pages', to=settings.AUTH_USER_MODEL, verbose_name='owner'),
        ),
        migrations.AlterField(
            model_name='page',
            name='search_description',
            field=models.TextField(blank=True, verbose_name='search description'),
        ),
        migrations.AlterField(
            model_name='page',
            name='seo_title',
            field=models.CharField(blank=True, help_text="Optional. 'Search Engine Friendly' title. This will appear at the top of the browser window.", max_length=255, verbose_name='page title'),
        ),
        migrations.AlterField(
            model_name='page',
            name='show_in_menus',
            field=models.BooleanField(default=False, help_text='Whether a link to this page will appear in automatically generated menus', verbose_name='show in menus'),
        ),
        migrations.AlterField(
            model_name='page',
            name='slug',
            field=models.SlugField(help_text='The name of the page as it will appear in URLs e.g http://domain.com/blog/[my-slug]/', max_length=255, verbose_name='slug'),
        ),
        migrations.AlterField(
            model_name='page',
            name='title',
            field=models.CharField(help_text="The page title as you'd like it to be seen by the public", max_length=255, verbose_name='title'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='approved_go_live_at',
            field=models.DateTimeField(blank=True, null=True, verbose_name='approved go live at'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='content_json',
            field=models.TextField(verbose_name='content JSON'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='created_at',
            field=models.DateTimeField(verbose_name='created at'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='page',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='revisions', to='wagtailcore.page', verbose_name='page'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='submitted_for_moderation',
            field=models.BooleanField(db_index=True, default=False, verbose_name='submitted for moderation'),
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='page',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='view_restrictions', to='wagtailcore.page', verbose_name='page'),
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='password',
            field=models.CharField(max_length=255, verbose_name='password'),
        ),
        migrations.AlterField(
            model_name='site',
            name='hostname',
            field=models.CharField(db_index=True, max_length=255, verbose_name='hostname'),
        ),
        migrations.AlterField(
            model_name='site',
            name='is_default_site',
            field=models.BooleanField(default=False, help_text='If true, this site will handle requests for all other hostnames that do not have a site entry of their own', verbose_name='is default site'),
        ),
        migrations.AlterField(
            model_name='site',
            name='port',
            field=models.IntegerField(default=80, help_text='Set this to something other than 80 if you need a specific port number to appear in URLs (e.g. development on port 8000). Does not affect request handling (so port forwarding still works).', verbose_name='port'),
        ),
        migrations.AlterField(
            model_name='site',
            name='root_page',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='sites_rooted_here', to='wagtailcore.page', verbose_name='root page'),
        ),
        migrations.AddField(
            model_name='site',
            name='site_name',
            field=models.CharField(blank=True, help_text='Human-readable name for the site.', max_length=255, null=True, verbose_name='site name'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL, verbose_name='user'),
        ),
        migrations.CreateModel(
            name='Collection',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('path', models.CharField(max_length=255, unique=True)),
                ('depth', models.PositiveIntegerField()),
                ('numchild', models.PositiveIntegerField(default=0)),
                ('name', models.CharField(max_length=255, verbose_name='name')),
            ],
            options={
                'verbose_name': 'collection',
                'verbose_name_plural': 'collections',
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0025_collection_initial_data.initial_data,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.CreateModel(
            name='GroupCollectionPermission',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('collection', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='group_permissions', to='wagtailcore.collection', verbose_name='collection')),
                ('group', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='collection_permissions', to='auth.group', verbose_name='group')),
                ('permission', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='auth.permission', verbose_name='permission')),
            ],
            options={
                'verbose_name': 'group collection permission',
                'unique_together': {('group', 'collection', 'permission')},
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0027_fix_collection_path_collation.set_collection_path_collation,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='page',
            name='content_type',
            field=models.ForeignKey(on_delete=models.SET(wagtail.models.content_types.get_default_page_content_type), related_name='pages', to='contenttypes.contenttype', verbose_name='content type'),
        ),
        migrations.AlterField(
            model_name='page',
            name='slug',
            field=models.SlugField(allow_unicode=True, help_text='The name of the page as it will appear in URLs e.g http://domain.com/blog/[my-slug]/', max_length=255, verbose_name='slug'),
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='created_at',
            field=models.DateTimeField(db_index=True, verbose_name='created at'),
        ),
        migrations.AddField(
            model_name='pageviewrestriction',
            name='groups',
            field=models.ManyToManyField(blank=True, to='auth.group'),
        ),
        migrations.AddField(
            model_name='pageviewrestriction',
            name='restriction_type',
            field=models.CharField(choices=[('none', 'Public'), ('login', 'Private, accessible to logged-in users'), ('password', 'Private, accessible with the following password'), ('groups', 'Private, accessible to users in specific groups')], default='password', max_length=20),
            preserve_default=False,
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='password',
            field=models.CharField(blank=True, max_length=255, verbose_name='password'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission_type',
            field=models.CharField(choices=[('add', 'Add/edit pages you own'), ('edit', 'Edit any page'), ('publish', 'Publish any page'), ('bulk_delete', 'Delete pages with children'), ('lock', 'Lock/unlock any page')], max_length=20, verbose_name='permission type'),
        ),
        migrations.AlterField(
            model_name='page',
            name='expire_at',
            field=models.DateTimeField(blank=True, null=True, verbose_name='expiry date/time'),
        ),
        migrations.AlterField(
            model_name='page',
            name='go_live_at',
            field=models.DateTimeField(blank=True, null=True, verbose_name='go live date/time'),
        ),
        migrations.AddField(
            model_name='page',
            name='live_revision',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='wagtailcore.pagerevision', verbose_name='live revision'),
        ),
        migrations.AddField(
            model_name='page',
            name='last_published_at',
            field=models.DateTimeField(editable=False, null=True, verbose_name='last published at'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0036_populate_page_last_published_at.forwards_func,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='page',
            name='owner',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='owned_pages', to=settings.AUTH_USER_MODEL, verbose_name='owner'),
        ),
        migrations.AlterField(
            model_name='page',
            name='first_published_at',
            field=models.DateTimeField(blank=True, db_index=True, null=True, verbose_name='first published at'),
        ),
        migrations.CreateModel(
            name='CollectionViewRestriction',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('restriction_type', models.CharField(choices=[('none', 'Public'), ('login', 'Private, accessible to logged-in users'), ('password', 'Private, accessible with the following password'), ('groups', 'Private, accessible to users in specific groups')], max_length=20)),
                ('password', models.CharField(blank=True, max_length=255, verbose_name='password')),
                ('collection', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='view_restrictions', to='wagtailcore.collection', verbose_name='collection')),
                ('groups', models.ManyToManyField(blank=True, to='auth.group', verbose_name='groups')),
            ],
            options={
                'verbose_name': 'collection view restriction',
                'verbose_name_plural': 'collection view restrictions',
            },
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='groups',
            field=models.ManyToManyField(blank=True, to='auth.group', verbose_name='groups'),
        ),
        migrations.AddField(
            model_name='page',
            name='draft_title',
            field=models.CharField(default='', editable=False, max_length=255),
            preserve_default=False,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0040_page_draft_title.draft_title,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AlterModelOptions(
            name='groupcollectionpermission',
            options={'verbose_name': 'group collection permission', 'verbose_name_plural': 'group collection permissions'},
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='approved_go_live_at',
            field=models.DateTimeField(blank=True, db_index=True, null=True, verbose_name='approved go live at'),
        ),
        migrations.AddField(
            model_name='page',
            name='locked_at',
            field=models.DateTimeField(editable=False, null=True, verbose_name='locked at'),
        ),
        migrations.AddField(
            model_name='page',
            name='locked_by',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='locked_%(class)ss', to=settings.AUTH_USER_MODEL, verbose_name='locked by'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission_type',
            field=models.CharField(choices=[('add', 'Add/edit pages you own'), ('edit', 'Edit any page'), ('publish', 'Publish any page'), ('bulk_delete', 'Delete pages with children'), ('lock', "Lock/unlock pages you've locked"), ('unlock', 'Unlock any page')], max_length=20, verbose_name='permission type'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0045_assign_unlock_grouppagepermission.assign_unlock_grouppagepermission,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='site',
            name='site_name',
            field=models.CharField(blank=True, default='', help_text='Human-readable name for the site.', max_length=255, verbose_name='site name'),
            preserve_default=False,
        ),
        migrations.CreateModel(
            name='Task',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255, verbose_name='name')),
                ('active', models.BooleanField(default=True, help_text='Active tasks can be added to workflows. Deactivating a task does not remove it from existing workflows.', verbose_name='active')),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wagtail_tasks', to='contenttypes.contenttype', verbose_name='content type')),
            ],
            options={
                'verbose_name': 'task',
                'verbose_name_plural': 'tasks',
            },
        ),
        migrations.CreateModel(
            name='TaskState',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('status', models.CharField(choices=[('in_progress', 'In progress'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('skipped', 'Skipped'), ('cancelled', 'Cancelled')], default='in_progress', max_length=50, verbose_name='status')),
                ('started_at', models.DateTimeField(auto_now_add=True, verbose_name='started at')),
                ('finished_at', models.DateTimeField(blank=True, null=True, verbose_name='finished at')),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wagtail_task_states', to='contenttypes.contenttype', verbose_name='content type')),
                ('page_revision', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='task_states', to='wagtailcore.pagerevision', verbose_name='revision')),
                ('task', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='task_states', to='wagtailcore.task', verbose_name='task')),
            ],
            options={
                'verbose_name': 'Task state',
                'verbose_name_plural': 'Task states',
            },
        ),
        migrations.CreateModel(
            name='Workflow',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255, verbose_name='name')),
                ('active', models.BooleanField(default=True, help_text='Active workflows can be added to pages/snippets. Deactivating a workflow does not remove it from existing pages/snippets.', verbose_name='active')),
            ],
            options={
                'verbose_name': 'workflow',
                'verbose_name_plural': 'workflows',
            },
        ),
        migrations.CreateModel(
            name='GroupApprovalTask',
            fields=[
                ('task_ptr', models.OneToOneField(auto_created=True, on_delete=django.db.models.deletion.CASCADE, parent_link=True, primary_key=True, serialize=False, to='wagtailcore.task')),
            ],
            options={
                'verbose_name': 'Group approval task',
                'verbose_name_plural': 'Group approval tasks',
            },
            bases=('wagtailcore.task',),
        ),
        migrations.CreateModel(
            name='WorkflowState',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('status', models.CharField(choices=[('in_progress', 'In progress'), ('approved', 'Approved'), ('rejected', 'Rejected'), ('cancelled', 'Cancelled')], default='in_progress', max_length=50, verbose_name='status')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='created at')),
                ('current_task_state', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='wagtailcore.taskstate', verbose_name='current task state')),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workflow_states', to='wagtailcore.page', verbose_name='page')),
                ('requested_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='requested_workflows', to=settings.AUTH_USER_MODEL, verbose_name='requested by')),
                ('workflow', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workflow_states', to='wagtailcore.workflow', verbose_name='workflow')),
            ],
            options={
                'verbose_name': 'Workflow state',
                'verbose_name_plural': 'Workflow states',
            },
        ),
        migrations.CreateModel(
            name='WorkflowPage',
            fields=[
                ('page', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, primary_key=True, serialize=False, to='wagtailcore.page', verbose_name='page')),
                ('workflow', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workflow_pages', to='wagtailcore.workflow', verbose_name='workflow')),
            ],
            options={
                'verbose_name': 'workflow page',
                'verbose_name_plural': 'workflow pages',
            },
        ),
        migrations.AddField(
            model_name='taskstate',
            name='workflow_state',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='task_states', to='wagtailcore.workflowstate', verbose_name='workflow state'),
        ),
        migrations.CreateModel(
            name='WorkflowTask',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('sort_order', models.IntegerField(blank=True, editable=False, null=True)),
                ('task', models.ForeignKey(limit_choices_to={'active': True}, on_delete=django.db.models.deletion.CASCADE, related_name='workflow_tasks', to='wagtailcore.task', verbose_name='task')),
                ('workflow', modelcluster.fields.ParentalKey(on_delete=django.db.models.deletion.CASCADE, related_name='workflow_tasks', to='wagtailcore.workflow', verbose_name='workflow_tasks')),
            ],
            options={
                'verbose_name': 'workflow task order',
                'verbose_name_plural': 'workflow task orders',
                'ordering': ['sort_order'],
                'abstract': False,
                'unique_together': {('workflow', 'task')},
            },
        ),
        migrations.AddConstraint(
            model_name='workflowstate',
            constraint=models.UniqueConstraint(condition=models.Q(('status', 'in_progress')), fields=('page',), name='unique_in_progress_workflow'),
        ),
        migrations.AddField(
            model_name='groupapprovaltask',
            name='groups',
            field=models.ManyToManyField(help_text='Pages/snippets at this step in a workflow will be moderated or approved by these groups of users', to='auth.group', verbose_name='groups'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0048_add_default_workflows.create_default_workflows,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AddField(
            model_name='taskstate',
            name='finished_by',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='finished_task_states', to=settings.AUTH_USER_MODEL, verbose_name='finished by'),
        ),
        migrations.RemoveConstraint(
            model_name='workflowstate',
            name='unique_in_progress_workflow',
        ),
        migrations.AlterField(
            model_name='workflowstate',
            name='status',
            field=models.CharField(choices=[('in_progress', 'In progress'), ('approved', 'Approved'), ('needs_changes', 'Needs changes'), ('cancelled', 'Cancelled')], default='in_progress', max_length=50, verbose_name='status'),
        ),
        migrations.AddConstraint(
            model_name='workflowstate',
            constraint=models.UniqueConstraint(condition=models.Q(('status__in', ('in_progress', 'needs_changes'))), fields=('page',), name='unique_in_progress_workflow'),
        ),
        migrations.AddField(
            model_name='taskstate',
            name='comment',
            field=models.TextField(blank=True),
        ),
        migrations.CreateModel(
            name='PageLogEntry',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('label', models.TextField()),
                ('action', models.CharField(blank=True, db_index=True, max_length=255)),
                ('data_json', models.TextField(blank=True)),
                ('timestamp', models.DateTimeField(verbose_name='timestamp (UTC)')),
                ('content_changed', models.BooleanField(db_index=True, default=False)),
                ('deleted', models.BooleanField(default=False)),
                ('content_type', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='contenttypes.contenttype', verbose_name='content type')),
                ('page', models.ForeignKey(db_constraint=False, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to='wagtailcore.page')),
                ('revision', models.ForeignKey(blank=True, db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to='wagtailcore.pagerevision')),
                ('user', models.ForeignKey(blank=True, db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'page log entry',
                'verbose_name_plural': 'page log entries',
                'ordering': ['-timestamp', '-id'],
            },
        ),
        migrations.CreateModel(
            name='Locale',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('language_code', models.CharField(max_length=100, unique=True)),
            ],
            options={
                'ordering': ['language_code'],
            },
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0054_initial_locale.initial_locale,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AddField(
            model_name='page',
            name='translation_key',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.AddField(
            model_name='page',
            name='locale',
            field=models.ForeignKey(editable=False, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='+', to='wagtailcore.locale'),
        ),
        migrations.AlterUniqueTogether(
            name='page',
            unique_together={('translation_key', 'locale')},
        ),
        wagtail.models.i18n.BootstrapTranslatableModel(
            "wagtailcore.Page",
        ),
        migrations.AlterField(
            model_name='page',
            name='locale',
            field=models.ForeignKey(editable=False, on_delete=django.db.models.deletion.PROTECT, related_name='+', to='wagtailcore.locale'),
        ),
        migrations.AlterField(
            model_name='page',
            name='translation_key',
            field=models.UUIDField(default=uuid.uuid4, editable=False),
        ),
        migrations.AddField(
            model_name='page',
            name='alias_of',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='aliases', to='wagtailcore.page'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0059_apply_collection_ordering.apply_collection_ordering,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.RemoveConstraint(
            model_name='workflowstate',
            name='unique_in_progress_workflow',
        ),
        migrations.AddConstraint(
            model_name='workflowstate',
            constraint=models.UniqueConstraint(condition=models.Q(('status__in', ('in_progress', 'needs_changes'))), fields=('page',), name='unique_in_progress_workflow'),
        ),
        migrations.AlterField(
            model_name='page',
            name='search_description',
            field=models.TextField(blank=True, help_text='The descriptive text displayed underneath a headline in search engine results.', verbose_name='meta description'),
        ),
        migrations.AlterField(
            model_name='page',
            name='seo_title',
            field=models.CharField(blank=True, help_text='The name of the page displayed on search engine results as the clickable headline.', max_length=255, verbose_name='title tag'),
        ),
        migrations.CreateModel(
            name='Comment',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('text', models.TextField()),
                ('contentpath', models.TextField()),
                ('position', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('resolved_at', models.DateTimeField(blank=True, null=True)),
                ('page', modelcluster.fields.ParentalKey(on_delete=django.db.models.deletion.CASCADE, related_name='wagtail_admin_comments', to='wagtailcore.page')),
                ('resolved_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='comments_resolved', to=settings.AUTH_USER_MODEL)),
                ('revision_created', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='created_comments', to='wagtailcore.pagerevision')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='wagtail_admin_comments', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'comment',
                'verbose_name_plural': 'comments',
            },
        ),
        migrations.CreateModel(
            name='CommentReply',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('text', models.TextField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('comment', modelcluster.fields.ParentalKey(on_delete=django.db.models.deletion.CASCADE, related_name='replies', to='wagtailcore.comment')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='comment_replies', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'comment reply',
                'verbose_name_plural': 'comment replies',
            },
        ),
        migrations.CreateModel(
            name='PageSubscription',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('comment_notifications', models.BooleanField()),
                ('page', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='subscribers', to='wagtailcore.page')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='page_subscriptions', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'unique_together': {('page', 'user')},
            },
        ),
        migrations.AlterField(
            model_name='pagelogentry',
            name='timestamp',
            field=models.DateTimeField(db_index=True, verbose_name='timestamp (UTC)'),
        ),
        migrations.CreateModel(
            name='ModelLogEntry',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('label', models.TextField()),
                ('action', models.CharField(blank=True, db_index=True, max_length=255)),
                ('data_json', models.TextField(blank=True)),
                ('timestamp', models.DateTimeField(db_index=True, verbose_name='timestamp (UTC)')),
                ('content_changed', models.BooleanField(db_index=True, default=False)),
                ('deleted', models.BooleanField(default=False)),
                ('object_id', models.CharField(db_index=True, max_length=255)),
                ('content_type', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='contenttypes.contenttype', verbose_name='content type')),
                ('user', models.ForeignKey(blank=True, db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to=settings.AUTH_USER_MODEL)),
                ('uuid', models.UUIDField(blank=True, editable=False, help_text='Log entries that happened as part of the same user action are assigned the same UUID', null=True)),
            ],
            options={
                'verbose_name': 'model log entry',
                'verbose_name_plural': 'model log entries',
                'ordering': ['-timestamp', '-id'],
            },
        ),
        migrations.AddField(
            model_name='pagelogentry',
            name='uuid',
            field=models.UUIDField(blank=True, editable=False, help_text='Log entries that happened as part of the same user action are assigned the same UUID', null=True),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0066_collection_management_permissions.grant_instance_level_collection_management_permissions,
            reverse_code=_sqfn_wagtail_migrations_0066_collection_management_permissions.revert_to_model_level_collection_management_permissions,
        ),
        migrations.RenameField(
            model_name='pagerevision',
            old_name='content_json',
            new_name='content',
        ),
        migrations.AlterField(
            model_name='pagerevision',
            name='content',
            field=models.JSONField(encoder=django.core.serializers.json.DjangoJSONEncoder, verbose_name='content JSON'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0068_log_entry_empty_object.replace_empty_string_with_empty_object,
            reverse_code=_sqfn_wagtail_migrations_0068_log_entry_empty_object.revert_empty_object_to_empty_string,
        ),
        migrations.RenameField(
            model_name='modellogentry',
            old_name='data_json',
            new_name='data',
        ),
        migrations.AlterField(
            model_name='modellogentry',
            name='data',
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.RenameField(
            model_name='pagelogentry',
            old_name='data_json',
            new_name='data',
        ),
        migrations.AlterField(
            model_name='pagelogentry',
            name='data',
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0070_rename_pagerevision_revision.disable_sqlite_legacy_alter_table,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.RenameModel(
            old_name='PageRevision',
            new_name='Revision',
        ),
        migrations.AlterModelOptions(
            name='revision',
            options={'verbose_name': 'revision', 'verbose_name_plural': 'revisions'},
        ),
        migrations.RenameField(
            model_name='revision',
            old_name='page',
            new_name='object_id',
        ),
        migrations.AlterField(
            model_name='revision',
            name='object_id',
            field=models.CharField(max_length=255, verbose_name='object id'),
        ),
        migrations.AddField(
            model_name='revision',
            name='content_type',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AddField(
            model_name='revision',
            name='base_content_type',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AddIndex(
            model_name='revision',
            index=models.Index(fields=['content_type', 'object_id'], name='content_object_idx'),
        ),
        migrations.AddIndex(
            model_name='revision',
            index=models.Index(fields=['base_content_type', 'object_id'], name='base_content_object_idx'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0071_populate_revision_content_type.populate_revision_content_type,
            reverse_code=_sqfn_wagtail_migrations_0071_populate_revision_content_type.empty_revision_content_type,
        ),
        migrations.AlterField(
            model_name='revision',
            name='content_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AlterField(
            model_name='revision',
            name='base_content_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AddField(
            model_name='page',
            name='latest_revision',
            field=models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='wagtailcore.revision', verbose_name='latest revision'),
        ),
        migrations.AddField(
            model_name='revision',
            name='object_str',
            field=models.TextField(default=''),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0075_populate_latest_revision_and_revision_object_str.populate_latest_revision,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0075_populate_latest_revision_and_revision_object_str.populate_revision_object_str,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.AddField(
            model_name='modellogentry',
            name='revision',
            field=models.ForeignKey(blank=True, db_constraint=False, null=True, on_delete=django.db.models.deletion.DO_NOTHING, related_name='+', to='wagtailcore.revision'),
        ),
        migrations.AlterField(
            model_name='revision',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='wagtail_revisions', to=settings.AUTH_USER_MODEL, verbose_name='user'),
        ),
        migrations.CreateModel(
            name='ReferenceIndex',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('object_id', models.CharField(max_length=255, verbose_name='object id')),
                ('to_object_id', models.CharField(max_length=255, verbose_name='object id')),
                ('model_path', models.TextField()),
                ('content_path', models.TextField()),
                ('content_path_hash', models.UUIDField()),
                ('base_content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype')),
                ('content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype')),
                ('to_content_type', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype')),
            ],
            options={
                'unique_together': {('base_content_type', 'object_id', 'to_content_type', 'to_object_id', 'content_path_hash')},
            },
        ),
        migrations.RenameField(
            model_name='taskstate',
            old_name='page_revision',
            new_name='revision',
        ),
        migrations.RemoveConstraint(
            model_name='workflowstate',
            name='unique_in_progress_workflow',
        ),
        migrations.RenameField(
            model_name='workflowstate',
            old_name='page',
            new_name='object_id',
        ),
        migrations.AlterField(
            model_name='workflowstate',
            name='object_id',
            field=models.CharField(max_length=255, verbose_name='object id'),
        ),
        migrations.AddField(
            model_name='workflowstate',
            name='content_type',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AddField(
            model_name='workflowstate',
            name='base_content_type',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AddIndex(
            model_name='workflowstate',
            index=models.Index(fields=['content_type', 'object_id'], name='workflowstate_ct_id_idx'),
        ),
        migrations.AddIndex(
            model_name='workflowstate',
            index=models.Index(fields=['base_content_type', 'object_id'], name='workflowstate_base_ct_id_idx'),
        ),
        migrations.AddConstraint(
            model_name='workflowstate',
            constraint=models.UniqueConstraint(condition=models.Q(('status__in', ('in_progress', 'needs_changes'))), fields=('base_content_type', 'object_id'), name='unique_in_progress_workflow'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0081_populate_workflowstate_content_type.populate_workflowstate_content_type,
            reverse_code=_sqfn_wagtail_migrations_0081_populate_workflowstate_content_type.empty_workflowstate_content_type,
        ),
        migrations.AlterField(
            model_name='workflowstate',
            name='base_content_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.AlterField(
            model_name='workflowstate',
            name='content_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='+', to='contenttypes.contenttype'),
        ),
        migrations.CreateModel(
            name='WorkflowContentType',
            fields=[
                ('content_type', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, primary_key=True, related_name='wagtail_workflow_content_type', serialize=False, to='contenttypes.contenttype', verbose_name='content type')),
                ('workflow', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workflow_content_types', to='wagtailcore.workflow', verbose_name='workflow')),
            ],
        ),
        migrations.AlterModelOptions(
            name='page',
            options={'permissions': [('bulk_delete_page', 'Delete pages with children'), ('lock_page', "Lock/unlock pages you've locked"), ('publish_page', 'Publish any page'), ('unlock_page', 'Unlock any page')], 'verbose_name': 'page', 'verbose_name_plural': 'pages'},
        ),
        migrations.AddField(
            model_name='grouppagepermission',
            name='permission',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='auth.permission', verbose_name='permission'),
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission_type',
            field=models.CharField(blank=True, choices=[('add', 'Add/edit pages you own'), ('bulk_delete', 'Delete pages with children'), ('change', 'Edit any page'), ('lock', "Lock/unlock pages you've locked"), ('publish', 'Publish any page'), ('unlock', 'Unlock any page')], max_length=20, null=True, verbose_name='permission type'),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0086_populate_grouppagepermission_permission.add_permissions,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0086_populate_grouppagepermission_permission.populate_grouppagepermission_permission,
            reverse_code=_sqfn_wagtail_migrations_0086_populate_grouppagepermission_permission.revert_grouppagepermission_permission,
        ),
        migrations.AlterUniqueTogether(
            name='grouppagepermission',
            unique_together=set(),
        ),
        migrations.AddConstraint(
            model_name='grouppagepermission',
            constraint=models.CheckConstraint(condition=models.Q(('permission__isnull', False), ('permission_type__isnull', False), _connector='OR'), name='permission_or_permission_type_not_null'),
        ),
        migrations.AddConstraint(
            model_name='grouppagepermission',
            constraint=models.UniqueConstraint(fields=('group', 'page', 'permission'), name='unique_permission'),
        ),
        migrations.AddConstraint(
            model_name='grouppagepermission',
            constraint=models.UniqueConstraint(fields=('group', 'page', 'permission_type'), name='unique_permission_type'),
        ),
        migrations.AlterField(
            model_name='modellogentry',
            name='data',
            field=models.JSONField(blank=True, default=dict, encoder=django.core.serializers.json.DjangoJSONEncoder),
        ),
        migrations.AlterField(
            model_name='pagelogentry',
            name='data',
            field=models.JSONField(blank=True, default=dict, encoder=django.core.serializers.json.DjangoJSONEncoder),
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0088_fix_log_entry_json_timestamps.migrate_custom_to_iso_format,
            reverse_code=_sqfn_wagtail_migrations_0088_fix_log_entry_json_timestamps.migrate_iso_to_custom_format,
        ),
        migrations.RunPython(
            code=_sqfn_wagtail_migrations_0089_log_entry_data_json_null_to_object.replace_json_null_with_empty_object,
            reverse_code=django.db.migrations.operations.special.RunPython.noop,
        ),
        migrations.RemoveConstraint(
            model_name='grouppagepermission',
            name='permission_or_permission_type_not_null',
        ),
        migrations.RemoveConstraint(
            model_name='grouppagepermission',
            name='unique_permission_type',
        ),
        migrations.RemoveField(
            model_name='grouppagepermission',
            name='permission_type',
        ),
        migrations.AlterField(
            model_name='grouppagepermission',
            name='permission',
            field=models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='auth.permission', verbose_name='permission'),
        ),
        migrations.RemoveField(
            model_name='revision',
            name='submitted_for_moderation',
        ),
        migrations.AlterField(
            model_name='collectionviewrestriction',
            name='password',
            field=models.CharField(blank=True, help_text='Shared passwords should not be used to protect sensitive content. Anyone who has this password will be able to view the content.', max_length=255, verbose_name='shared password'),
        ),
        migrations.AlterField(
            model_name='collectionviewrestriction',
            name='restriction_type',
            field=models.CharField(choices=[('none', 'Public'), ('password', 'Private, accessible with a shared password'), ('login', 'Private, accessible to any logged-in users'), ('groups', 'Private, accessible to users in specific groups')], max_length=20),
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='password',
            field=models.CharField(blank=True, help_text='Shared passwords should not be used to protect sensitive content. Anyone who has this password will be able to view the content.', max_length=255, verbose_name='shared password'),
        ),
        migrations.AlterField(
            model_name='pageviewrestriction',
            name='restriction_type',
            field=models.CharField(choices=[('none', 'Public'), ('password', 'Private, accessible with a shared password'), ('login', 'Private, accessible to any logged-in users'), ('groups', 'Private, accessible to users in specific groups')], max_length=20),
        ),
        migrations.CreateModel(
            name='UploadedFile',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('file', models.FileField(max_length=200, upload_to='wagtail_uploads')),
                ('for_content_type', models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='uploads', to='contenttypes.contenttype', verbose_name='for content type')),
                ('uploaded_by_user', models.ForeignKey(blank=True, editable=False, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL, verbose_name='uploaded by user')),
            ],
        ),
        migrations.AlterField(
            model_name='page',
            name='locale',
            field=models.ForeignKey(editable=False, on_delete=django.db.models.deletion.PROTECT, related_name='+', to='wagtailcore.locale', verbose_name='locale'),
        ),
        migrations.CreateModel(
            name='GroupSitePermission',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('group', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='site_permissions', to='auth.group', verbose_name='group')),
                ('permission', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='auth.permission', verbose_name='permission')),
                ('site', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='group_permissions', to='wagtailcore.site', verbose_name='site')),
            ],
            options={
                'verbose_name': 'group site permission',
                'verbose_name_plural': 'group site permissions',
                'unique_together': {('group', 'site', 'permission')},
            },
        ),
        migrations.AddIndex(
            model_name='referenceindex',
            index=models.Index(fields=['base_content_type', 'object_id'], name='referenceindex_source_object'),
        ),
        migrations.AddIndex(
            model_name='referenceindex',
            index=models.Index(fields=['to_content_type', 'to_object_id'], name='referenceindex_target_object'),
        ),
        migrations.AddIndex(
            model_name='modellogentry',
            index=models.Index(fields=['uuid', 'action', '-timestamp'], name='wagtailcore_uuid_d6363b_idx'),
        ),
        migrations.AddIndex(
            model_name='pagelogentry',
            index=models.Index(fields=['uuid', 'action', '-timestamp'], name='wagtailcore_uuid_06a44d_idx'),
        ),
    ]
