from rest_framework import serializers
from .models import  Parameter,Picture,Region,Slider


 
 
class SliderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Slider
        fields=['id','title','image','priority','get_edit_url','get_delete_url']
 
 
class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model=Region
        fields=['id','name','full_name','get_absolute_url','get_breadcrumb']

class PictureSerializer(serializers.ModelSerializer):
    class Meta:
        model=Picture
        fields=['id','name','app_name','description','image','get_edit_url','get_delete_url']

 
 
class ParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model=Parameter
        fields=['id','name','app_name','description','value','get_edit_url','get_delete_url']
