from django.db import models

class TBCars(models.Model):
    carname = models.TextField()
    carbrand = models.TextField()
    carmodel = models.TextField()
    carprice = models.TextField()

    class Meta:
        managed = False
        db_table = 'TBCars'