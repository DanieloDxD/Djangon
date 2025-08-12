from django.urls import path
from .views import SensoresList
from .views import BusquedaSensor
from .views import EliminarSensor
from .views import EditarSensor

urlpatterns = [
    path('Sensor/buscarTodos/', SensoresList.as_view()),
    path('Sensor/buscarId/<str:id>', BusquedaSensor.as_view()),
    path('Sensor/insertarDatos/', SensoresList.as_view()),
    path('Sensor/eliminar/<str:id>', EliminarSensor.as_view()),
    path('Sensor/editar/<str:id>', EditarSensor.as_view()),
]