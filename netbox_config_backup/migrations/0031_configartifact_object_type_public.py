from django.db import migrations


def make_configartifact_assignable(apps, schema_editor):
    """Let administrators grant ``view_configartifact`` in NetBox's Object permissions form.

    ConfigArtifact stopped being a private model, but NetBox only refreshes the stored
    ``ObjectType.public`` flag in its ``post_migrate`` handler. Installations such as the
    NetBox Docker image run ``migrate`` on start only when a migration is pending, so
    without this data migration the flag would stay stale after an upgrade and the
    permission could not be selected. The statement is idempotent; on a fresh install
    the object type does not exist yet and NetBox creates it already public.
    """

    ObjectType = apps.get_model("core", "ObjectType")
    ObjectType.objects.using(schema_editor.connection.alias).filter(
        app_label="netbox_config_backup",
        model="configartifact",
    ).update(public=True)


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0018_concrete_objecttype"),
        ("netbox_config_backup", "0030_operationalsettings_disabled_driver_ids"),
    ]

    operations = [
        migrations.RunPython(make_configartifact_assignable, migrations.RunPython.noop),
    ]
