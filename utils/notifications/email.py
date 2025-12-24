# Импорт необходимых библиотек
from email.message import EmailMessage # Модуль для работы с почтой
import os  # Библиотека для работы с операционной системой и переменными окружения
from dotenv import load_dotenv  # Библиотека для загрузки переменных окружения из .env файла
from utils.logger import AppLogger  # Импорт собственного логгера для отслеживания работы
import smtplib # Библиотека для подключения к SMTP серверу для отправки письма (email)

load_dotenv()

class EmailNotificationSender:

    def __init__(self):
        """
        Инициализация отправки уведомлений по почте.

        Настраивает:
            - Систему логирования
            - SMTP-сервер
            - Логин для входа на почту
            - Пароль для отправки уведомления
        """
        # Инициализация логгера для отслеживания работы клиента
        self.logger = AppLogger()

        # Получение необходимых параметров из переменных окружения
        self.login = os.getenv("LOGIN_YANDEX")  # Логин для авторизации в почте Yandex
        self.password = os.getenv("YANDEX_APP_PASSWORD")  # Пароль приложения для отправки через IMAP
        self.mail_domain = os.getenv("MAIL_DOMAIN") # Домен для отправки сообщений

        # Проверка наличия логина
        if not all([self.login, self.password, self.mail_domain]):
            # Логирование критической ошибки
            self.logger.error("Missing email configuration in .env")
            # Вызов ошибки
            raise ValueError("Missing email configuration in .env")


        # Логирование успешной инициализации SMTP-серера
        self.logger.info("EmailNotificationSender initialized successfully")

    def send_notification(self, email_to: str, text: str):
        """
        Метод для отправки уведомления на почту.

        Args:
            email_to: Адрес получателя
            text: Текст уведомления

        Raises:
            SMTPAuthenticationError: Не правильный логин/пароль в .env файле
        """
        try:
            # Задаем заголовки, чтобы письмо не попало в спам
            message = EmailMessage()
            message["From"] = f"{self.login}@{self.mail_domain}" # От кого письмо
            message["To"] = email_to    # Кому отправлять письмо
            message["Subject"] = "Уведомление" # Заголовок письма
            message.set_content(text, charset="utf-8")   # Тело письма (текст)

            # Подключаемся к SMTP-серверу, указывая хост и порт
            with smtplib.SMTP_SSL("smtp.yandex.ru", 465) as server:
                server.login(self.login, self.password) # Логин и пароль для входа
                server.send_message(message) # Отправка сообщения

            # Логируем удачную отправку сообщения через почту
            self.logger.info(f"Уведомление отправлено на почту {email_to}")

        except smtplib.SMTPAuthenticationError:
            # Логируем ошибку аутентификации
            self.logger.error("SMTP аутентификация не удалась. Проверьте пароли приложений в почте.")
            # Возвращаем ошибку
            return "Не удалось авторизоваться по введенному логину и паролю. Проверьте пароли приложений на почте"
        except Exception as e:
            # Логируем ошибку при отправке email
            self.logger.error(f"Ошибка при отправке email: {e}")
            # Возвращаем ошибку
            return f"Ошибка при отправке email {e}"
