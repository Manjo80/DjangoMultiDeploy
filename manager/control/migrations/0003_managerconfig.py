from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('control', '0002_add_favorite_command'),
    ]

    operations = [
        migrations.CreateModel(
            name='ManagerConfig',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True,
                                           serialize=False, verbose_name='ID')),
                ('mode', models.CharField(
                    blank=True,
                    choices=[('standalone', 'Eigenständig'),
                             ('central', 'Zentrale'),
                             ('satellite', 'Außenstelle')],
                    default='',
                    help_text='Betriebsmodus. Leer = noch nicht gewählt (Ersteinrichtung offen).',
                    max_length=20)),
                ('central_url', models.CharField(
                    blank=True, default='',
                    help_text='URL der Zentrale — nur im Modus "Außenstelle".',
                    max_length=300)),
            ],
            options={
                'verbose_name': 'Manager-Konfiguration',
                'verbose_name_plural': 'Manager-Konfiguration',
            },
        ),
    ]
