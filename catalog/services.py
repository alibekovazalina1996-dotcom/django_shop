from django.core.cache import cache
from .models import Product

def get_products_by_category(category_id):
    # Ключ, как указано в задании
    cache_key = f'category_{category_id}'
    
    # Пытаемся взять данные из кеша
    products = cache.get(cache_key)
    
    if products is None:
        # Если в кеше пусто — идем в базу
        products = list(Product.objects.filter(category_id=category_id))
        # Сохраняем в Redis на 15 минут (900 секунд)
        cache.set(cache_key, products, 60 * 15)
        
    return products