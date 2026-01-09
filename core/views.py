from django.shortcuts import render
from .models import Banner, PriceList, ProductWork, ProductVideo, WorkStep


def home(request):
    banners = Banner.objects.all()
    # ส่งข้อมูลแบนเนอร์ไปที่หน้าแรก
    return render(request, "core/index.html", {"banners": banners})


def price(request):
    prices = PriceList.objects.all()
    return render(request, "core/price.html", {"prices": prices})


def product(request):
    # ดึงหมวดหมู่ผลงานพร้อมรูปภาพในหมวดนั้นๆ
    works = ProductWork.objects.prefetch_related("images").all()
    return render(request, "core/product.html", {"works": works})


def vdo(request):
    cat_id = request.GET.get("category_id")  # รับค่าจากลิงก์ ?category_id=...
    if cat_id:
        # ถ้ามีการส่ง ID มา ให้แสดงวิดีโอเฉพาะหมวดหมู่นั้น
        videos = ProductVideo.objects.filter(product_work_id=cat_id)
    else:
        # ถ้าไม่มี ให้แสดงวิดีโอทั้งหมด
        videos = ProductVideo.objects.all()

    return render(request, "core/vdo.html", {"videos": videos})


def work(request):
    # สำหรับหน้า Work ถ้าคุณต้องการใช้ข้อมูลจาก DB ในอนาคต (ถ้าไม่ใช้ก็ปล่อยว่างไว้ได้ครับ)
    steps = WorkStep.objects.all()
    return render(request, "core/work.html", {"steps": steps})
