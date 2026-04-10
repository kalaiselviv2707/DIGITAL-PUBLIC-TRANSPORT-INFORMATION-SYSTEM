from django.urls import path
from . import views
from django.http import JsonResponse   # ✅ ADD THIS

urlpatterns = [
    path('', views.home, name='home'),

    # API test
    path('api/', lambda request: JsonResponse({"message": "API Working"})),

    # MongoDB APIs
    path('api/add_route/', views.add_route),
    path('api/add_feedback/', views.add_feedback),
]