import secrets
from django.db import models
from django.utils.text import slugify
from PIL import Image, ImageOps
from django.urls import reverse

# Create your models here.
class RickRollInfo(models.Model):
    code = models.CharField(blank=True, null=True, unique=True)
    title = models.CharField(max_length=300)
    description = models.TextField()
    image = models.ImageField(upload_to="thumbnails", blank=True, null=True)
    custom_message = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.code:
            clean_slug = slugify(self.title)
            random_hash = secrets.token_hex(4)
            self.code = f"{clean_slug}-{random_hash}"

            # Another option
            # timestamp = timezone.now().strftime("%Y%m%d%H%M%S")
            # self.code = f"{clean_slug}-{timestamp}"

        super().save(*args, **kwargs)
        if self.image:
            img = Image.open(self.image.path)
            img = ImageOps.exif_transpose(img)

            output_size = (1200, 630)
            img = ImageOps.contain(img, output_size)
            canvas = Image.new("RGB", output_size, (24, 24, 24))
            position = (
                (1200 - img.width) // 2, 
                (630 - img.height ) // 2
            )

            canvas.paste(img, position)
            canvas.save(self.image.path)


    
    def get_relative_url(self):
        return reverse('generated-url', args=[self.code])