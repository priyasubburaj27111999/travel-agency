from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('packages/', views.packages_list, name='packages'),



    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('package/<int:id>/', views.package_detail, name='package_detail'),
    path('booking/<int:id>/', views.booking, name='booking'),

    path('accommodations/', views.accommodation_list, name='accommodations'),

    path('destinations/', views.destinations, name='destinations'),
    path('tours/<str:category>/', views.category_packages, name='category_packages'),

    path('tours/india/', views.india_tours, name='india_tours'),
    path('tour/<int:id>/', views.tour_detail, name='tour_detail'),
    path('support/', views.support, name='support'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
