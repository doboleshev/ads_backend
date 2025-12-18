from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

User = get_user_model()


class Command(BaseCommand):
    help = 'Создание суперпользователя с использованием email'

    def add_arguments(self, parser):
        parser.add_argument(
            '--email',
            type=str,
            help='Email адрес суперпользователя',
        )
        parser.add_argument(
            '--first-name',
            type=str,
            help='Имя суперпользователя',
        )
        parser.add_argument(
            '--last-name',
            type=str,
            help='Фамилия суперпользователя',
        )
        parser.add_argument(
            '--phone',
            type=str,
            help='Телефон суперпользователя',
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Пароль суперпользователя',
        )
        parser.add_argument(
            '--noinput',
            action='store_true',
            help='Не запрашивать ввод данных',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        email = options.get('email')
        first_name = options.get('first_name')
        last_name = options.get('last_name')
        phone = options.get('phone')
        password = options.get('password')
        noinput = options.get('noinput')

        if not noinput:
            if not email:
                email = input('Email: ')
            if not first_name:
                first_name = input('Имя: ')
            if not last_name:
                last_name = input('Фамилия: ')
            if not phone:
                phone = input('Телефон: ')
            if not password:
                from getpass import getpass
                password = getpass('Password: ')
                password_again = getpass('Password (again): ')
                if password != password_again:
                    self.stdout.write(self.style.ERROR('Пароли не совпадают'))
                    return

        if User.objects.filter(email=email).exists():
            self.stdout.write(self.style.ERROR(f'Пользователь с email {email} уже существует'))
            return

        try:
            user = User.objects.create_superuser(
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                phone=phone,
                role='admin'
            )
            self.stdout.write(self.style.SUCCESS(f'Суперпользователь {email} успешно создан'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Ошибка при создании суперпользователя: {e}'))
