# Импорт необходимых библиотек и модулей
import flet as ft                               # Фреймворк для создания кроссплатформенных приложений с современным UI
from ui.auth_window import AuthenticationWindow # Окно авторизации


def main(page: ft.Page):
    """Точка входа в приложение/окна авторизации"""
    auth = AuthenticationWindow()   # Создание экземпляра окна авторизации
    auth.show(page)                 # Отображение окна авторизации


if __name__ == "__main__":
    ft.app(target=main)  # Запуск если файл запущен напрямую
