from .models import *
from modeltranslation.translator import TranslationOptions,register

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(District)
class DistrictTranslationOptions(TranslationOptions):
    fields = ('district_name',)


@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('description',)