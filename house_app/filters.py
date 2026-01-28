from .models import Property
from django_filters import filterset


class PropertyFilter(filterset.FilterSet):
    class Meta:
        model = Property
        fields = {
            'price': ['gt, lt'],
            'city': ['exact'],
            'property_type': ['exact'],
            'room_number': ['exact'],
            'region': ['exact'],
            'district': ['exact'],
            'floor': ['exact'],
            'total_floors': ['exact'],
            'area': ['exact'],
            'condition': ['exact'],
        }