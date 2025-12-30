from django.db import models
import random
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

class Category(models.Model):
    title = models.CharField()
    description = models.TextField()

    def __str__(self):
        return self.title
    

class SideCategory(models.Model):
    title = models.CharField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


def generate_unique_code():
    while True:
        code = str(random.randint(100000, 999999))
        if not Product.objects.filter(code=code).exists():
            return code


class SizeGuide(models.Model):
    title = models.CharField
    size_guide = models.ImageField(upload_to='images/size_guide/')

    def __str__(self):
        return self.title


class Product(models.Model):
    title = models.CharField()
    code = models.CharField(
        max_length=6,
        unique=True,
        blank=True
    )

    GENDER_CHOICES = (
        ("male", "مردانه"),
        ("female", "زنانه"),
        ("unisex", "یونیسکس")
        )
    
    gender = models.CharField(choices=GENDER_CHOICES, default="unisex")
    price = models.IntegerField()
    rating = models.IntegerField(default=0)
    short_description = models.TextField()
    description = models.TextField()
    SizeGuide = models.ForeignKey(SizeGuide, on_delete=models.SET_NULL, null=True)

    # @property
    # def final_price(self):
    #     if hasattr(self, "discount") and self.discount.is_active:
    #         return self.discount.new_price
    #     return self.price

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_unique_code()
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title


class Sizes(models.Model):
    SIZE_CHOICES = (
        ("S",),
        ("M",),
        ("L",),
        ("XL",),
        ("XXL",),
        )
    title = models.CharField(choices=SIZE_CHOICES)

    def __str__(self):
        return self.title


class Colors(models.Model):
    title = models.CharField()

    def __str__(self):
        return self.title   


class ProductDetails(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    color = models.ForeignKey(Colors, on_delete=models.CASCADE, blank=True)
    size = models.ForeignKey(Sizes, on_delete=models.CASCADE, blank=True)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.product} - {self.color} - {self.size}"   



class ProductImages(models.Model):
    image = models.ImageField(upload_to='images/product_images/')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    color = models.ForeignKey(Colors, on_delete=models.CASCADE, blank=True)

    def __str__(self):
        return f"{self.product} - {self.color}"   


class MaterialImages(models.Model):
    title = models.CharField()
    image = models.ImageField(upload_to='images/material/')
    
    def __str__(self):
        return self.title  
    

class MatrialFeature(models.Model):
    title = models.CharField()
    description = models.TextField()

    def __str__(self):
        return self.title  


class CleaningTips(models.Model):
    title = models.CharField()
    image = models.ImageField(upload_to='images/cleaning_icon/')
    description = models.TextField()

    def __str__(self):
        return self.title
    

class ProductMaterial(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE)
    images = models.ManyToManyField(MaterialImages)
    descriptions = models.ManyToManyField(MatrialFeature)
    cleaning_tips = models.ManyToManyField(CleaningTips)

    def __str__(self):
        return f"{self.product} material"
    

class Comments(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    comment = models.TextField(blank=True)
    # user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=0,validators=[MaxValueValidator(5),MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('product', 'user')

    def __str__(self):
        return self.comment