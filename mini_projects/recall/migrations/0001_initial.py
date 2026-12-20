import django.db.models.deletion
import django.utils.timezone
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Card',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('topic', models.CharField(max_length=50)),
                ('question', models.CharField(max_length=240)),
                ('answer', models.TextField(max_length=1800)),
                ('due', models.DateField(default=django.utils.timezone.localdate)),
                ('level', models.PositiveSmallIntegerField(default=0)),
                ('reviews', models.PositiveIntegerField(default=0)),
                ('owner', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['due', 'pk'],
                'indexes': [models.Index(fields=['owner', 'due'], name='recall_card_owner_i_beec27_idx')],
            },
        ),
    ]
