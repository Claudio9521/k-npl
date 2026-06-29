
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db import connection, transaction

def clean(value):
    if isinstance(value, (bytes, bytearray)):
        return int.from_bytes(value, "little")
    return value
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def sofferenza_detail(request, oid):

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT * FROM sofferenza WHERE oid = %s
        """, [oid])

        row = cursor.fetchone()
        columns = [col[0] for col in cursor.description]

        if not row:
            return Response({}, status=404)

        return Response(dict(zip(columns, row)))
@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_sofferenza(request, oid):

    data = request.data

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE sofferenza
            SET ndg=%s,
                stato=%s,
                originator=%s,
                note=%s,
                tipo_credito=%s,
                totale_credito=%s
            WHERE oid=%s
        """, [
            data.get("ndg"),
            data.get("stato"),
            data.get("originator"),
            data.get("note"),
            data.get("tipo_credito"),
            data.get("totale_credito"),
            oid
        ])

    return Response({"message": "updated"})
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def sofferenza_create(request):
    data = request.data

    with connection.cursor() as cursor:
        try:
            # 🔒 blocca scritture sulla tabella
            cursor.execute("LOCK TABLES sofferenza WRITE")

            cursor.execute("SELECT COALESCE(MAX(oid), 0) + 1 FROM sofferenza")
            new_oid = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO sofferenza
                (oid, ndg, stato, originator, note, tipo_credito, totale_credito)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, [
                new_oid,
                data.get("ndg"),
                data.get("stato"),
                data.get("originator"),
                data.get("note"),
                data.get("tipo_credito"),
                data.get("totale_credito")
            ])

        finally:
            # 🔓 sempre sbloccare
            cursor.execute("UNLOCK TABLES")

    return Response({
        "message": "created",
        "oid": new_oid
    })
"""
@api_view(["GET", "PUT"])
@permission_classes([IsAuthenticated])
def sofferenza_detail(request, oid):

    cursor = connection.cursor()

    if request.method == "GET":
        cursor.execute("SELECT * FROM sofferenza WHERE oid = %s", [oid])
        columns = [col[0] for col in cursor.description]
        row = cursor.fetchone()

        if not row:
            return Response({}, status=404)

        return Response(dict(zip(columns, row)))

    if request.method == "PUT":
        data = request.data

        cursor.execute(
            UPDATE sofferenza
            SET ndg=%s, stato=%s, originator=%s, note=%s,
                tipo_credito=%s, totale_credito=%s
            WHERE oid=%s
        , [
            data.get("ndg"),
            data.get("stato"),
            data.get("originator"),
            data.get("note"),
            data.get("tipo_credito"),
            data.get("totale_credito"),
            oid
        ])

        return Response({"message": "updated"}) 
        """
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def lista_sofferenza(request):

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM sofferenza")

    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    result = [
    {columns[j]: rows[i][j] for j in range(len(columns))}
    for i in range(len(rows))
    ]

    return Response(result)








            # =========================
            # 1. LIVELLO PROFONDO LOTTO
            # =========================

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def rimuovi_sofferenza(request, oid):

    with connection.cursor() as cursor:

        # 🔥 DISABILITA FK (STESSA TRANSAZIONE)
        cursor.execute("SET FOREIGN_KEY_CHECKS=0")

        try:
            cursor.execute("DELETE FROM sofferenza WHERE oid=%s", [oid])

        finally:
            # 🔥 RIABILITA SEMPRE
            cursor.execute("SET FOREIGN_KEY_CHECKS=1")

    return Response({"message": "ok"})

#soggetto
#==============================
#==============================



# =========================
# UTILS
# =========================

def row_to_dict(cursor, row):
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns, row))


# =========================
# LISTA SOGGETTI
# =========================

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def lista_soggetti_by_sofferenza(request, oid):

    with connection.cursor() as cursor:

        cursor.execute("""
    SELECT s.*
    FROM ruolo r
    INNER JOIN soggetto s
        ON CAST(s.oid AS UNSIGNED) = CAST(r.soggetto_oid AS UNSIGNED)
    WHERE r.sofferenza_oid = %s
""", [oid])

        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

        result = [
            dict(zip(columns, row))
            for row in rows
        ]

    return Response(result)


# =========================
# DETAIL
# =========================

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def soggetto_detail(request, oid):

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT * FROM soggetto WHERE oid = %s",
            [oid]
        )
        row = cursor.fetchone()

        if not row:
            return Response({}, status=404)

        return Response(row_to_dict(cursor, row))


# =========================
# CREATE
# =========================
from django.db import connection
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_soggetto(request):

    data = request.data
    sofferenza_oid = data.get("sofferenza_oid")

    with connection.cursor() as cursor:

        try:
            # 🔒 BLOCCA TABELLE (ANTI CONCORRENZA)
            cursor.execute("LOCK TABLES soggetto WRITE, ruolo WRITE")

            # =========================
            # SOGGETTO OID
            # =========================
            cursor.execute("SELECT COALESCE(MAX(oid), 0) + 1 FROM soggetto")
            new_oid = cursor.fetchone()[0]

            # =========================
            # INSERT SOGGETTO
            # =========================
            cursor.execute("""
                INSERT INTO soggetto (
                    oid,
                    nominativo,
                    nome,
                    cognome,
                    partita_iva,
                    codice_fiscale,
                    sesso,
                    data_nascita,
                    indirizzo,
                    civico,
                    cap,
                    forma_giuridica_oid,
                    natura_giuridica_oid,
                    ragione_sociale,
                    comuni_oid,
                    comuni_oid_2,
                    estero,
                    comune_estero_oid,
                    telefono,
                    cellulare,
                    tel_lavoro,
                    fax,
                    email,
                    data_visura,
                    fallibile,
                    info_commerciali,
                    data_info_commerciali,
                    note,
                    beni_immobili,
                    importo_beni_immobili,
                    transazioni_pregresse,
                    importo_transazioni_pregresse,
                    totale_segnalato,
                    tot_segnalato_ipotecario,
                    tot_nostro_segnalato,
                    totale_nostro_segnalato_ipotec,
                    professione_oid,
                    attivita_oid,
                    societa_attiva,
                    data_ultimo_bilancio,
                    num_dipendenti,
                    motivo_crisi,
                    accordo_ristrutturazione,
                    pendenti_revocatorie,
                    data_fine_attivita,
                    tipo_indirizzo_oid,
                    localita,
                    old_oid,
                    pec,
                    provincia,
                    regione,
                    deceduto,
                    emolumenti_mensili,
                    utili_perdita,
                    stato_impresa,
                    note_2,
                    stato_attivita_oid,
                    erede,
                    quota_possesso,
                    foglio,
                    particella,
                    sub,
                    avvocato,
                    email_avvocato,
                    telefono_avvocato,
                    pec_avvocato,
                    titolarita_oid,
                    titolo_origine_oid,
                    codice_cliente
                )
                VALUES (""" + ",".join(["%s"] * 69) + """)
            """, [
                new_oid,
                data.get("nominativo"),
                data.get("nome"),
                data.get("cognome"),
                data.get("partita_iva"),
                data.get("codice_fiscale"),
                data.get("sesso"),
                data.get("data_nascita"),
                data.get("indirizzo"),
                data.get("civico"),
                data.get("cap"),
                data.get("forma_giuridica_oid"),
                data.get("natura_giuridica_oid"),
                data.get("ragione_sociale"),
                data.get("comuni_oid"),
                data.get("comuni_oid_2"),
                data.get("estero"),
                data.get("comune_estero_oid"),
                data.get("telefono"),
                data.get("cellulare"),
                data.get("tel_lavoro"),
                data.get("fax"),
                data.get("email"),
                data.get("data_visura"),
                data.get("fallibile"),
                data.get("info_commerciali"),
                data.get("data_info_commerciali"),
                data.get("note"),
                data.get("beni_immobili"),
                data.get("importo_beni_immobili"),
                data.get("transazioni_pregresse"),
                data.get("importo_transazioni_pregresse"),
                data.get("totale_segnalato"),
                data.get("tot_segnalato_ipotecario"),
                data.get("tot_nostro_segnalato"),
                data.get("totale_nostro_segnalato_ipotec"),
                data.get("professione_oid"),
                data.get("attivita_oid"),
                data.get("societa_attiva"),
                data.get("data_ultimo_bilancio"),
                data.get("num_dipendenti"),
                data.get("motivo_crisi"),
                data.get("accordo_ristrutturazione"),
                data.get("pendenti_revocatorie"),
                data.get("data_fine_attivita"),
                data.get("tipo_indirizzo_oid"),
                data.get("localita"),
                data.get("old_oid"),
                data.get("pec"),
                data.get("provincia"),
                data.get("regione"),
                data.get("deceduto"),
                data.get("emolumenti_mensili"),
                data.get("utili_perdita"),
                data.get("stato_impresa"),
                data.get("note_2"),
                data.get("stato_attivita_oid"),
                data.get("erede"),
                data.get("quota_possesso"),
                data.get("foglio"),
                data.get("particella"),
                data.get("sub"),
                data.get("avvocato"),
                data.get("email_avvocato"),
                data.get("telefono_avvocato"),
                data.get("pec_avvocato"),
                data.get("titolarita_oid"),
                data.get("titolo_origine_oid"),
                data.get("codice_cliente")
            ])

            # =========================
            # RUOLO (tabella ponte)
            # =========================
            if sofferenza_oid:

                cursor.execute("SELECT COALESCE(MAX(oid), 0) + 1 FROM ruolo")
                ruolo_oid = cursor.fetchone()[0]

                cursor.execute("""
                    INSERT INTO ruolo (
                        oid,
                        soggetto_oid,
                        sofferenza_oid
                    )
                    VALUES (%s, %s, %s)
                """, [ruolo_oid, new_oid, sofferenza_oid])

        finally:
            # 🔓 SBLOCCA SEMPRE
            cursor.execute("UNLOCK TABLES")

    return Response({
        "message": "created",
        "oid": new_oid
    })


# =========================
# UPDATE (MINIMO - CONSIGLIATO AMPLIARE SOLO CAMPI NECESSARI)
# =========================

@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_soggetto(request, oid):

    data = request.data
    sofferenza_oid = data.get("sofferenza_oid")

    with connection.cursor() as cursor:

        

        cursor.execute("""
    UPDATE soggetto
    SET nominativo=%s,
        nome=%s,
        cognome=%s,
        email=%s,
        telefono=%s,
        indirizzo=%s,
        cap=%s,
        provincia=%s,
        regione=%s,
        note=%s,
        codice_fiscale=%s
    WHERE oid=%s
""", [
    data.get("nominativo"),
    data.get("nome"),
    data.get("cognome"),
    data.get("email"),
    data.get("telefono"),
    data.get("indirizzo"),
    data.get("cap"),
    data.get("provincia"),
    data.get("regione"),
    data.get("note"),
    data.get("codice_fiscale"),   # 👈 AGGIUNTO
    oid
])

    print("ROW COUNT UPDATED:", cursor.rowcount)

        # 2️⃣ UPDATE ruolo (tab ponte)
    if sofferenza_oid:
        cursor.execute("""
                UPDATE ruolo
                SET sofferenza_oid=%s
                WHERE soggetto_oid=%s
            """, [sofferenza_oid, oid])

    return Response({"message": "updated"})


# =========================
# DELETE
# =========================

@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_soggetto(request, oid):

    with connection.cursor() as cursor:

        # 🔥 DISABILITA FK (ATTENZIONE: vale per tutta la sessione DB)
        cursor.execute("SET FOREIGN_KEY_CHECKS=0")

        try:
            # opzionale ma consigliato: cancella anche figli "sporchi"
            cursor.execute("DELETE FROM ruolo WHERE soggetto_oid=%s", [oid])

            cursor.execute("DELETE FROM soggetto WHERE oid=%s", [oid])

        finally:
            # 🔥 RIABILITA SEMPRE
            cursor.execute("SET FOREIGN_KEY_CHECKS=1")

    return Response({"message": "ok"})
 
 
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_titoli_by_sofferenza(request, oid):

    with connection.cursor() as cursor:

        cursor.execute("""
            SELECT *
            FROM titolo
            WHERE sofferenza_oid = %s
            ORDER BY oid
        """, [oid])

        columns = [col[0] for col in cursor.description]

        result = [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

    return Response(result)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_titolo(request):

    data = request.data

    with connection.cursor() as cursor:

        # lock per evitare collisioni sugli oid
        cursor.execute("LOCK TABLES titolo WRITE")

        try:
            cursor.execute("""
                SELECT COALESCE(MAX(oid),0) + 1
                FROM titolo
            """)
            new_oid = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO titolo (
                    oid,
                    ndg,
                    codice,
                    gbv,
                    data_gbv,
                    note,
                    base_escutibile,
                    data_base_escutibile,
                    ipotecario_chiro,
                    cappatura_ipoteca,
                    sofferenza_oid,
                    tipologia_mutuo_oid,
                    numero_titolo,
                    credito_lordo,
                    interessi_gbv,
                    spese_gbv,
                    titolo_esecutivo,
                    esecutivo,
                    opposizione,
                    azione_oid,
                    forma_tecnica,
                    prezzo_di_cessione,
                    capitale_a_scadere,
                    capitale_scaduto,
                    interessi_di_mora,
                    quota_pool,
                    tipo_mutuo_oid,
                    gbv_aggiornato,
                    macrotipologia,
                    capp_ipoteca,
                    titolo_opposizione,
                    old_oid,
                    gestione_confidi,
                    percentuale_confidi,
                    llp,
                    interessi_legali,
                    azione_oid_2,
                    azione_oid_3,
                    importo_precetto,
                    data_precetto,
                    interessi,
                    importo_liquidato,
                    importo_da_recuperare,
                    data_liquidazione,
                    importo_recuperato,
                    gbv_aggiornato_fase_1,
                    gbv_aggiornato_fase_2,
                    fase_1_conclusa,
                    fase_2_conclusa,
                    principale
                )
                VALUES (
                    """ + ",".join(["%s"] * 50) + """
                )
            """, [
                new_oid,
                data.get("ndg"),
                data.get("codice"),
                data.get("gbv"),
                data.get("data_gbv"),
                data.get("note"),
                data.get("base_escutibile"),
                data.get("data_base_escutibile"),
                data.get("ipotecario_chiro"),
                data.get("cappatura_ipoteca"),
                data.get("sofferenza_oid"),
                data.get("tipologia_mutuo_oid"),
                data.get("numero_titolo"),
                data.get("credito_lordo"),
                data.get("interessi_gbv"),
                data.get("spese_gbv"),
                data.get("titolo_esecutivo"),
                data.get("esecutivo"),
                data.get("opposizione"),
                data.get("azione_oid"),
                data.get("forma_tecnica"),
                data.get("prezzo_di_cessione"),
                data.get("capitale_a_scadere"),
                data.get("capitale_scaduto"),
                data.get("interessi_di_mora"),
                data.get("quota_pool"),
                data.get("tipo_mutuo_oid"),
                data.get("gbv_aggiornato"),
                data.get("macrotipologia"),
                data.get("capp_ipoteca"),
                data.get("titolo_opposizione"),
                data.get("old_oid"),
                data.get("gestione_confidi"),
                data.get("percentuale_confidi"),
                data.get("llp"),
                data.get("interessi_legali"),
                data.get("azione_oid_2"),
                data.get("azione_oid_3"),
                data.get("importo_precetto"),
                data.get("data_precetto"),
                data.get("interessi"),
                data.get("importo_liquidato"),
                data.get("importo_da_recuperare"),
                data.get("data_liquidazione"),
                data.get("importo_recuperato"),
                data.get("gbv_aggiornato_fase_1"),
                data.get("gbv_aggiornato_fase_2"),
                data.get("fase_1_conclusa"),
                data.get("fase_2_conclusa"),
                data.get("principale")
            ])

        finally:
            cursor.execute("UNLOCK TABLES")

    return Response({
        "message": "created",
        "oid": new_oid
    })
    
@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def update_titolo(request, oid):

    data = request.data

    with connection.cursor() as cursor:

        cursor.execute("""
            UPDATE titolo
            SET
                ndg=%s,
                codice=%s,
                gbv=%s,
                data_gbv=%s,
                note=%s,
                base_escutibile=%s,
                data_base_escutibile=%s,
                ipotecario_chiro=%s,
                cappatura_ipoteca=%s,
                sofferenza_oid=%s,
                tipologia_mutuo_oid=%s,
                numero_titolo=%s,
                credito_lordo=%s,
                interessi_gbv=%s,
                spese_gbv=%s,
                titolo_esecutivo=%s,
                esecutivo=%s,
                opposizione=%s,
                azione_oid=%s,
                forma_tecnica=%s,
                prezzo_di_cessione=%s,
                capitale_a_scadere=%s,
                capitale_scaduto=%s,
                interessi_di_mora=%s,
                quota_pool=%s,
                tipo_mutuo_oid=%s,
                gbv_aggiornato=%s,
                macrotipologia=%s,
                capp_ipoteca=%s,
                titolo_opposizione=%s,
                old_oid=%s,
                gestione_confidi=%s,
                percentuale_confidi=%s,
                llp=%s,
                interessi_legali=%s,
                azione_oid_2=%s,
                azione_oid_3=%s,
                importo_precetto=%s,
                data_precetto=%s,
                interessi=%s,
                importo_liquidato=%s,
                importo_da_recuperare=%s,
                data_liquidazione=%s,
                importo_recuperato=%s,
                gbv_aggiornato_fase_1=%s,
                gbv_aggiornato_fase_2=%s,
                fase_1_conclusa=%s,
                fase_2_conclusa=%s,
                principale=%s
            WHERE oid=%s
        """, [
            data.get("ndg"),
            data.get("codice"),
            data.get("gbv"),
            data.get("data_gbv"),
            data.get("note"),
            data.get("base_escutibile"),
            data.get("data_base_escutibile"),
            data.get("ipotecario_chiro"),
            data.get("cappatura_ipoteca"),
            data.get("sofferenza_oid"),
            data.get("tipologia_mutuo_oid"),
            data.get("numero_titolo"),
            data.get("credito_lordo"),
            data.get("interessi_gbv"),
            data.get("spese_gbv"),
            data.get("titolo_esecutivo"),
            data.get("esecutivo"),
            data.get("opposizione"),
            data.get("azione_oid"),
            data.get("forma_tecnica"),
            data.get("prezzo_di_cessione"),
            data.get("capitale_a_scadere"),
            data.get("capitale_scaduto"),
            data.get("interessi_di_mora"),
            data.get("quota_pool"),
            data.get("tipo_mutuo_oid"),
            data.get("gbv_aggiornato"),
            data.get("macrotipologia"),
            data.get("capp_ipoteca"),
            data.get("titolo_opposizione"),
            data.get("old_oid"),
            data.get("gestione_confidi"),
            data.get("percentuale_confidi"),
            data.get("llp"),
            data.get("interessi_legali"),
            data.get("azione_oid_2"),
            data.get("azione_oid_3"),
            data.get("importo_precetto"),
            data.get("data_precetto"),
            data.get("interessi"),
            data.get("importo_liquidato"),
            data.get("importo_da_recuperare"),
            data.get("data_liquidazione"),
            data.get("importo_recuperato"),
            data.get("gbv_aggiornato_fase_1"),
            data.get("gbv_aggiornato_fase_2"),
            data.get("fase_1_conclusa"),
            data.get("fase_2_conclusa"),
            data.get("principale"),
            oid
        ])

        print("ROW COUNT UPDATED:", cursor.rowcount)

    return Response({"message": "updated"})
 
@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def delete_titolo(request, oid):

    with connection.cursor() as cursor:

        # 🔥 DISABILITA FK CHECKS
        cursor.execute("SET FOREIGN_KEY_CHECKS=0")

        try:
            # elimina il titolo
            cursor.execute("DELETE FROM titolo WHERE oid=%s", [oid])

        finally:
            # 🔥 RIABILITA SEMPRE
            cursor.execute("SET FOREIGN_KEY_CHECKS=1")

    return Response({"message": "deleted"})
 
 
 
 
 
 
 
 
 
 
    
def home(request):
    if request.user.is_authenticated:
        return redirect("/admin/")
    return redirect("/oidc/authenticate/")


def admin_logout(request):
    id_token = request.session.get("oidc_id_token")

    logout(request)

    params = {
        "post_logout_redirect_uri": settings.OIDC_RP_POST_LOGOUT_REDIRECT_URI,
    }

    if id_token:
        params["id_token_hint"] = id_token

    url = settings.OIDC_OP_LOGOUT_ENDPOINT + "?" + urllib.parse.urlencode(params)

    return redirect(url)




