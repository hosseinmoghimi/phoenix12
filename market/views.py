from django.shortcuts import render,redirect
from utility.constants import INDEX_FOR_ALL_CHOICES
from phoenix.server_settings import DEBUG,ADMIN_URL,MEDIA_URL,SITE_URL,STATIC_URL
from accounting.views import ProductRepo,PersonAccountRepo,AddPersonAccountContext,PersonAccountSerializer,FinancialEventContext
from .serializers import ProductGroupSerializer,CartItemSerializer,ShopPackageSerializer,ProductSerializer,SupplierSerializer,ShopSerializer,CategorySerializer,ShipSerializer,PackageSerializer
from .repo import ProductGroupRepo,CartItemRepo,ShopPackageRepo,SupplierRepo,ShopRepo,CustomerRepo,ShipperRepo,ShipRepo,PackageRepo
from .forms import *
from .apps import APP_NAME
from accounting.views import InvoiceLineItemContext,ProductSpecificationSerializer,PageContext
from .serializers import ShipperSerializer,ProductWithPriceSerializer,CustomerGroupSerializer
from .repo import ShipperRepo,CustomerGroupRepo
from phoenix.server_apps import phoenix_apps
from utility.calendar import PersianCalendar
from accounting.views import CategoryRepo
import json
from .enums import *
from django.views import View
from core.views import CoreContext,leolog
from authentication.views import PersonRepo,PersonSerializer,AddPersonContext
from utility.views import RegionRepo
from .serializers import CustomerSerializer
from utility.views import MessageView
from utility.repo import ParameterRepo,PictureRepo
from utility.repo import SliderRepo
TEMPLATE_ROOT="market/"
WIDE_LAYOUT="WIDE_LAYOUT"
NO_FOOTER="NO_FOOTER"
NO_NAVBAR="NO_NAVBAR"


LAYOUT_PARENT='market/layout.html'
TEMPLATE_ROOT='market/'



def getContext(request,*args, **kwargs):
    context=CoreContext(app_name=APP_NAME,request=request)
    global TEMPLATE_ROOT
    
    # context[WIDE_LAYOUT]=True 
    context['NO_FILTER']=True

    from utility.repo import ParameterRepo,PictureRepo
    param_repo=ParameterRepo(request=request,app_name=APP_NAME)
        
        
    LAYOUT_PARENT=param_repo.parameter(name="LAYOUT_PARENT",default='market/layout.html').value
    context['LAYOUT_PARENT']=LAYOUT_PARENT

    TEMPLATE_ROOT=param_repo.parameter(name="TEMPLATE_ROOT",default='market/').value
    context['TEMPLATE_ROOT']=TEMPLATE_ROOT
    
    context['head_meta_title']=param_repo.parameter(name="head_meta_title",default='فروشگاه اینترنتی دیکو').value
    context['head_meta_description']=param_repo.parameter(name="head_meta_description",default='خرید لباس زنانه و مردانه | شلوار جین زنانه، خرید مانتو، لباس راحتی زنانه، شلوار مام فیت و مام استایل، دورس زنانه، هودی زنانه، بافت زنانه').value
    context['head_meta_og_title']=param_repo.parameter(name="head_meta_og_title",default="فروشگاه اینترنتی پوشاک بانوان و آقایان | دیکو").value
    context['head_meta_og_description']=param_repo.parameter(name="head_meta_og_description",default="خرید لباس زنانه و مردانه | شلوار جین زنانه، خرید مانتو، لباس راحتی زنانه، شلوار مام فیت و مام استایل، دورس زنانه، هودی زنانه، بافت زنانه").value
    context['head_meta_og_site_name']=param_repo.parameter(name="head_meta_og_site_name",default="فروشگاه اینترنتی پوشاک بانوان و آقایان | دیکو").value
    context['head_meta_twitter_description']=param_repo.parameter(name="head_meta_twitter_description",default="خرید لباس زنانه و مردانه | شلوار جین زنانه، خرید مانتو، لباس راحتی زنانه، شلوار مام فیت و مام استایل، دورس زنانه، هودی زنانه، بافت زنانه").value
    context['head_meta_twitter_title']=param_repo.parameter(name="head_meta_twitter_title",default="فروشگاه اینترنتی پوشاک بانوان و آقایان | دیکو").value
    context['head_meta_application_name']=param_repo.parameter(name="head_meta_application_name",default="دیکو").value
    context['head_meta_apple_mobile_web_app_title']=param_repo.parameter(name="head_meta_apple_mobile_web_app_title",default="دیکو").value
    context['head_meta_generator']=param_repo.parameter(name="head_meta_generator",default="avocado").value
    context['head_meta_theme_color']=param_repo.parameter(name="head_meta_theme_color",default="#181676").value
    
    
    
    pic_repo=PictureRepo(request=request,app_name=APP_NAME)
    
    instagram_link=param_repo.parameter(name="اینستاگرام فروشگاه",default="instagram_link   ")
    market_site_title=param_repo.parameter(name="عنوان سایت فروشگاه در قالب عمومی",default="فونیکس")
    market_site_description=param_repo.parameter(name="درباره سایت فروشگاه در قالب عمومی ",default="فونیکس")
    market_site_logo=pic_repo.picture(name="لوگوی سایت فروشگاه",description="50x__")
    context['instagram_link']=instagram_link.value
    context['market_site_title']=market_site_title.value
    context['market_site_description']=market_site_description.value
    context['market_site_logo']=market_site_logo.image
    

    root_categories=CategoryRepo(request=request).list(for_home=True)
    context['root_categories']=root_categories  

    sub_categories=[]
    for root_category in root_categories:
        cats=root_category.category_set.all()
        sub_categories.append(cats)
    context['sub_categories']=sub_categories 

    me_supplier=SupplierRepo(request=request).me
    me_customer=CustomerRepo(request=request).me
    context['market_navbar']=False
    if me_supplier is not None:
        context['market_navbar']=True
        context['me_supplier']=me_supplier
    if me_customer is not None:
        context['market_navbar']=True
        context['me_customer']=me_customer
        items_in_cart_count=0
        items_in_cart_count=me_customer.items_in_cart_count
        context['items_in_cart_count']=items_in_cart_count
        context.update(CartItemContext(request=request,customer=me_customer))
    tuman_view=False
    from utility.repo import ParameterRepo
    from phoenix.server_settings import CURRENCY,CURRENCY_TUMAN 
    param=param_repo.parameter(name="واحد پولی برای نمایش ( "+CURRENCY+" , "+CURRENCY_TUMAN+" )",default=CURRENCY)
    if param.value==CURRENCY_TUMAN:
        context['SHOW_TUMAN']=True
    context['LAYOUT_PARENT']=LAYOUT_PARENT

    
    parameter_repo=ParameterRepo(request=request,app_name=APP_NAME)

    contact_email=parameter_repo.parameter(name="ایمیل تماس با ما",default="ایمیل تماس با ما").value
    contact_tel=parameter_repo.parameter(name="تلفن تماس با ما",default="تلفن تماس با ما").value
    contact_mobile=parameter_repo.parameter(name="موبایل تماس با ما",default="موبایل تماس با ما").value
    contact_address=parameter_repo.parameter(name="آدرس تماس با ما",default="آدرس تماس با ما").value
        
    context['contact_email']=contact_email
    context['contact_tel']=contact_tel
    context['contact_mobile']=contact_mobile
    context['contact_address']=contact_address

    return context

def ProductContext(request,product,*args, **kwargs):
    context=PageContext(request=request,page=product)
     

    product_specifications=product.productspecification_set.all()
    product_specifications_s=json.dumps(ProductSpecificationSerializer(product_specifications,many=True).data)
    context['product_specifications']=product_specifications
    context['product_specifications_s']=product_specifications_s
     
    context['product']=product

 
     
    product_categories=product.category_set.all()
    product_categories_s=json.dumps(CategorySerializer(product_categories,many=True).data)
    context['product_categories_s']=product_categories_s

    return context
   
def SearchContext(request,search_for,*args, **kwargs):
    context={}
    WAS_FOUND=False

    products=ProductRepo(request=request).list(search_for=search_for)
    if len(products)>0:
        context['products']=products
        context['products_s']=json.dumps(ProductSerializer(products,many=True).data)
        WAS_FOUND=True

    suppliers=SupplierRepo(request=request).list(search_for=search_for)
    if len(suppliers)>0:
        context['suppliers']=suppliers
        context['suppliers_s']=json.dumps(SupplierSerializer(suppliers,many=True).data)
        WAS_FOUND=True


    categories=CategoryRepo(request=request).list(search_for=search_for)
    if len(categories)>0:
        context['categories']=categories
        from .serializers import CategorySerializer
        context['categories_s']=json.dumps(CategorySerializer(categories,many=True).data)
        WAS_FOUND=True


    if WAS_FOUND:
        context['WAS_FOUND']=WAS_FOUND
    return context

def CartItemContext(request,customer,*args, **kwargs):
    context={}
    cart_items=CartItemRepo(request=request).list(customer_id=customer.id)
    cart_items_s=json.dumps(CartItemSerializer(cart_items,many=True).data)
    context['cart_items']=cart_items
    context['cart_items_s']=cart_items_s
    context['cart_items_navbar_s']=cart_items_s
    return context

def AddMarketPersonContext(request):
    context=AddPersonAccountContext(request=request)
    regions=RegionRepo(request=request).list()
    context['regions']=regions
    customer_groups=CustomerGroupRepo(request=request).list()
    context['customer_groups']=customer_groups
    person_accounts=PersonAccountRepo(request=request).list()
    person_accounts_s=json.dumps(PersonAccountSerializer(person_accounts,many=True).data)
    context['person_accounts']=person_accounts
    context['person_accounts_s']=person_accounts_s
 



    return context

def AddSupplierContext(request,*args, **kwargs):
    if not request.user.has_perm(APP_NAME+".add_supplier"):
        return context
    context=AddMarketPersonContext(request=request)
    context['add_supplier_form']=AddSupplierForm()
    return context

def AddCustomerContext(request,*args, **kwargs): 
    if not request.user.has_perm(APP_NAME+".add_customer"):
        return {}
    context=AddMarketPersonContext(request=request) 
    context['add_customer_form']=AddCustomerForm()
    return context

def AddShipperContext(request,*args, **kwargs): 
    if not request.user.has_perm(APP_NAME+".add_shipper"):
        return {}
    context=AddMarketPersonContext(request=request) 
    context['add_shipper_form']=AddShipperForm()
    return context
       
def AddShopPackageContext(request,*args, **kwargs):
    context={}
    return context
    
def AddShopContext(request,*args, **kwargs):
 
    context={}
    context['add_shop_form']=AddShopForm()
    context['unit_names_for_add_shop_app']=(i[0] for i in UnitNameEnum.choices)
    context['unit_names_for_add_shop_app']=(i[0] for i in UnitNameEnum.choices) 
    context['regions_for_add_shop_app']=RegionRepo(request=request).list()
    context['groups_for_add_shop_app']=CustomerGroupRepo(request=request).list()
    return context


class IndexView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        context[WIDE_LAYOUT]=True
        
        context['NO_FILTER']=True
        
        products=ProductRepo(request=request).list(for_home=True)
        for product in products:
            primary_shop=ShopRepo(request=request).primary_shop(product)
            if primary_shop is None:
                product.available=False
            else:
                pass
                product.available=True
                product.unit_name=primary_shop.unit_name
                product.unit_price=primary_shop.unit_price*(100-primary_shop.discount_percentage)/100
           
        context['products']=products
        products_s=json.dumps(ProductWithPriceSerializer(products,many=True).data)
        context['products_s']=products_s

        product_groups=ProductGroupRepo(request=request).list(for_home=True,*args,**kwargs)
        context['product_groups']=product_groups


        categories=CategoryRepo(request=request).list(for_home=True)
        context['categories']=categories
        categories_s=json.dumps(CategorySerializer(categories,many=True).data)
        context['categories_s']=categories_s


        sliders=SliderRepo(request=request,app_name=APP_NAME).list()
        context['sliders']=sliders

        suppliers=SupplierRepo(request=request).list(for_home=True)
        context['suppliers']=suppliers
        suppliers_s=json.dumps(SupplierSerializer(suppliers,many=True).data)
        context['suppliers_s']=suppliers_s

        context['home_products']=products
        return render(request,TEMPLATE_ROOT+"index.html",context) 
 
 
class AboutView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        context[WIDE_LAYOUT]=True
        
        context['NO_FILTER']=True
        from utility.repo import ParameterRepo
        about_text=ParameterRepo(request=request,app_name=APP_NAME).parameter(name="متن درباره ما",default="متن درباره ما").value
         
        context['about_text']=about_text

        return render(request,TEMPLATE_ROOT+"about.html",context) 

 
class FAQView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        context[WIDE_LAYOUT]=True
        
        context['NO_FILTER']=True
        from utility.repo import ParameterRepo
        faq_text=ParameterRepo(request=request,app_name=APP_NAME).parameter(name="متن سوالات متداول",default="سوالات متداول").value
         
        context['faq_text']=faq_text

        return render(request,TEMPLATE_ROOT+"faq.html",context) 

 
class ContactView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        context[WIDE_LAYOUT]=True
        
        context['NO_FILTER']=True
        from utility.repo import ParameterRepo
        parameter_repo=ParameterRepo(request=request,app_name=APP_NAME)

        contact_location=parameter_repo.parameter(name="لوکیشن تماس با ما",default="لوکیشن تماس با ما").value
        context['contact_location']=contact_location

        return render(request,TEMPLATE_ROOT+"contact.html",context) 

   
class LinksView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request) 
        if request.user.is_authenticated and request.user.has_perm(APP_NAME+".add_supplier"):
            return render(request,"market/links.html",context)
        else: 
            mv=MessageView()
            context={}
            back_url = request.META.get('HTTP_REFERER')
            context['back_url'] = back_url
            context["title"]="خطا"
            context["color"]="danger"
            context["body"]="شما مجوز دسترسی ندارید."
            context["message"]={'title':'','body':''}
            return mv.get(request=request,**context)


class SearchView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        context['name3']="name 3333"
        phoenix_apps=context["phoenix_apps"]
        phoenix_apps=phoenix_apps 
         
        return render(request,TEMPLATE_ROOT+"search.html",context)

    def post(self,request,*args, **kwargs):
        from utility.constants import SUCCEED,FAILED
        
        result=FAILED
        search_for=''
        message=''
        log=1
        context=getContext(request=request) 
        context['WAS_FOUND']=False

        search_form=SearchForm(request.POST)
        if search_form.is_valid():
            log=2
            search_for=search_form.cleaned_data['search_for'] 
            result=SUCCEED
            WAS_FOUND=False
            SEARCH_IN_ALL_APPS=True
  
            
            
            products=ProductRepo(request=request).list(search_for=search_for)
            if len(products)>0:
                
                for product in products:
                    primary_shop=ShopRepo(request=request).primary_shop(product)
                    if primary_shop is not None:
                        product.available=True
                        product.unit_name=primary_shop.unit_name
                        product.unit_price=primary_shop.unit_price*(100-primary_shop.discount_percentage)/100
                    if primary_shop is None:
                        product.available=False
            
        

                context['products']=products
                context['products_s']=json.dumps(ProductWithPriceSerializer(products,many=True).data)
                WAS_FOUND=True


            categories=CategoryRepo(request=request).list(search_for=search_for)
            if len(categories)>0:
                context['categories']=categories
                from .serializers import CategorySerializer
                context['categories_s']=json.dumps(CategorySerializer(categories,many=True).data)
                WAS_FOUND=True
            suppliers=SupplierRepo(request=request).list(search_for=search_for)
            if len(suppliers)>0:
                context['suppliers']=suppliers
                from .serializers import SupplierSerializer
                context['suppliers_s']=json.dumps(SupplierSerializer(suppliers,many=True).data)
                WAS_FOUND=True


            if WAS_FOUND:
                context['WAS_FOUND']=WAS_FOUND
                    
                    
             
        context['message']=message
        context['search_for']=search_for
        context['log']=log
        context['result']=result
        if WAS_FOUND:
            context['WAS_FOUND']=WAS_FOUND
        # TEMPLATE_ROOT1='market/'
        return render(request, TEMPLATE_ROOT+"search.html",context)


class ProductsView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        products =ProductRepo(request=request).list(*args, **kwargs)
        context['products']=products
        products_s=json.dumps(ProductSerializer(products,many=True).data)
        context['products_s']=products_s
 
        context[WIDE_LAYOUT]=True
        return render(request,TEMPLATE_ROOT+"products.html",context) 
    

class CategoryView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        category_repo=CategoryRepo(request=request)
        category=category_repo.category(*args, **kwargs)
        from .models import breadcrumb
        breadcrumb= breadcrumb(category)
        context['breadcrumb']=breadcrumb
        context['category']=category
        from .serializers import CategorySerializer
        category_s=json.dumps(CategorySerializer(category,many=False).data)
        context['category_s']=category_s 


        if category is None:
            categories=category_repo.roots()
            context['category_id']=0
            products=[]
        else:
            categories=category_repo.list(parent_id=category.id)
            products=category.products.all()
            context['category_id']=category.id
            # leolog(all_childs_products=category.all_childs_products())

        context['categories']=categories
        categories_s=json.dumps(CategorySerializer(categories,many=True).data)
        context['categories_s']=categories_s
 


        for product in products:
            primary_shop=ShopRepo(request=request).primary_shop(product)
            if primary_shop is None:
                product.available=False
            else:
                product.discount_percentage=primary_shop.discount_percentage
                product.available=True
                product.unit_name=primary_shop.unit_name
                product.unit_price=primary_shop.unit_price*(100-primary_shop.discount_percentage)/100
                product.unit_price_=primary_shop.unit_price 
         
        

        context['products']=products
        products_s=json.dumps(ProductWithPriceSerializer(products,many=True).data)
        context['products_s']=products_s
        from accounting.views import CategorySpecificationSerializer
        category_specifications=category.specifications()
        context['category_specifications']=category_specifications
        leolog(sddsdsd=category_specifications[1].values())
        category_specifications_s=json.dumps(CategorySpecificationSerializer(category_specifications,many=True).data)
        context['category_specifications_s']=category_specifications_s

            
 
        return render(request,TEMPLATE_ROOT+"category.html",context)

    
class ProductView(View):
    def get(self,request,*args, **kwargs):
         
        context=getContext(request=request)
        product_repo=ProductRepo(request=request)
        product =product_repo.product(*args, **kwargs)
        context['product']=product

        
        category=product.category_set.first()
        if category is not None:
            from .models import breadcrumb
            breadcrumb= breadcrumb(category)
            context['breadcrumb']=breadcrumb

        context.update(ProductContext(request=request,product=product))
        context[WIDE_LAYOUT]=True
        primary_shop=ShopRepo(request=request).primary_shop(product=product)
        context['primary_shop']=primary_shop

        parameter_repo=ParameterRepo(request=request,app_name=APP_NAME)
        message_for_all_product_card=parameter_repo.parameter(name="پیغام برای همه محصولات",default="""با توجه به تفاوت رنگ در صفحه نمایش و واقعیت، ممکن است رنگ محصولات تا ۲۰٪ متغیر باشد""").value
        context['message_for_all_product_card']=message_for_all_product_card


        me_supplier=SupplierRepo(request=request).me
        me_customer=CustomerRepo(request=request).me
        shops=ShopRepo(request=request).list(product_id=product.id)
        if len(shops)>0:
            context['expand_shops']=True 

        if me_supplier is not None:
            context.update(AddShopContext(request=request))


        if me_customer is not None and len(shops)>0:
            context['add_cart_line_form']=AddCartLineForm()
 

        if len(shops)>0:
            shops_s=json.dumps(ShopSerializer(shops,many=True).data)
            context['shops']=shops
            context['shops_s']=shops_s

        related_products=product.related_pages.all()
        ids=[]
        for related_product in related_products:
            ids.append(related_product.id)
        related_products=product_repo.list(id__in=ids)

        context['related_products']=related_products

        return render(request,TEMPLATE_ROOT+"product.html",context) 


class ShopsView(View):
   def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        shops =ShopRepo(request=request).list(*args, **kwargs)
        context['shops']=shops
         

        shops_s=json.dumps(ShopSerializer(shops,many=True).data)
        context['shops']=shops
        context['shops_s']=shops_s

        if request.user.has_perm(APP_NAME+".add_shop"):
            context['add_shops_form']=AddShopsForm()
            context['suppliers']=SupplierRepo(request=request).list()
            context['groups']=CustomerGroupRepo(request=request).list()
            context['regions']=RegionRepo(request=request).list()
        TEMPLATE_ROOT1='market/'

        return render(request,TEMPLATE_ROOT1+"shops.html",context) 
     

class InvoicesView(View):
   def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        from accounting.views import InvoiceRepo,InvoiceSerializer
        invoices =InvoiceRepo(request=request).list(*args, **kwargs).order_by('-event_datetime')
        context['invoices']=invoices
         

        invoices_s=json.dumps(InvoiceSerializer(invoices,many=True).data)
        context['invoices']=invoices
        context['invoices_s']=invoices_s
 

        return render(request,TEMPLATE_ROOT+"invoices.html",context) 

     
class ExportShopsToExcelView(View):
    def post(self,request,*args, **kwargs):
        context={}
        ExportShopsToExcelForm_=ExportShopsToExcelForm(request.POST)
        if ExportShopsToExcelForm_.is_valid():
            cd=ExportShopsToExcelForm_.cleaned_data
            choices={}
            if not cd['group_id']==INDEX_FOR_ALL_CHOICES:
                choices['group_id']=cd['group_id']

            if not cd['region_id']==INDEX_FOR_ALL_CHOICES:
                choices['region_id']=cd['region_id'] 

            if not cd['supplier_id']==INDEX_FOR_ALL_CHOICES:
                choices['supplier_id']=cd['supplier_id']
                
            shops=ShopRepo(request=request).list(**choices)
            return export_to_excel(request=request,shops=shops,EXPORT_SHOPS=True)
    

def export_to_excel(request,*args, **kwargs):
    now=PersianCalendar().date
    date=PersianCalendar().from_gregorian(now)
    EXPORT_SHOPS=False
    if 'EXPORT_SHOPS' in kwargs:
        EXPORT_SHOPS=kwargs['EXPORT_SHOPS']

        
    shops=[]
    if 'shops' in kwargs:
        shops=kwargs['shops']



    if EXPORT_SHOPS:
        lines=[]
        for i,shop in enumerate(shops,start=1):
            line={
                'row':i,
                'id':shop.id,
                'supplier_id':shop.supplier.id,
                'supplier':shop.supplier.title,
                'product_id':shop.product.id,
                'product_barcode':shop.product.barcode,
                'product':shop.product.title,
                'group_id':shop.group.id,
                'group':shop.group.name,
                'region_id':shop.region.id,
                'region':shop.region.full_name,
                'quantity':shop.quantity,
                'unit_name':shop.unit_name,
                'discount_percentage':shop.discount_percentage,
                'unit_price':shop.unit_price,
                'start_date':PersianCalendar().from_gregorian(shop.start_date),
                'end_date':PersianCalendar().from_gregorian(shop.end_date),
            }
            lines.append(line)
        headers=['ردیف',
                'شناسه',
                'کد فروشنده',
                'فروشنده',
                'کد کالا',
                'بارکد کالا',
                'کالا',
                'کد گروه',
                'گروه',
                'کد منطقه',
                'منطقه',
                'تعداد',
                'واحد',
                'درصد تخفیف',
                'قیمت جزء',
                'تاریخ شروع',
                'تاریخ پایان',
        ]
        
        from .constants import EXCEL_SHOPS_DATA_START_ROW
        start_row=EXCEL_SHOPS_DATA_START_ROW
        if start_row>2:
            start_row-=1
        
        
        from utility.excel import ReportWorkBook,get_style
        report_work_book=ReportWorkBook(origin_file_name=f'market.xlsx')
        style=get_style(font_name='B Koodak',size=12,bold=False,color='FF000000',start_color='FFFFFF',end_color='FF000000')

        report_work_book.add_sheet(
            data=lines,
            start_row=start_row,
            table_has_header=False,
            table_headers=headers,
            style=style,
            sheet_name='shops',
            title='shops',
        )
        
    file_name=f"""Phoenix market {date.replace('/','').replace(':','')}.xlsx"""
    from django.http import HttpResponse
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    # response.AppendHeader("Content-Type", "application/vnd.ms-excel");
    response["Content-disposition"]=f"attachment; filename={file_name}"
    report_work_book.work_book.save(response)
    report_work_book.work_book.close()
    return response
   
     
class SuppliersView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        suppliers=SupplierRepo(request=request).list(*args,**kwargs)
        suppliers_s=json.dumps(SupplierSerializer(suppliers,many=True).data)
        context['suppliers']=suppliers
        context['suppliers_s']=suppliers_s
        context['LAYOUT_PARENT']=LAYOUT_PARENT
        
        context['SUPPLIERS_ACTIVE_LINK']=True
        if request.user.has_perm(APP_NAME+".add_supplier"):
            context.update(AddSupplierContext(request=request))
            
        TEMPLATE_ROOT1='market/'
        return render(request,TEMPLATE_ROOT1+"suppliers.html",context) 

     
class SupplierView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        supplier=SupplierRepo(request=request).supplier(force=True,*args,**kwargs)
        if supplier is None:
            mv=MessageView()
            mv.title="خطا"
            mv.body="فروشنده مورد نظر وجود ندارد."
            return mv.get(request=request)
        supplier_s=json.dumps(SupplierSerializer(supplier,many=False).data)
        context['supplier']=supplier
        context['supplier_s']=supplier_s
        if 'me_supplier' in kwargs:
            me_supplier=context['me_supplier']
            if me_supplier is not None and me_supplier.id==supplier.id:
                context['is_me_supplier']=True

        
        context['person_account']=supplier.person_account
        context['person']=supplier.person_account.person
        context['account']=supplier.person_account



        # menus =supplier.menu_set.all()
        # context['menus']=menus
        # menus_s=json.dumps(MenuSerializer(menus,many=True).data)
        # context['menus_s']=menus_s


        packages=PackageRepo(request=request).list(supplier_id=supplier.id)
        packages_s=json.dumps(PackageSerializer(packages,many=True).data)
        context['packages']=packages
        context['packages_s']=packages_s 

        
        shops=ShopRepo(request=request).list(supplier_id=supplier.id)
        shops_s=json.dumps(ShopSerializer(shops,many=True).data)
        context['shops']=shops
        context['shops_s']=shops_s

        
        shop_packages=ShopPackageRepo(request=request).list(supplier_id=supplier.id)
        shop_packages_s=json.dumps(ShopPackageSerializer(shop_packages,many=True).data)
        context['shop_packages']=shop_packages
        context['shop_packages_s']=shop_packages_s
        if len(shops)>0:
            context['expand_shops']=True
        TEMPLATE_ROOT1='market/'

        return render(request,TEMPLATE_ROOT1+"supplier.html",context) 

        
class SupplierAdminView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        supplier=SupplierRepo(request=request).supplier(force=True,*args,**kwargs)
        if supplier is None:
            mv=MessageView()
            mv.title="خطا"
            mv.body="فروشنده مورد نظر وجود ندارد."
            return mv.get(request=request)
        
        supplier_s=json.dumps(SupplierSerializer(supplier,many=False).data)
        context['supplier']=supplier
        context['supplier_s']=supplier_s
        context['person_account']=supplier.person_account
        context['person']=supplier.person_account.person
        context['account']=supplier.person_account


        if 'me_supplier' in kwargs:
            me_supplier=context['me_supplier']
            if me_supplier is not None and me_supplier.id==supplier.id:
                context['is_me_supplier']=True

        # menus =supplier.menu_set.all()
        # context['menus']=menus
        # menus_s=json.dumps(MenuSerializer(menus,many=True).data)
        # context['menus_s']=menus_s

        
        shops=ShopRepo(request=request).list(supplier_id=supplier.id)
        shops_s=json.dumps(ShopSerializer(shops,many=True).data)
        context['shops']=shops
        context['shops_s']=shops_s



        
        shop_packages=ShopPackageRepo(request=request).list(supplier_id=supplier.id)
        shop_packages_s=json.dumps(ShopPackageSerializer(shop_packages,many=True).data)
        context['shop_packages']=shop_packages
        context['shop_packages_s']=shop_packages_s
        if len(shops)>0:
            context['expand_shops']=True
        
        if request.user.has_perm(APP_NAME+".add_shop") or True:
            context['add_shops_form']=AddShopsForm()
            context['suppliers']=SupplierRepo(request=request).list()
            context['groups']=CustomerGroupRepo(request=request).list()
            context['regions']=RegionRepo(request=request).list()

        TEMPLATE_ROOT1='market/'
        return render(request,TEMPLATE_ROOT1+"supplier-admin.html",context) 

    
class ShopPackagesView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        shop_packages=ShopPackageRepo(request=request).list(*args,**kwargs)
        shop_packages_s=json.dumps(ShopPackageSerializer(shop_packages,many=True).data)
        context['shop_packages']=shop_packages
        context['shop_packages_s']=shop_packages_s
        
        if request.user.has_perm(APP_NAME+".add_shoppackage"):
            context.update(AddShopPackageContext(request=request))
        return render(request,TEMPLATE_ROOT+"shop-packages.html",context) 


class ShopPackageView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        shop_package=ShopPackageRepo(request=request).shop_package(*args,**kwargs)
        shop_package_s=json.dumps(ShopPackageSerializer(shop_package).data)
        context['shop_package']=shop_package
        context['shop_package_s']=shop_package_s


        shops=shop_package.shops.all()
        shops_s=json.dumps(ShopSerializer(shops,many=True).data)
        context['shops']=shops
        context['shops_s']=shops_s

        if 'me_supplier' in kwargs and context['me_supplier'] is not None:
            context.update(AddShopContext(request=request))
        return render(request,TEMPLATE_ROOT+"shop-package.html",context) 


class ShippersView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        shippers =ShipperRepo(request=request).list(*args, **kwargs)
        context['shippers']=shippers
        
        shippers_s=json.dumps(ShipperSerializer(shippers,many=True).data)
        context['shippers_s']=shippers_s
        if request.user.has_perm(APP_NAME+'.add_shipper'):
            context.update(AddShipperContext(request=request))
 
        return render(request,TEMPLATE_ROOT+"shippers.html",context) 
    
   
class ShipperView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        shipper =ShipperRepo(request=request).shipper(*args, **kwargs)
        context['shipper']=shipper
        
        shipper_s=json.dumps(ShipperSerializer(shipper,many=False).data)
        context['shipper_s']=shipper_s
 
 
        return render(request,TEMPLATE_ROOT+"shipper.html",context) 
    
    
class CustomerGroupView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        customer_group =CustomerGroupRepo(request=request).customer_group(*args, **kwargs)
        context['customer_group']=customer_group
        if customer_group is None:
            msg={}
            msg['title']='خطا'
            msg['body']='گروهی پیدا نشد.'
            mv=MessageView(**msg)
            return mv.get(request=request)   
        customer_group_s=json.dumps(CustomerGroupSerializer(customer_group,many=False).data)
        context['customer_group_s']=customer_group_s     
         
        customers=customer_group.customer_set.all()
        
        context['customers']=customers
        
        customers_s=json.dumps(CustomerSerializer(customers,many=True).data)
        context['customers_s']=customers_s
        
        return render(request,TEMPLATE_ROOT+"customer-group.html",context) 
  
    
class CustomersView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        customers =CustomerRepo(request=request).list(*args, **kwargs)
        context['customers']=customers
        context['CUSTOMERS_ACTIVE_LINK']=True
        customers_s=json.dumps(CustomerSerializer(customers,many=True).data)
        context['customers_s']=customers_s
        if request.user.has_perm(APP_NAME+'.add_customer'):
            context.update(AddCustomerContext(request=request))
        TEMPLATE_ROOT1="market/"
        return render(request,TEMPLATE_ROOT1+"customers.html",context) 


class CustomerView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        customer =CustomerRepo(request=request).customer(*args, **kwargs)
        context['customer']=customer
        if customer is None:
            msg={}
            msg['title']='خطا'
            msg['body']='خریداری پیدا نشد.'
            mv=MessageView(**msg)
            return mv.get(request=request)   
        customer_s=json.dumps(CustomerSerializer(customer,many=False).data)
        context['customer_s']=customer_s     
        cart_items=CartItemRepo(request=request).list(customer_id=customer.id)
        cart_items_s=json.dumps(CartItemSerializer(cart_items,many=True).data)
        context['cart_items']=cart_items     
        context['cart_items_s']=cart_items_s     


        TEMPLATE_ROOT1="market/"
 
        return render(request,TEMPLATE_ROOT1+"customer.html",context) 
     

class CartView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        customer =CustomerRepo(request=request).customer(*args, **kwargs)
        context['NO_FOOTER']=True
        context['NO_BANNER']=True
        context['NO_HEADER']=True
        context['customer']=customer
        if customer is None:
            msg={}
            title='خطا'
            body='خریداری پیدا نشد.'
            mv=MessageView(**msg)
            return mv.get(request=request,title=title,body=body)   
        customer_s=json.dumps(CustomerSerializer(customer,many=False).data)
        context['customer_s']=customer_s
 

        context['checkout_cart_form']=CheckoutCartForm()
        cart_items=[]
        if request.user.has_perm(APP_NAME+".view_cartitem"):
            cart_items=CartItemRepo(request=request).list(customer_id=customer.id)
        else:
            me_customer=CustomerRepo(request=request).me
            if me_customer is not None and customer.id==me_customer.id:
                cart_items=CartItemRepo(request=request).list(customer_id=customer.id)

        cart_items_s=json.dumps(CartItemSerializer(cart_items,many=True).data)
        context['cart_items']=cart_items
        context['cart_items_s']=cart_items_s
        context['cart_items_navbar_s']=cart_items_s
        TEMPLATE_ROOT1='market/'
        TEMPLATE_ROOT1=TEMPLATE_ROOT
        return render(request,TEMPLATE_ROOT1+"cart.html",context) 
       
       
class ShipView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        ship =ShipRepo(request=request).ship(*args, **kwargs)
        context[WIDE_LAYOUT]=False
        context['ship']=ship
        context.update(FinancialEventContext(request=request,financial_event=ship,*args, **kwargs))
        packages =ship.packages.all()

        context['packages']=packages
        packages_s=json.dumps(PackageSerializer(packages,many=True).data)
        context['packages_s']=packages_s
 

        return render(request,TEMPLATE_ROOT+"ship.html",context) 


class ShipsView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        ships =ShipRepo(request=request).list(*args, **kwargs)
        context[WIDE_LAYOUT]=False
        context['ships']=ships
        ships_s=json.dumps(ShipSerializer(ships,many=True).data)
        context['ships_for_ships_app']=ships_s

        return render(request,TEMPLATE_ROOT+"ships.html",context) 

       
class PackageView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        package =PackageRepo(request=request).package(*args, **kwargs)
        if package is None:
            mv=MessageView()
            mv.title='خطا'
            mv.body='بسته مورد نظر پیدا نشد.'
            return mv.get(request=request)
        context[WIDE_LAYOUT]=False
        context['package']=package
        from core.views import PageContext
        context.update(PageContext(request=request,page=package,*args, **kwargs))
        return render(request,TEMPLATE_ROOT+"package.html",context) 


class PackagesView(View):
    def get(self,request,*args, **kwargs):
        context=getContext(request=request)
        packages =PackageRepo(request=request).list(*args, **kwargs)
        context[WIDE_LAYOUT]=False
        context['packages']=packages
        packages_s=json.dumps(PackageSerializer(packages,many=True).data)
        context['packages_s']=packages_s
        return render(request,TEMPLATE_ROOT+"packages.html",context) 

   
class ProductGroupsView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        product_groups=ProductGroupRepo(request=request).list(*args,**kwargs)
        product_groups_s=json.dumps(ProductGroupSerializer(product_groups,many=True).data)
        context['product_groups']=product_groups
        context['product_groups_s']=product_groups_s
        context['LAYOUT_PARENT']=LAYOUT_PARENT
         
        if request.user.has_perm(APP_NAME+".add_product_group"):
            context['add_product_group_form']=AddProductGroupForm()
            
        TEMPLATE_ROOT1='paj/'
        return render(request,TEMPLATE_ROOT1+"product-groups.html",context) 

     
class ProductGroupView(View):
    def get(self,request,*args,**kwargs):
        context=getContext(request=request)
        product_group=ProductGroupRepo(request=request).product_group(force=True,*args,**kwargs)
        if product_group is None:
            mv=MessageView()
            mv.title="خطا"
            mv.body="گروه مورد نظر وجود ندارد."
            return mv.get(request=request)
        product_group_s=json.dumps(ProductGroupSerializer(product_group,many=False).data)
        context['product_group']=product_group
        context['product_group_s']=product_group_s
         
        
        products=product_group.products.all()
        

        
        for product in products:
            primary_shop=ShopRepo(request=request).primary_shop(product)
            if primary_shop is None:
                product.available=False
            else:
                product.discount_percentage=primary_shop.discount_percentage
                product.available=True
                product.unit_name=primary_shop.unit_name
                product.unit_price=primary_shop.unit_price*(100-primary_shop.discount_percentage)/100
                product.unit_price_=primary_shop.unit_price 
         
        

        context['products']=products
        products_s=json.dumps(ProductWithPriceSerializer(products,many=True).data)
        context['products_s']=products_s



  
        TEMPLATE_ROOT1='paj/'

        return render(request,TEMPLATE_ROOT1+"product-group.html",context) 

        