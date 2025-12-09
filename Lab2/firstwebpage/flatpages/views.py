# Импортирую функцию render из django.shortcuts.
# render - это удобная "обертка", которая упрощает процесс отправки HTML-страницы пользователю.
from django.shortcuts import render
# Импортирую модуль template для работы с шаблонами (хотя в данном случае render справляется сам).
from django import template

# Переписываю функцию home, чтобы она использовала шаблонизатор.
def home(request):
    # Функция render делает несколько вещей за меня:
    # 1. Загружает HTML-шаблон по указанному пути ('templates/static_handler.htm').
    # 2. Создает объект HttpResponse с правильным content_type ('text/html') и отрендеренным HTML в качестве тела.
    # 3. Возвращает этот объект.
    # Это предпочтительный способ работы с HTML-шаблонами в Django.
    # template = loader.get_template('templates/static_handler.htm') # 1. Загрузить шаблон
    # context = {} # 2. Подготовить контекст (пока пустой)
    # rendered_page = template.render(context, request) # 3. Отрендерить его
    # return HttpResponse(rendered_page) # 4. Вернуть как HttpResponse
    # Теперь функция render будет отрисовывать шаблон static_handler.html
    return render(request, 'templates/static_handler.html')