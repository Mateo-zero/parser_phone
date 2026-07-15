from django.db import models

class Phons(models.Model):
    ID = models.IntegerField(primary_key=True)
    Name = models.TextField()
    PRICE = models.IntegerField()

    class Meta:
        db_table = 'phons'  # или 'Phone_data' - как называется ваша таблица
        managed = False
