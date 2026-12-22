from .apps import APP_NAME
from django.urls import path
from . import views,apis
from django.contrib.auth.decorators import login_required
app_name=APP_NAME
urlpatterns = [
    path('',login_required(views.IndexView.as_view()),name="home"), 
    path('about/',login_required(views.AboutView.as_view()),name="about"),
    path('contact/',login_required(views.ContactView.as_view()),name="contact"),
    path('faq/',login_required(views.FAQView.as_view()),name="faq"),
    path('links/',login_required(views.LinksView.as_view()),name="links"),
    path('settings/',login_required(views.IndexView.as_view()),name="settings"),
    path('search/',(views.SearchView.as_view()),name="search"),

    path('product-groups/',login_required(views.ProductGroupsView.as_view()),name="product_groups"),
    path('product-group/<int:pk>/',login_required(views.ProductGroupView.as_view()),name="productgroup"),

    path('shops/',login_required(views.ShopsView.as_view()),name="shops"),
    path('products/',login_required(views.ProductsView.as_view()),name="products"),
    path('export-shops-to-excel/',login_required(views.ExportShopsToExcelView.as_view()),name="export_shops_to_excel"),
    path('import-shops-to-excel/',login_required(apis.ImportShopsFromExcelApi.as_view()),name="import_shops_from_excel"),
    path('cart/<int:customer_id>/',login_required(views.CartView.as_view()),name="cart"), 
    path('checkout_cart/',login_required(apis.CheckoutCartApi.as_view()),name="checkout_cart"), 
    path('product/<int:pk>/',(views.ProductView.as_view()),name="product"), 
    path('shipper/<int:pk>/',login_required(views.ShipperView.as_view()),name="shipper"),
    path('shippers/',login_required(views.ShippersView.as_view()),name="shippers"),
    path('customers/',login_required(views.CustomersView.as_view()),name="customers"),
    path('customer-group/<int:pk>/',login_required(views.CustomerGroupView.as_view()),name="customergroup"),
    path('customer/<int:pk>/',login_required(views.CustomerView.as_view()),name="customer"),
    path("add-shop/",login_required(apis.AddShopApi.as_view()),name="add_shop"),
    path("add-customer/",login_required(apis.AddCustomerApi.as_view()),name="add_customer"),
    path("invoices/",login_required(views.InvoicesView.as_view()),name="invoices"),
    path("add-shipper/",login_required(apis.AddShipperApi.as_view()),name="add_shipper"),
    path('shop/<int:pk>/',login_required(views.ProductView.as_view()),name="shop"),
    path('select-category/',login_required(apis.SelectCategoryApi.as_view()),name="select_category"),
    
    path('add-ship/',login_required(apis.AddShipApi.as_view()),name="add_ship"),
    path('ship/<int:pk>/',login_required(views.ShipView.as_view()),name="ship"),
    path('ships/',login_required(views.ShipsView.as_view()),name="ships"),

    path('category/<int:pk>/',(views.CategoryView.as_view()),name="category"),
    
    path('add-cart-item/',login_required(apis.AddCartItemApi.as_view()),name="add_cart_item"),

    path("change-cart-item/",login_required(apis.ChangeCartItemApi.as_view()),name="change_cart_item"),

    
    path("add-supplier/",login_required(apis.AddSupplierApi.as_view()),name="add_supplier"),
    path("suppliers/",login_required(views.SuppliersView.as_view()),name="suppliers"),
    path("supplier/<int:pk>/",(views.SupplierView.as_view()),name="supplier"),
    path("supplier-admin/<int:pk>/",(views.SupplierAdminView.as_view()),name="supplier_admin"),

    path("add-shop_package/",login_required(apis.AddShopPackageApi.as_view()),name="add_shop_package"),
    path("shop_packages/",login_required(views.ShopPackagesView.as_view()),name="shop_packages"),
    path("shop_package/<int:pk>/",(views.ShopPackageView.as_view()),name="shoppackage"),

    path("add-package/",login_required(apis.AddPackageApi.as_view()),name="add_package"),
    path("packages/",login_required(views.PackagesView.as_view()),name="packages"),
    path("package/<int:pk>/",(views.PackageView.as_view()),name="package"),

]
