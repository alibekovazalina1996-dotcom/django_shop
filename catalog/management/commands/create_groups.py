from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from catalog.models import Product


class Command(BaseCommand):
    help = 'Создает группу Модератор продуктов с нужными правами'

    def handle(self, *args, **kwargs):
        group, created = Group.objects.get_or_create(name='Модератор продуктов')
        
        content_type = ContentType.objects.get_for_model(Product)
        
        # Право на удаление
        delete_perm = Permission.objects.get(codename='delete_product', content_type=content_type)
        # Наше кастомное право
        unpublish_perm = Permission.objects.get(codename='can_unpublish_product', content_type=content_type)
        
        group.permissions.add(delete_perm, unpublish_perm)
        
        if created:
            self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" создана и настроена!'))
        else:
            self.stdout.write(self.style.SUCCESS('Группа "Модератор продуктов" уже существует. Права обновлены!'))