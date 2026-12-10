from django.utils.translation import gettext as _

from django.db.models import TextChoices
from accounting.enums import UnitNameEnum
 
class SupplierGradeEnum(TextChoices):
    NEW='جدید',_('جدید')
    EXPEIENCED="با سابقه",_("با سابقه")
    CONFIRMED="تایید شده",_("تایید شده")    

class PackageStatusEnum(TextChoices):
    NEW='جدید',_('جدید')
    DELIVERED="تحویل شده",_("تحویل شده")
    SHIPPING="در حال حمل",_("در حال حمل")    
    PACKED="بسته بندی شده",_("بسته بندی شده")    
