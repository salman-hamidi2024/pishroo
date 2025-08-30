from django.contrib import admin
from core.models import *
from django.utils.html import format_html
from django.contrib import admin
from .models import Product, ProductDetail, Product_Cover, Category

class ProductDetailInline(admin.StackedInline):
    model = ProductDetail
    can_delete = False
    extra = 1


# ویژگی‌ها (Attribute) در ادمین
class AttributeInline(admin.TabularInline):
    model = Attribute
    extra = 1


class ProductCoverInline(admin.TabularInline):
    model = Product_Cover
    extra = 1
    readonly_fields = ["preview"]

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 80px; height:auto;" />', obj.image.url)
        return "No Image"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [AttributeInline ,ProductDetailInline, ProductCoverInline]
    list_display = ("name", "category", "supplier", "stock", "created_at")
    list_filter = ("category", "supplier")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


# ثبت مدل ProductDetail (اختیاری)
@admin.register(ProductDetail)
class ProductDetailAdmin(admin.ModelAdmin):
    list_display = ('product', 'price')
    search_fields = ('product__name',)


class CategoryInline(admin.TabularInline):
    model = ChildCategory
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [CategoryInline]
    


admin.site.register(Warehouse)
admin.site.register(Supplier)
admin.site.register(Attribute)
admin.site.register(InventoryTransaction)
admin.site.register(Comment)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Invoice)
admin.site.register(Transaction)
admin.site.register(Address)


