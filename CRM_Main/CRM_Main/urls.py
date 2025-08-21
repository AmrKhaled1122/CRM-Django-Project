
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('WebApp.urls'))
]


handler404 = 'WebApp.views.custom_page_not_found_view'

