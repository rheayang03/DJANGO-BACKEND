from django.db import models
from users.models import User
from staff.models import Staff

# Create your models here.
class Pickupslot(models.Model):
    pickupslot_id = models.IntegerField(primary_key=True, db_column='PICKUPSLOT_ID')
    pickupslot_time = models.TimeField(db_column='PICKUPSLOT_TIME')
    pickupslot_cap = models.IntegerField(db_column='PICKUPSLOT_CAP')

    class Meta:
        db_table = 'pickupslot'
        managed = False

class Orders(models.Model):
    order_id = models.IntegerField(primary_key=True, db_column='ORDER_ID')
    order_status = models.CharField(max_length=50, db_column='ORDER_STATUS')
    order_date = models.DateField(db_column='ORDER_DATE')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='USER_ID')
    pickupslot = models.ForeignKey(Pickupslot, on_delete=models.DO_NOTHING, db_column='PICKUPSLOT_ID')
    staff = models.ForeignKey(Staff, on_delete=models.DO_NOTHING, db_column='STAFF_ID')

    class Meta:
        db_table = 'orders'
        managed = False

class Orderitem(models.Model):
    orderitm_id = models.IntegerField(primary_key=True, db_column='ORDERITM_ID')
    orderitm_qty = models.CharField(max_length=50, db_column='ORDERITM_QTY')
    order = models.ForeignKey(Orders, on_delete=models.DO_NOTHING, db_column='ORDER_ID')
    menuitm = models.ForeignKey('menu.Menuitem', on_delete=models.DO_NOTHING, db_column='MENUITM_ID')

    class Meta:
        db_table = 'orderitem'
        managed = False

class Payment(models.Model):
    pymt_id = models.IntegerField(primary_key=True, db_column='PYMT_ID')
    pymt_amount = models.DecimalField(max_digits=5, decimal_places=2, db_column='PYMT_AMOUNT')
    pymt_method = models.CharField(max_length=50, db_column='PYMT_METHOD')
    pymt_status = models.CharField(max_length=20, db_column='PYMT_STATUS')
    pymt_tiestamp = models.DateTimeField(db_column='PYMT_TIESTAMP')
    order = models.ForeignKey(Orders, on_delete=models.DO_NOTHING, db_column='ORDER_ID')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='USER_ID')

    class Meta:
        db_table = 'payment'
        managed = False

class Cateringrequest(models.Model):
    cater_req_id = models.IntegerField(primary_key=True, db_column='CATER_REQ_ID')
    cater_event_date = models.DateField(db_column='CATER_EVENT_DATE')
    cater_guest_cnt = models.IntegerField(db_column='CATER_GUEST_CNT')
    cater_status = models.CharField(max_length=50, db_column='CATER_STATUS')
    cater_deposit = models.DecimalField(max_digits=5, decimal_places=2, db_column='CATER_DEPOSIT')
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, db_column='USER_ID')

    class Meta:
        db_table = 'cateringrequest'
        managed = False

class Cateringmenuitem(models.Model):
    cater_req = models.ForeignKey(Cateringrequest, on_delete=models.DO_NOTHING, db_column='CATER_REQ_ID')
    menuitm = models.ForeignKey('menu.Menuitem', on_delete=models.DO_NOTHING, db_column='MENUITM_ID')
    cater_menuitem_qtyint = models.IntegerField(db_column='CATER_MENUITEM_QTYINT')

    class Meta:
        db_table = 'cateringmenuitem'
        managed = False
