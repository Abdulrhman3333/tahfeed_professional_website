from django.db import migrations


APPROVED_SMS_TEMPLATES = {
    'absent': 'نفيدكم بغياب الابن {{{الاسم_الأول}}} اليوم {{{اليوم}}}.\nجامع الحمودي',
    'absent_excused': 'نفيدكم بغياب الابن {{{الاسم_الأول}}} اليوم {{{اليوم}}} بعذر.\nجامع الحمودي',
    'late': 'نفيدكم بـتأخر الابن {{{الاسم_الأول}}} اليوم {{{اليوم}}}\nجامع الحمودي',
    'excused': 'نفيدكم بانصراف الابن {{{الاسم_الأول}}} اليوم {{{اليوم}}} قبل انتهاء موعد الحلقة، بعذر.\nجامع الحمودي',
}


def update_sms_templates_to_approved_format(apps, schema_editor):
    SmsTemplateSetting = apps.get_model('quran_center', 'SmsTemplateSetting')
    for section, template_text in APPROVED_SMS_TEMPLATES.items():
        SmsTemplateSetting.objects.filter(section=section).update(template_text=template_text)


class Migration(migrations.Migration):

    dependencies = [
        ('quran_center', '0025_merge_20261016'),
    ]

    operations = [
        migrations.RunPython(
            update_sms_templates_to_approved_format,
            migrations.RunPython.noop,
        ),
    ]
