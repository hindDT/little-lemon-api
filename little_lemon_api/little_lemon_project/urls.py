from django.contrib import admin
from django.urls import path, include
from api.views_html import home

urlpatterns = [
    path('', home),  # static HTML
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]
