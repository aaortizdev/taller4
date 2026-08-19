from django.shortcuts import render


# actividades/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from firebase_admin import db
from .serializers import ActividadSerializer

class ActividadListCreateView(APIView):

    def get(self, request):
        ref = db.reference('actividades')
        actividades_data = ref.get()

        if not actividades_data:
            return Response([], status=status.HTTP_200_OK)
        actividades_list = []
        for key, value in actividades_data.items():
            value['id'] = key 
            actividades_list.append(value)

        serializer = ActividadSerializer(actividades_list, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ActividadSerializer(data=request.data)
        
        if serializer.is_valid():
            ref = db.reference('actividades')
            
            data_to_save = {
                'titulo': serializer.validated_data['titulo'],
                'descripcion': serializer.validated_data['descripcion'],
                'responsable': serializer.validated_data['responsable'],
                'fecha_creacion': serializer.validated_data['fecha_creacion'].isoformat()
            }
            
            new_ref = ref.push(data_to_save)
            
            # Preparamos la respuesta incluyendo el ID generado
            response_data = data_to_save.copy()
            response_data['id'] = new_ref.key
            
            return Response(response_data, status=status.HTTP_201_CREATED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
