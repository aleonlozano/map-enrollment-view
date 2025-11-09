# Mapa de inscritos por municipio de Colombia (Django + Leaflet)

Visualización tipo choropleth (por rangos) de inscritos a nivel municipal en Colombia.
El mapa consume un GeoJSON municipal estático y una API Django que agrega registros individuales por municipio_codigo (no se guardan totales; se calculan con GROUP BY).

Proyecto listo para correr localmente y para integrarse como módulo en un sistema Django.

⸻

Tabla de contenidos
- Arquitectura
- Stack / Tecnologías
- Estructura del proyecto
- Puesta en marcha (local / PyCharm)
- Endpoints
- Modelo de datos (demo) y adaptación a tabla real
- GeoJSON esperado
- UI (v9)
- Solución de problemas
- Despliegue & Postgres (opcional)
- Uso en PyCharm
- Próximos pasos
- Licencia

⸻

### Arquitectura

```DB (registros individuales) ──► /api/inscritos/  (JSON agregado por municipio_codigo)
                                      │
                                      ▼
     Frontend (Leaflet + JS) ◄── GeoJSON municipal (estático)
            │
            └─ Fusión en el navegador: asigna inscritos a cada feature por código DANE
```
> Join clave: GeoJSON.properties.MPIO_CDPMP ⇄ API.rows[i].code (código DANE a 5 dígitos con zfill(5)).

> Leyenda: 5 rangos por cuantiles (min, 20%, 40%, 60%, 80%, max).

> UX: bordes blancos finos; hover con resaltado negro; selección por clic; búsqueda por nombre de municipio.


⸻

### Stack
> Python ≥ 3.9

> Django 4.2 (por defecto SQLite; migrable a PostgreSQL/PostGIS)

> Leaflet 1.9.4 (CDN)

> HTML/CSS/JS vanilla + Inter (Google Fonts)

> GeoJSON municipal de Colombia (propiedad clave MPIO_CDPMP o MPIO_CCDGO)

> Fetch API para cargar GeoJSON y datos agregados

⸻

### Estructura del proyecto

```
django_mapa_v9/
├─ manage.py
├─ requirements.txt
├─ config/                     # settings, urls, wsgi/asgi
├─ apps/
│  └─ reportes/
│     ├─ models.py            # Inscrito (registros individuales: municipio_codigo)
│     ├─ views.py             # /mapa/ (vista) y /api/inscritos/ (JSON agregado)
│     ├─ urls.py
│     ├─ admin.py
│     ├─ templates/reportes/
│     │  └─ mapa_inscritos.html  # UI v9 (Leaflet)
│     └─ fixtures/inscritos_demo.json
└─ static/
   └─ geodata/colombia_municipios.geojson  # GeoJSON municipal (estático)
```

⸻

## Puesta en marcha (local / PyCharm)
	
### 1.	Crea y activa el entorno:
```python -m venv .venv```

> Windows (PowerShell): 
```.venv\Scripts\Activate.ps1```

>  macOS/Linux:
```source .venv/bin/activate```

### 2. Instala dependencias:

```pip install -r requirements.txt```

### 3. Configura el app en config/settings.py:

```
INSTALLED_APPS = [
    # ...
    "apps.reportes.apps.ReportesConfig",
]
```

Y verifica que exista apps/__init__.py (vacío).
	
### 4. Migra y carga datos de demo:

```
python manage.py makemigrations reportes
python manage.py migrate
python manage.py loaddata apps/reportes/fixtures/inscritos_demo.json
```

### 5. Ejecuta:

```python manage.py runserver```

Abre: http://127.0.0.1:8000/mapa/

⸻

### Endpoints

### 1) Vista del mapa

> GET /mapa/ → Renderiza templates/reportes/mapa_inscritos.html (Leaflet v9).

### 2) API de agregación

> GET /api/inscritos/?desde=YYYY-MM-DD&hasta=YYYY-MM-DD (opcional)

Respuesta

```
{
  "rows": [
    { "code": "11001", "inscritos": 24878 },
    { "code": "05001", "inscritos": 17433 }
  ]
}
```

### Prueba rápida:

curl http://127.0.0.1:8000/api/inscritos/


⸻


Licencia

Uso libre en proyectos internos. Atribuye a tu equipo según las políticas de tu organización.