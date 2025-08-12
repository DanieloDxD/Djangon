from rest_framework import serializers
from .models import Sensor

class SensorSerializer(serializers.Serializer):

    temperatura = serializers.IntegerField()
    humedad = serializers.IntegerField()
    create_at = serializers.DateTimeField(read_only=True)
    update_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        return Sensor(**validated_data).save()

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
