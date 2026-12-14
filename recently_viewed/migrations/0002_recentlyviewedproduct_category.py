from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('recently_viewed', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='recentlyviewedproduct',
            name='category',
            field=models.CharField(default='Products', max_length=255),
        ),
    ]
