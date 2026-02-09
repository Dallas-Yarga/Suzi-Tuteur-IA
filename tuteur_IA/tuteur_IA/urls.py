"""
URL configuration for tuteur_IA project.
"""
from django.contrib import admin
from django.urls import path, include
from intelligence import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API v1
    path('api/v1/', include('tuteur_IA.api_urls')),
    
    # Legacy routes (frontend actuel)
    path('', views.index, name='index'),
    path('ask/', views.ask, name='ask'),
    path('api/niveaux/', views.get_niveaux, name='get_niveaux'),
    path('api/subjects/', views.get_subjects, name='get_subjects'),
    path('api/classes/', views.get_classes, name='get_classes'),
    path('api/concepts/', views.get_concepts_list, name='get_concepts'),

    # Module CP (Kids)
    path('cp/', include('intelligence.cp_urls')),
    
    # Test Interface
    path('test-api/', views.api_test, name='api_test'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

