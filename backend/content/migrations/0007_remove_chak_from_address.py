from django.db import migrations


def remove_chak_from_address(apps, schema_editor):
    SiteSetting = apps.get_model('content', 'SiteSetting')
    setting = SiteSetting.objects.filter(key='corporate_address').first()
    if setting:
        cleaned_val = (
            setting.value
            .replace('Chak No. 79 NB, ', '')
            .replace('Chak No. 79 NB,', '')
            .replace('Chak No. 79 NB', '')
            .strip()
        )
        setting.value = cleaned_val
        setting.save()
    else:
        SiteSetting.objects.create(
            key='corporate_address',
            value='Sillanwali Road, near bypass, Sargodha, Pakistan',
            description='Corporate Physical Address',
        )


def rollback_remove_chak(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('content', '0006_fix_hero_slide_paths'),
    ]

    operations = [
        migrations.RunPython(remove_chak_from_address, rollback_remove_chak),
    ]
