from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("animais/", views.lista_animais, name="lista_animais"),
    path("adotar/<int:animal_id>/", views.adotar, name="adotar"),
    path("adocoes/", views.minhas_adocoes, name="minhas_adocoes"),
    path("doar/", views.doar_animal, name="doar_animal"),  
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
