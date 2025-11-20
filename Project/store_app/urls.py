from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('',views.Home,name="home"),
    path('products/',views.Products, name="products"),
    path('my-orders/',views.MyOrders, name="myorders"),
    path('place-order/', views.place_order, name='place_order'),
    path('contact-us/',views.ContactUs,name="contact-us"),
    path('cart/',views.Cart,name="cart"),
    path('add-to-cart/<int:product_id>/',views.AddToCart,name='add_to_cart'),
    path('cart/remove/<int:cart_item_id>/', views.RemoveFromCart, name='remove_from_cart'),
    path('login/',views.Login,name="login"),
    path('logout/',views.Logout,name='logout'),
    path('register/',views.Register,name="register"),
    path('/product_review/<int:product_id>/',views.ProductReview,name="product_review"),


    path('cart/update/<int:item_id>/', views.update_cart_quantity, name='update_cart_quantity'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)