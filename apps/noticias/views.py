from rest_framework.viewsets import ModelViewSet

from .models import Noticia
from .serializers import NoticiaSerializer

from apps.core.permissions import IsAdminOrReadOnly

class NoticiaViewSet(ModelViewSet):

    queryset = Noticia.objects.all()
    serializer_class = NoticiaSerializer
    permission_classes = [IsAdminOrReadOnly]
    