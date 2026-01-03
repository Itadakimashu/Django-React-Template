from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.generic import TemplateView

# Create your views here.
class user_view(APIView):
    def get(self, request,format=None):
        return Response({"message": "User view is working!"})


class ReactAppView(TemplateView):
    template_name = 'index.html'
