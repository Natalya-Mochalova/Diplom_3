# Структура проекта

### tests/ - Тесты

 - test_main_functions.py - Тесты основных функций приложения
 - test_profile.py - Тесты личного кабинета
 - test_password_recovery.py - Тесты восстановления пароля
 - test_order_page.py - Тесты ленты заказов

### conftest.py - Фикстуры
### data.py - Константы
### requirements.txt - Зависимости
### helper.py - Вспомогательные функции
### locators/ - Классы с локаторами элементов
### pages/ - Классы Page Object Model
- base_page.py - базовый класс с общими методами
- main_page.py - методы главной страницы
- order_page.py - методы ленты заказов
- profile_page.py - методы личного кабинета
- recovery_password_page.py - методы восстановления пароля

##### Запуск тестов
pytest tests --alluredir=allure_results
##### Просмотр отчёта
allure serve allure_results