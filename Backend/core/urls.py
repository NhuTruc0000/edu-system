from django.contrib import admin
from django.urls import path, include
from drf_yasg import openapi
from django.conf import settings
from django.conf.urls.static import static
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from django.shortcuts import redirect

schema_view = get_schema_view(
    openapi.Info(
        title="Core Django API",
        default_version='v1',
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('', lambda request: redirect('docs/')),  # Trang chủ -> Swagger Docs
    path('admin/', admin.site.urls),
    path('api/', include("core.apps.engine.urls")),
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
