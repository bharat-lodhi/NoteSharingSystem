from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('',views.userhome),
    path('createnotes/',views.createnotes),
    path('logout1/',views.logout1),
    path('mynotes/',views.mynotes),
    path('category1/',views.category1),
    path('view_pdf/',views.view_pdf),
    path('download_pdf/',views.download_pdf),
    path('profile/',views.profile),
    path('update_profile/',views.update_profile),
    path('edit_notes/',views.edit_notes),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


