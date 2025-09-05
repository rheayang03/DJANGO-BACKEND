from django.db import models

# Create your models here.
class Staff(models.Model):
    staff_id = models.IntegerField(primary_key=True, db_column='STAFF_ID')
    staff_fullname = models.CharField(max_length=100, db_column='STAFF_FULLNAME')
    staff_role = models.CharField(max_length=100, db_column='STAFF_ROLE')
    staff_contact = models.IntegerField(db_column='STAFF_CONTACT')
    staff_assnd_stn = models.CharField(max_length=50, db_column='STAFF_ASSND_STN')

    class Meta:
        db_table = 'staff'
        managed = False

class Staffactivitylog(models.Model):
    sal_id = models.IntegerField(db_column='SAL_ID')
    sal_action = models.CharField(max_length=255, db_column='SAL_ACTION')
    sal_timestamp = models.DateTimeField(db_column='SAL_TIMESTAMP')
    staff = models.ForeignKey(Staff, on_delete=models.DO_NOTHING, db_column='STAFF_ID')

    class Meta:
        db_table = 'staffactivitylog'
        managed = False
