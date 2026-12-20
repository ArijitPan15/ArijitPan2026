import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Application',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('company', models.CharField(max_length=100)),
                ('role', models.CharField(max_length=120)),
                ('stage', models.CharField(choices=[('saved', 'Saved'), ('applied', 'Applied'), ('interview', 'Interview'), ('offer', 'Offer'), ('closed', 'Closed')], default='saved', max_length=12)),
                ('follow_up', models.DateField(blank=True, null=True)),
                ('notes', models.TextField(blank=True, max_length=1200)),
                ('updated', models.DateTimeField(auto_now=True)),
                ('owner', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': [models.OrderBy(models.F('follow_up'), nulls_last=True), '-updated', '-pk'],
                'indexes': [models.Index(fields=['owner', 'stage', 'follow_up'], name='application_owner_i_8d4c6c_idx')],
            },
        ),
    ]
