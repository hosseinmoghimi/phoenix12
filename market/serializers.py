from core.serializers import serializers
from utility.serializers import RegionSerializer
from .models import ProductGroup,ShopPackage,Shop,Supplier,Customer,CartItem,Shipper,CustomerGroup,Ship,Package
from accounting.serializers import InvoiceSerializer,Category,Product,AccountBriefSerializer,PersonSerializer,PersonAccountSerializer,AccountSerializer


class ProductGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model=ProductGroup
        fields=['id','name','thumbnail','for_home','priority', 'get_absolute_url', 'get_edit_url','get_delete_url']
 

class CustomerGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model=CustomerGroup
        fields=['id','name','color', 'get_absolute_url', 'get_edit_url','get_delete_url']
 
 
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['id', 'title','unit_name','unit_price','thumbnail','barcode','get_market_absolute_url',  'get_edit_url','get_delete_url']
 
 
class ProductWithPriceSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['id', 'available','discount_percentage','title','unit_name','unit_price','unit_price_','barcode','thumbnail','get_market_absolute_url',  'get_edit_url','get_delete_url']

 
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['id', 'title','thumbnail','get_market_absolute_url' , 'get_edit_url','get_delete_url']


class SupplierSerializer(serializers.ModelSerializer):
    person_account=PersonAccountSerializer()
    regions=RegionSerializer(many=True)
    class Meta:
        model=Supplier
        fields=['id','grade','regions','title','person_account','full_name',  'get_absolute_url', 'get_edit_url','get_delete_url']
 
 
class ShopSerializer(serializers.ModelSerializer):
    product=ProductSerializer()
    supplier=SupplierSerializer()
    product=ProductSerializer()
    region=RegionSerializer()
    group=CustomerGroupSerializer()
    class Meta:
        model=Shop
        fields=['id','group','region','specifications','available','supplier','discount_percentage','unit_price','product','unit_name','quantity','available','persian_start_date','persian_end_date', 'get_absolute_url','get_edit_url','get_delete_url']
 

class CustomerSerializer(serializers.ModelSerializer):
    person_account=PersonAccountSerializer()
    regions=RegionSerializer(many=True)
    groups=CustomerGroupSerializer(many=True)
    class Meta:
        model=Customer
        fields=['id','regions','groups','full_name','person_account', 'get_absolute_url','get_edit_url','get_delete_url']
 

class ShipperSerializer(serializers.ModelSerializer):
    person_account=PersonAccountSerializer()
    regions=RegionSerializer(many=True)
    class Meta:
        model=Shipper
        fields=['id','regions','full_name','person_account', 'get_absolute_url','get_edit_url','get_delete_url']


class ShopPackageSerializer(serializers.ModelSerializer):
    supplier=SupplierSerializer()
    class Meta:
        model=ShopPackage
        fields=['id','supplier', 'title','get_absolute_url','quantity','available','persian_start_date','persian_end_date',  'get_edit_url','get_delete_url']


class CartItemSerializer(serializers.ModelSerializer):
    shop=ShopSerializer()
    customer=CustomerSerializer()
    class Meta:
        model=CartItem
        fields=['id','row', 'shop','quantity','customer','persian_date_added']


class PackageSerializer(serializers.ModelSerializer):
    invoice=InvoiceSerializer()
    class Meta:
        model = Package
        fields = ['id','code','status','status_color','invoice','title','weight','colour','dimensions','volume','get_absolute_url','get_edit_url','get_delete_url']


class ShipSerializer(serializers.ModelSerializer):
    shipper=ShipperSerializer()
    recipient=PersonSerializer()
    deliverer=PersonSerializer()
    bestankar=AccountSerializer()
    bedehkar=AccountSerializer()
    packages=PackageSerializer(many=True)
    class Meta:
        model = Ship
        fields = ['id','shipper','packages','recipient','deliverer','title','source','destination','amount','balance','bedehkar','thumbnail' ,'bestankar','persian_event_datetime','get_absolute_url','get_edit_url','get_delete_url']
