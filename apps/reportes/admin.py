from django.contrib import admin
from .models import Inscrito
@admin.register(Inscrito)
class InscritoAdmin(admin.ModelAdmin):
    list_display = ("municipio_codigo", "creado_en")
    search_fields = ("municipio_codigo",)
    list_filter = ("municipio_codigo",)
