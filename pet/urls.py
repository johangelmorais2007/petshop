from django.contrib import admin
from django.urls import path, include
from home import views as home
from patrocinador import views as patro
from caes import views as cao
from gato import views as gatos
from contato import views as contatos
from escolhadelogin import views as escolha
from homedeadocao import views as homedeadotar
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', home.home, name="home"),
    path('patrocinador/', patro.patrocinador, name="patrocinador"),
    path('caes/', cao.caes, name="caes"),
    path('gato/', gatos.gato, name="gato"),
    path('contato/', contatos.contato, name="contato"),
    path('escolhadelogin/',escolha.escolhadelogin, name ="escolhadelogin"),
    path('usarios/', include("usarios.urls")),
    path('homedeadocao/',homedeadotar.homedeadocao, name="homedeadocao"),
    path("adocao/", include("adocao.urls")),
    
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)