from django.contrib import admin
from .models import ProductGroup,Shop,Customer,Supplier,Shipper,CartItem,ShopPackage,CustomerGroup,Ship,Package,SupplierGroup

admin.site.register(ProductGroup)
admin.site.register(CartItem)
admin.site.register(Customer)
admin.site.register(Shop)
admin.site.register(Supplier)
admin.site.register(Shipper)
admin.site.register(Package)
admin.site.register(Ship)
admin.site.register(ShopPackage)
admin.site.register(CustomerGroup)
admin.site.register(SupplierGroup)