from django.contrib import admin
from django.conf.urls.static import static
from django.conf import settings
from django.urls import path

from tasks.views import home, task_list, task_detail, task_create


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('tasks/', task_list, name='task_list'),
    path('tasks/<int:pk>/', task_detail, name='task_detail'),
    path('tasks/create/', task_create, name='task_create'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
