from django.urls import include, path

from core.views import admin_logout, create_soggetto, delete_soggetto, get_titoli_by_sofferenza, home, lista_sofferenza, lista_soggetti_by_sofferenza,  rimuovi_sofferenza, sofferenza_create,  sofferenza_detail, soggetto_detail, update_sofferenza, update_soggetto,delete_titolo,update_titolo,create_titolo


urlpatterns = [
  
    path('sofferenze/', lista_sofferenza, name='sofferenze'),
    path('sofferenze/<int:oid>/delete/', rimuovi_sofferenza),
     path("sofferenze/create/", sofferenza_create),
    #path('sofferenze/<int:oid>/', sofferenza_detail),
    path('sofferenze/<int:oid>/', sofferenza_detail),   # GET
    path('sofferenze/<int:oid>/update/', update_sofferenza),
    path("titoli/sofferenza/<int:oid>/", get_titoli_by_sofferenza),
    path("titoli/create/", create_titolo),
    path("titoli/<int:oid>/update/", update_titolo),
    path("titoli/<int:oid>/delete/", delete_titolo),
    # PUT
    path("logout/", admin_logout),   # 👈 fuori admin (BEST PRACTICE)
    #path('sofferenze/<int:oid>/', update_sofferenza),
    path("", home),
    path(
    "sofferenze/<int:oid>/soggetti/",
    lista_soggetti_by_sofferenza
),
    # =========================
    # DETAIL (GET single)
    # =========================
    path("soggetti/<int:oid>/", soggetto_detail, name="soggetto_detail"),

    # =========================
    # CREATE
    # =========================
    path("soggetti/create/", create_soggetto, name="create_soggetto"),

    # =========================
    # UPDATE
    # =========================
    path("soggetti/<int:oid>/update/", update_soggetto, name="update_soggetto"),

    # =========================
    # DELETE
    # =========================
    path("soggetti/<int:oid>/delete/", delete_soggetto, name="delete_soggetto"),
    

    path("oidc/", include("mozilla_django_oidc.urls")),
    
    #path("api/", include("core.urls")),
]