from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse
from core.models import Testing
from core.serializers import TestingSerializer

@api_view(['GET', 'POST'])
def testing_view(request):
    """
    List all Testing objects or create new ones (supports single or bulk POST).
    """
    if request.method == 'POST':
        serializer = TestingSerializer(data=request.data, many=isinstance(request.data, list))
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    else:  # GET request
        testings = Testing.objects.all()
        serializer = TestingSerializer(testings, many=True)
        return Response(serializer.data)

@api_view(['GET'])
def testing_detail_view(request, id):
    """
    Retrieve a single Testing object by its ID.
    Handles "Not Found" gracefully.
    """
    try:
        testing = Testing.objects.get(id=id)
        serializer = TestingSerializer(testing)
        return JsonResponse(serializer.data)
    except Testing.DoesNotExist:
        return JsonResponse(
            {'error': f'Testing object with id={id} not found.'},
            status=404
        )

@api_view(['GET'])
def health(request):
    """
    Simple health check endpoint.
    """
    return Response({'message': 'OK'})