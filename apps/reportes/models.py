from django.db import models
class Inscrito(models.Model):
    municipio_codigo = models.CharField(max_length=10, db_index=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = "inscritos"
        indexes = [ models.Index(fields=["municipio_codigo"]) ]
    def __str__(self):
        return self.municipio_codigo
