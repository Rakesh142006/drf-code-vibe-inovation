
from rest_framework import serializers
from .models import*

class user_serializers(serializers.Serializer):
    id=serializers.IntegerField(required=False)
    name=serializers.CharField(required=False)
    age=serializers.IntegerField(required=False)
    image=serializers.ImageField(required=False , allow_null = True)

    class Meta:
        models=user
        fields="_all_"
        
       
    def create(self, validated_data):
        return user.objects.create(**validated_data)

    def update(self, instance , validated_data):
        instance.name = validated_data('name',instance.name)
        instance.age = validated_data('age',instance.age)
        instance.image = validated_data('image',instance.image)
        instance.save()

        return instance