from django.contrib import admin
from .models import (
	Category,
	SideCategory,
	SizeGuide,
	Product,
	Sizes,
	Colors,
	ProductDetails,
	ProductImages,
	MaterialImages,
	MatrialFeature,
	CleaningTips,
	ProductMaterial,
	Comments,
	Discounted,
)


class ProductImagesInline(admin.TabularInline):
	model = ProductImages
	extra = 1


class ProductDetailsInline(admin.TabularInline):
	model = ProductDetails
	extra = 1


class ProductMaterialInline(admin.StackedInline):
	model = ProductMaterial
	can_delete = False
	verbose_name = 'Product Material'
	max_num = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ("title", "code", "gender", "Category", "side_category", "price", "final_price", "rating")
	search_fields = ("title", "code", "description", "short_description", "Category__title", "side_category__title")
	list_filter = ("gender", "Category", "side_category")
	inlines = (ProductDetailsInline, ProductImagesInline, ProductMaterialInline)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	list_display = ("title",)
	search_fields = ("title",)


@admin.register(SideCategory)
class SideCategoryAdmin(admin.ModelAdmin):
	list_display = ("title", "category")
	search_fields = ("title",)


@admin.register(SizeGuide)
class SizeGuideAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(Sizes)
class SizesAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(Colors)
class ColorsAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(ProductImages)
class ProductImagesAdmin(admin.ModelAdmin):
	list_display = ("product", "color")
	search_fields = ("product__title",)


@admin.register(MaterialImages)
class MaterialImagesAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(MatrialFeature)
class MatrialFeatureAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(CleaningTips)
class CleaningTipsAdmin(admin.ModelAdmin):
	list_display = ("title",)


@admin.register(ProductMaterial)
class ProductMaterialAdmin(admin.ModelAdmin):
	list_display = ("product",)
	filter_horizontal = ("images", "descriptions", "cleaning_tips")


@admin.register(Comments)
class CommentsAdmin(admin.ModelAdmin):
	list_display = ("product", "rating", "created_at")
	search_fields = ("product__title", "comment")
	list_filter = ("rating",)


@admin.register(Discounted)
class DiscountedAdmin(admin.ModelAdmin):
	list_display = ("product", "persentage", "active", "start_date", "end_date", "created_at")
	search_fields = ("product__title",)
	list_filter = ("active", "start_date", "end_date")
