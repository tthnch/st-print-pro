from django.db import models


class Banner(models.Model):
    title = models.CharField("หัวข้อแบนเนอร์", max_length=200, blank=True)
    image = models.ImageField("รูปภาพแบนเนอร์", upload_to="banners/")
    link = models.URLField("ลิงก์ (ถ้ามี)", blank=True)

    def __str__(self):
        return self.title or f"Banner {self.id}"


class Product(models.Model):
    name = models.CharField("ชื่อสินค้า", max_length=255)
    image = models.ImageField("รูปสินค้า", upload_to="products/")
    description = models.TextField("รายละเอียด", blank=True)

    def __str__(self):
        return self.name


class PriceList(models.Model):
    title = models.CharField("ชื่อสินค้า/ประเภท", max_length=200)
    image = models.ImageField("รูปภาพตารางราคา", upload_to="prices/")
    order = models.PositiveIntegerField("ลำดับการแสดง", default=0)

    class Meta:
        ordering = ["order"]  # เรียงตามลำดับที่ตั้งไว้

    def __str__(self):
        return self.title


class ProductWork(models.Model):
    title = models.CharField("ชื่อหมวดหมู่ผลงาน", max_length=200)  # เช่น สติ๊กเกอร์
    order = models.PositiveIntegerField("ลำดับการแสดง", default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class ProductWorkImage(models.Model):
    product_work = models.ForeignKey(
        ProductWork, related_name="images", on_delete=models.CASCADE
    )
    image = models.ImageField("รูปภาพผลงาน", upload_to="product_works/")

    def __str__(self):
        return f"Image for {self.product_work.title}"


class ProductVideo(models.Model):
    # เชื่อมวิดีโอเข้ากับหมวดหมู่ผลงาน (หนึ่งหมวดหมู่มีได้หนึ่งหรือหลายวิดีโอ)
    product_work = models.ForeignKey(
        ProductWork,
        related_name="videos",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="หมวดหมู่ผลงาน",
    )
    title = models.CharField("ชื่อคลิปวิดีโอ", max_length=200)
    video_file = models.FileField("ไฟล์วิดีโอ", upload_to="videos/")
    order = models.PositiveIntegerField("ลำดับการแสดง", default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class WorkStep(models.Model):
    title = models.CharField("ชื่อขั้นตอน", max_length=100)
    icon = models.ImageField("ไอคอน", upload_to="steps/")
    description = models.TextField("รายละเอียดขั้นตอน (แสดงเมื่อคลิก)")
    qr_code = models.ImageField(
        "รูปภาพเพิ่มเติม/QR Code (ถ้ามี)", upload_to="steps/qr/", blank=True, null=True
    )
    link_url = models.URLField("ลิงก์ภายนอก (ถ้ามี)", blank=True, null=True)
    order = models.PositiveIntegerField("ลำดับ", default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title
