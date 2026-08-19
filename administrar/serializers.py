# actividades/serializers.py
from rest_framework import serializers

class ActividadSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    titulo = serializers.CharField(max_length=200)
    descripcion = serializers.CharField()
    responsable = serializers.CharField(max_length=100)
    fecha_creacion = serializers.DateTimeField()