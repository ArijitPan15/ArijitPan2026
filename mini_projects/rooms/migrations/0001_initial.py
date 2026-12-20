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
            name='Reservation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('room', models.CharField(choices=[('lab', 'Computer lab'), ('north', 'North room'), ('south', 'South room')], max_length=8)),
                ('day', models.DateField()),
                ('hour', models.PositiveSmallIntegerField(choices=[(9, '09:00 – 10:00'), (10, '10:00 – 11:00'), (11, '11:00 – 12:00'), (12, '12:00 – 13:00'), (13, '13:00 – 14:00'), (14, '14:00 – 15:00'), (15, '15:00 – 16:00'), (16, '16:00 – 17:00'), (17, '17:00 – 18:00')])),
                ('owner', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['day', 'hour', 'room'],
                'constraints': [models.UniqueConstraint(fields=('day', 'hour', 'room'), name='unique_room_slot'), models.UniqueConstraint(fields=('owner', 'day', 'hour'), name='one_room_per_hour'), models.CheckConstraint(condition=models.Q(('hour__range', (9, 17))), name='opening_hours')],
            },
        ),
    ]
