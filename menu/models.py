from django.db import models
from inventory.models import Inventory

# Create your models here.
class Menuitem(models.Model):
    menuitm_id = models.IntegerField(primary_key=True, db_column='MENUITM_ID')
    menuitem_name = models.CharField(max_length=100, db_column='MENUITEM_NAME')
    menuitem_desc = models.CharField(max_length=255, db_column='MENUITEM_DESC')
    menuitem_price = models.DecimalField(max_digits=5, decimal_places=2, db_column='MENUITEM_PRICE')
    menuitem_is_avail = models.IntegerField(db_column='MENUITEM_IS_AVAIL')
    menuitem_img_url = models.CharField(max_length=255, db_column='MENUITEM_IMG_URL')

    class Meta:
        db_table = 'menuitem'
        managed = False

class Menuitemingredient(models.Model):
    menuitm = models.ForeignKey(Menuitem, on_delete=models.DO_NOTHING, db_column='MENUITM_ID')
    inv_itm = models.ForeignKey(Inventory, on_delete=models.DO_NOTHING, db_column='INV_ITM_ID')
    mii_qty_req = models.DecimalField(max_digits=5, decimal_places=2, db_column='MII_QTY_REQ')

    class Meta:
        db_table = 'menuitemingredient'
        managed = False
