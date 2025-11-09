from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count
from django.utils.dateparse import parse_date
from .models import Inscrito

def mapa_inscritos(request):
    return render(request, "reportes/mapa_inscritos.html")

def api_inscritos(request):
    qs = Inscrito.objects.exclude(municipio_codigo__isnull=True).exclude(municipio_codigo="")
    desde = request.GET.get("desde")
    hasta = request.GET.get("hasta")
    if desde:
        d = parse_date(desde)
        if d: qs = qs.filter(creado_en__date__gte=d)
    if hasta:
        h = parse_date(hasta)
        if h: qs = qs.filter(creado_en__date__lte=h)
    agg = qs.values("municipio_codigo").annotate(inscritos=Count("*")).order_by()
    rows = [ { "code": (a["municipio_codigo"] or "").strip().zfill(5), "inscritos": int(a["inscritos"]) } for a in agg ]
    return JsonResponse({"rows": rows})
