from django.contrib import admin
from django.urls import path
from core import views  # import views จากแอป core
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("product/", views.product, name="product"),
    path("work/", views.work, name="work"),
    path("vdo/", views.vdo, name="vdo"),
    path("price/", views.price, name="price"),
]

# บรรทัดนี้สำคัญมากสำหรับการแสดงผลรูปภาพที่อัปโหลดผ่านหลังบ้าน
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
