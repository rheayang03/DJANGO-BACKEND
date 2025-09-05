from django.db import models
from orders.models import Orders

# Create your models here.
class User(models.Model):
    user_id = models.IntegerField(primary_key=True, db_column='USER_ID')
    user_firstname = models.CharField(max_length=50, db_column='USER_FIRSTNAME')
    user_lastname = models.CharField(max_length=50, db_column='USER_LASTNAME')
    user_email = models.CharField(max_length=100, unique=True, db_column='USER_EMAIL')
    user_pass = models.CharField(max_length=255, db_column='USER_PASS')
    user_type = models.CharField(max_length=20, db_column='USER_TYPE')
    user_joindate = models.DateField(db_column='USER_JOINDATE')

    class Meta:
        db_table = 'user'
        managed = False

class Points(models.Model):
    user = models.OneToOneField(User, primary_key=True, on_delete=models.DO_NOTHING, db_column='USER_ID')
    pts_bal = models.DecimalField(max_digits=5, decimal_places=2, db_column='PTS_BAL')
    pts_last_upd = models.DateTimeField(db_column='PTS_LAST_UPD')

    class Meta:
        db_table = 'points'
        managed = False

class Pointtransaction(models.Model):
    pts_txn_id = models.IntegerField(primary_key=True, db_column='PTS_TXN_ID')
    pts_txn_change = models.DecimalField(max_digits=3, decimal_places=2, db_column='PTS_TXN_CHANGE')
    pts_txn_type = models.CharField(max_length=50, db_column='PTS_TXN_TYPE')
    pts_txn_timestamp = models.DateTimeField(db_column='PTS_TXN_TIMESTAMP')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='USER_ID')
    order = models.ForeignKey(Orders, on_delete=models.DO_NOTHING, db_column='ORDER_ID')

    class Meta:
        db_table = 'pointtransaction'
        managed = False

class Notification(models.Model):
    notif_id = models.IntegerField(primary_key=True, db_column='NOTIF_ID')
    notif_msg = models.CharField(max_length=255, db_column='NOTIF_MSG')
    notif_type = models.CharField(max_length=50, db_column='NOTIF_TYPE')
    notif_is_read = models.IntegerField(db_column='NOTIF_IS_READ')
    notif_timestamp = models.DateTimeField(db_column='NOTIF_TIMESTAMP')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='USER_ID')

    class Meta:
        db_table = 'notification'
        managed = False
