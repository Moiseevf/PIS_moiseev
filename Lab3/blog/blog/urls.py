from django.contrib import admin
from django.urls import path
# Импортирую модуль views из моего приложения articles, чтобы получить доступ к функции archive.
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Добавляю новый маршрут. Пустая строка '' означает корневой URL сайта.
    # При переходе на главную страницу будет вызываться функция views.archive.
    # name='archive' - даю имя этому маршруту для удобства ссылок на него в будущем.
    path('', views.archive, name='archive'),
]