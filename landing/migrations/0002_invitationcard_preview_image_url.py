from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("landing", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="invitationcard",
            name="preview_image_url",
            field=models.URLField(blank=True, verbose_name="Ссылка на картинку превью"),
        ),
    ]
