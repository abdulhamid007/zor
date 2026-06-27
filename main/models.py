from django.db import models
import re

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    full_text = models.TextField(
        blank=True,
        help_text="Kitobning to'liq matni (o'qish uchun). Faqat o'zingiz yozgan yoki joylashtirishga huquqingiz bor matnni kiriting."
    )
    published_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    video_url = models.URLField(
        blank=True,
        null=True,
        help_text="YouTube havolasi (ixtiyoriy, agar fayl yuklamasangiz)"
    )
    video_file = models.FileField(
        upload_to='book_videos/',
        blank=True,
        null=True,
        help_text="Kompyuteringizdan video fayl yuklang (mp4 tavsiya etiladi)"
    )
    video_title = models.CharField(
        max_length=200,
        blank=True,
        help_text="Video uchun ko'rsatiladigan nom (bo'sh qolsa, kitob nomi ishlatiladi)"
    )
    audio_file = models.FileField(
        upload_to='book_audio/',
        blank=True,
        null=True,
        help_text="Kitobni tinglash uchun audio fayl (mp3)"
    )
    audio_title = models.CharField(
        max_length=200,
        blank=True,
        help_text="Audio uchun ko'rsatiladigan nom (bo'sh qolsa, kitob nomi ishlatiladi)"
    )

    def __str__(self):
        return self.title

    @property
    def video_embed_url(self):
        """YouTube havolasini iframe uchun mos 'embed' formatiga o'tkazadi."""
        if not self.video_url:
            return ""

        match = re.search(r"(?:v=|youtu\.be/|embed/)([0-9A-Za-z_-]{11})", self.video_url)
        if match:
            video_id = match.group(1)
            return f"https://www.youtube.com/embed/{video_id}"
        return self.video_url

    @property
    def display_video_title(self):
        return self.video_title or self.title

    @property
    def display_audio_title(self):
        return self.audio_title or self.title

    @property
    def has_video(self):
        return bool(self.video_file or self.video_url)

    @property
    def has_audio(self):
        return bool(self.audio_file)

    class Meta:
        ordering = ['-created_at']  # eng yangi kitob birinchi chiqsin
    



