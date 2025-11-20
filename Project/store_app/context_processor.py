from .models import CartModel

def cart_item_count(request):
    count = 0
    user_id = request.session.get('user_id')
    if user_id:
        count = CartModel.objects.filter(user_id=user_id).count()
    return {'cart_count': count}
