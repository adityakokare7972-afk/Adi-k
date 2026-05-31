from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    def __str__(self): return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    base_image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)
    is_customizable = models.BooleanField(default=False)
    customization_extra_cost = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    def __str__(self): return self.title

class ProductVariant(models.Model):
    SIZE_CHOICES = [('S', 'Small'), ('M', 'Medium'), ('L', 'Large'), ('XL', 'Extra Large'), ('XXL', 'Double Extra Large')]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    size = models.CharField(max_length=3, choices=SIZE_CHOICES)
    color_name = models.CharField(max_length=50) 
    color_code = models.CharField(max_length=7) 
    stock = models.IntegerField(default=0)
    def __str__(self): return f"{self.product.title} - {self.color_name} - {self.size}"

class CustomDesignOrder(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    selected_size = models.CharField(max_length=5)
    selected_color = models.CharField(max_length=50)
    custom_text = models.CharField(max_length=100, blank=True, null=True)
    text_font = models.CharField(max_length=50, blank=True, null=True)
    text_color = models.CharField(max_length=20, blank=True, null=True)
    uploaded_logo = models.ImageField(upload_to='customer_designs/', blank=True, null=True)
    canvas_preview = models.ImageField(upload_to='canvas_previews/', blank=True, null=True)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    ordered_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"Custom Order #{self.id} - {self.product.title}"
