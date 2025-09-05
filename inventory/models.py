from django.db import models

# Create your models here.
from django.db import models

class Supplier(models.Model):
    supp_id = models.IntegerField(primary_key=True, db_column='SUPP_ID')
    supp_name = models.CharField(max_length=100, db_column='SUPP_NAME')
    supp_contact = models.IntegerField(db_column='SUPP_CONTACT')

    class Meta:
        db_table = 'supplier'
        managed = False

class Inventory(models.Model):
    inv_itm_id = models.IntegerField(primary_key=True, db_column='INV_ITM_ID')
    inv_itm_name = models.CharField(max_length=100, db_column='INV_ITM_NAME')
    inv_itm_unit = models.CharField(max_length=20, db_column='INV_ITM_UNIT')
    inv_itm_qty = models.IntegerField(db_column='INV_ITM_QTY')
    inv_itm_rolvl = models.IntegerField(db_column='INV_ITM_ROLVL')
    supp = models.ForeignKey(Supplier, on_delete=models.DO_NOTHING, db_column='SUPP_ID')

    class Meta:
        db_table = 'inventory'
        managed = False

class Inventorytransaction(models.Model):
    inv_txn_id = models.IntegerField(db_column='INV_TXN_ID')
    inv_txn_qty_change = models.IntegerField(db_column='INV_TXN_QTY_CHANGE')
    inv_txn_type = models.CharField(max_length=50, db_column='INV_TXN_TYPE')
    inv_txn_timestamp = models.DateTimeField(db_column='INV_TXN_TIMESTAMP')
    inv_itm = models.ForeignKey(Inventory, on_delete=models.DO_NOTHING, db_column='INV_ITM_ID')

    class Meta:
        db_table = 'inventorytransaction'
        managed = False
