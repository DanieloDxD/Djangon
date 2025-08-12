from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Sensor
from .serializers import SensorSerializer

# Obtener todos los datos
class SensoresList(APIView):
    def get(self, request):
        sensores = Sensor.objects.all()
        serializer = SensorSerializer(sensores, many=True)
        return Response(serializer.data)
    # Insertar datos
    def post(self, request):
        datos = request.data
        nuevo_sensor = Sensor.objects.create(
            temperatura=datos.get('temperatura'),
            humedad=datos.get('humedad')
        )
        serializer = SensorSerializer(nuevo_sensor)
        return Response(serializer.data)

# Eliminar datos
class EliminarSensor(APIView):
    def delete(self, request, id):
        sensor = Sensor.objects.get(id=id)
        sensor.delete()
        return Response({'mensaje': 'Sensor eliminado correctamente'})

# Obtener datos por Id
class BusquedaSensor(APIView):
    def get(self, request, id):
        sensor = Sensor.objects.get(id=id)
        serializer = SensorSerializer(sensor)
        return Response(serializer.data)

# Editar datos por Id
class EditarSensor(APIView):
    def put(self, request, id):
        sensor = Sensor.objects.get(id=id)
        datos = request.data

        if 'temperatura' in datos:
            sensor.temperatura = datos['temperatura']
        if 'humedad' in datos:
            sensor.humedad = datos['humedad']

        sensor.save()
        return Response({'mensaje': 'Sensor actualizado correctamente'})











