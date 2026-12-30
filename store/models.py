from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
    )
    name = models.CharField(max_length=160)
    compatibility = models.CharField(max_length=200, blank=True)
    tagline = models.CharField(
        max_length=180,
        blank=True,
        help_text="Optionnel : sinon généré automatiquement selon le produit.",
    )
    price = models.PositiveIntegerField()
    in_stock = models.BooleanField(default=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    image_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    badge = models.CharField(max_length=60, blank=True)
    whatsapp_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

    @property
    def display_image_url(self) -> str:
        if self.image_url:
            return self.image_url
        if self.image:
            name = str(self.image)
            if name.startswith(("http://", "https://")):
                return name
            return self.image.url
        return ""