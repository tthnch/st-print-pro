from django.contrib import admin
from .models import (
    Banner,
    Product,
    PriceList,
    ProductWork,
    ProductWorkImage,
    ProductVideo,
    WorkStep,
)


# ทำให้หน้าผลงาน (ProductWork) สามารถอัปโหลดรูปหลายรูปได้ในหน้าเดียว
class ProductWorkImageInline(admin.TabularInline):
    model = ProductWorkImage
    extra = 3


class ProductVideoInline(admin.TabularInline):  # เพิ่มวิดีโอแบบ Inline
    model = ProductVideo
    extra = 1


@admin.register(ProductWork)
class ProductWorkAdmin(admin.ModelAdmin):
    inlines = [ProductWorkImageInline, ProductVideoInline]  # ใส่ทั้งรูปและวิดีโอ


# ลงทะเบียน Model อื่นๆ ตามปกติ
admin.site.register(Banner)
admin.site.register(Product)
admin.site.register(PriceList)
admin.site.register(ProductVideo)
admin.site.register(WorkStep)
