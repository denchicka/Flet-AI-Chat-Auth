from .email import EmailNotificationSender
from .telegram import TelegramNotificationSender


class NotificationService:

    def __init__(self):
        """
        Конструктор системы уведомлений.

        Инициализирует каналы для отправки уведомлений.
        """
        # Атрибут для отправки сообщения по Email
        self.email_sender = EmailNotificationSender()

        # Атрибут для отправки уведомления через Telegram
        self.telegram_sender = TelegramNotificationSender()

    async def send_notification(self, channel: str, recipient: str, message: str):
        """
        Метод для отправки уведомления по переданному каналу.

        Args:
            channel: Канал для отправки уведомления.
            recipient: Получатель уведомления
            message: Сообщение уведомления
        """
        if channel == "email":
            # Валидация почты
            if recipient.count("@") == 0:
                raise ValueError("Проверь валидность введенной почты")

            # email - синхронная отправка
            self.email_sender.send_notification(
                email_to=recipient,
                text=message
            )

        elif channel == "telegram":
            # Валидация Telegram ID
            if not recipient.isdigit():
                raise ValueError("Telegram chat_id должен быть числом")

            # telegram - асинхронна отправка
            await self.telegram_sender.send_notification(
                target_chat_id=int(recipient),
                message=message
            )

        else:
            raise ValueError(f"Unsupported notification channel: {channel}")
