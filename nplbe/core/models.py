from django.db import models

# Create your models here.
from django.db import models

class Sofferenza(models.Model):
    oid = models.IntegerField(primary_key=True)
    definitiva = models.BooleanField(null=True, blank=True)
    originator = models.CharField(max_length=255, null=True, blank=True)
    note = models.TextField(null=True, blank=True)
    tipo_credito = models.CharField(max_length=255, null=True, blank=True)
    totale_credito = models.FloatField(null=True, blank=True)
    descrizione_sofferenza = models.CharField(max_length=255, null=True, blank=True)
    numero_rapporti = models.IntegerField(null=True, blank=True)
    ndg = models.CharField(max_length=255, null=True, blank=True)
    portafoglio_oid = models.IntegerField(null=True, blank=True)

    progetto = models.CharField(max_length=255, null=True, blank=True)
    stato = models.CharField(max_length=255, null=True, blank=True)

    tipo_debitore_oid = models.IntegerField(null=True, blank=True)
    nazionalita = models.CharField(max_length=255, null=True, blank=True)

    avvocato_oid = models.IntegerField(null=True, blank=True)
    gruppo_sofferenza_oid = models.IntegerField(null=True, blank=True)
    stato_sofferenza_oid = models.IntegerField(null=True, blank=True)

    data_analisi = models.DateField(null=True, blank=True)
    gestore_banca = models.CharField(max_length=255, null=True, blank=True)
    telefono_gestore_banca = models.CharField(max_length=255, null=True, blank=True)

    filiale = models.CharField(max_length=255, null=True, blank=True)
    data_passaggio_sofferenza = models.DateField(null=True, blank=True)

    caricamento_completato = models.BooleanField(null=True, blank=True)

    strategia_di_recupero = models.TextField(null=True, blank=True)
    map = models.CharField(max_length=255, null=True, blank=True)

    user_oid = models.IntegerField(null=True, blank=True)
    user_oid_2 = models.IntegerField(null=True, blank=True)
    user_oid_3 = models.IntegerField(null=True, blank=True)

    old_id_sofferenza = models.IntegerField(null=True, blank=True)
    old_oid = models.IntegerField(null=True, blank=True)

    tot_cred_unsec = models.FloatField(null=True, blank=True)

    passaggi = models.BooleanField(null=True, blank=True)
    tipologia_credito_originario = models.CharField(max_length=255, null=True, blank=True)

    coobligato = models.BooleanField(null=True, blank=True)
    garante = models.BooleanField(null=True, blank=True)
    garanzia = models.BooleanField(null=True, blank=True)

    datadbt = models.DateField(null=True, blank=True)

    residenza_debitore = models.CharField(max_length=255, null=True, blank=True)
    vista_debitore_principale_soff = models.IntegerField(null=True, blank=True)

    debitore_principale = models.CharField(max_length=255, null=True, blank=True)

    investitore_oid = models.IntegerField(null=True, blank=True)

    data_gbv = models.DateField(null=True, blank=True)
    prezzo_di_cessione = models.FloatField(null=True, blank=True)

    class Meta:
        managed=False
        db_table = "sofferenza"

class Soggetto(models.Model):

    oid = models.AutoField(primary_key=True)

    nominativo = models.CharField(max_length=255, null=True, blank=True)
    nome = models.CharField(max_length=255, null=True, blank=True)
    cognome = models.CharField(max_length=255, null=True, blank=True)

    partita_iva = models.CharField(max_length=255, null=True, blank=True)
    codice_fiscale = models.CharField(max_length=255, null=True, blank=True)

    sesso = models.CharField(max_length=255, null=True, blank=True)

    data_nascita = models.DateField(null=True, blank=True)

    indirizzo = models.CharField(max_length=255, null=True, blank=True)
    civico = models.CharField(max_length=255, null=True, blank=True)
    cap = models.CharField(max_length=255, null=True, blank=True)

    forma_giuridica_oid = models.IntegerField(null=True, blank=True)
    natura_giuridica_oid = models.IntegerField(null=True, blank=True)

    ragione_sociale = models.CharField(max_length=255, null=True, blank=True)

    comuni_oid = models.IntegerField(null=True, blank=True)
    comuni_oid_2 = models.IntegerField(null=True, blank=True)

    estero = models.BooleanField(null=True, blank=True)
    comune_estero_oid = models.IntegerField(null=True, blank=True)

    telefono = models.CharField(max_length=255, null=True, blank=True)
    cellulare = models.CharField(max_length=255, null=True, blank=True)
    tel_lavoro = models.CharField(max_length=255, null=True, blank=True)
    fax = models.CharField(max_length=255, null=True, blank=True)

    email = models.CharField(max_length=255, null=True, blank=True)

    data_visura = models.DateField(null=True, blank=True)

    fallibile = models.BooleanField(null=True, blank=True)
    info_commerciali = models.BooleanField(null=True, blank=True)
    data_info_commerciali = models.DateField(null=True, blank=True)

    note = models.TextField(null=True, blank=True)

    beni_immobili = models.BooleanField(null=True, blank=True)
    importo_beni_immobili = models.FloatField(null=True, blank=True)

    transazioni_pregresse = models.BooleanField(null=True, blank=True)
    importo_transazioni_pregresse = models.FloatField(null=True, blank=True)

    totale_segnalato = models.FloatField(null=True, blank=True)
    tot_segnalato_ipotecario = models.FloatField(null=True, blank=True)
    tot_nostro_segnalato = models.FloatField(null=True, blank=True)
    totale_nostro_segnalato_ipotec = models.FloatField(null=True, blank=True)

    professione_oid = models.IntegerField(null=True, blank=True)
    attivita_oid = models.IntegerField(null=True, blank=True)

    societa_attiva = models.BooleanField(null=True, blank=True)

    data_ultimo_bilancio = models.DateField(null=True, blank=True)
    num_dipendenti = models.IntegerField(null=True, blank=True)

    motivo_crisi = models.CharField(max_length=255, null=True, blank=True)
    accordo_ristrutturazione = models.CharField(max_length=255, null=True, blank=True)
    pendenti_revocatorie = models.CharField(max_length=255, null=True, blank=True)

    data_fine_attivita = models.DateField(null=True, blank=True)

    tipo_indirizzo_oid = models.IntegerField(null=True, blank=True)

    localita = models.CharField(max_length=255, null=True, blank=True)

    old_oid = models.IntegerField(null=True, blank=True)

    pec = models.CharField(max_length=255, null=True, blank=True)
    provincia = models.CharField(max_length=255, null=True, blank=True)
    regione = models.CharField(max_length=255, null=True, blank=True)

    deceduto = models.BooleanField(null=True, blank=True)

    emolumenti_mensili = models.FloatField(null=True, blank=True)
    utili_perdita = models.FloatField(null=True, blank=True)

    stato_impresa = models.CharField(max_length=255, null=True, blank=True)

    note_2 = models.TextField(null=True, blank=True)

    stato_attivita_oid = models.IntegerField(null=True, blank=True)

    erede = models.CharField(max_length=255, null=True, blank=True)
    quota_possesso = models.CharField(max_length=255, null=True, blank=True)

    foglio = models.CharField(max_length=255, null=True, blank=True)
    particella = models.CharField(max_length=255, null=True, blank=True)
    sub = models.CharField(max_length=255, null=True, blank=True)

    avvocato = models.CharField(max_length=255, null=True, blank=True)
    email_avvocato = models.CharField(max_length=255, null=True, blank=True)
    telefono_avvocato = models.CharField(max_length=255, null=True, blank=True)
    pec_avvocato = models.CharField(max_length=255, null=True, blank=True)

    titolarita_oid = models.IntegerField(null=True, blank=True)
    titolo_origine_oid = models.IntegerField(null=True, blank=True)

    codice_cliente = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        managed=False
        db_table = "soggetto"
        

class Titolo(models.Model):
    oid = models.IntegerField(primary_key=True)

    ndg = models.CharField(max_length=255, null=True, blank=True)
    codice = models.CharField(max_length=255, null=True, blank=True)

    gbv = models.FloatField(null=True, blank=True)
    data_gbv = models.DateField(null=True, blank=True)

    note = models.TextField(null=True, blank=True)

    base_escutibile = models.FloatField(null=True, blank=True)
    data_base_escutibile = models.DateField(null=True, blank=True)

    ipotecario_chiro = models.CharField(max_length=255, null=True, blank=True)
    cappatura_ipoteca = models.CharField(max_length=255, null=True, blank=True)

    sofferenza_oid = models.IntegerField(null=True, blank=True)

    tipologia_mutuo_oid = models.IntegerField(null=True, blank=True)

    numero_titolo = models.CharField(max_length=255, null=True, blank=True)

    credito_lordo = models.FloatField(null=True, blank=True)
    interessi_gbv = models.FloatField(null=True, blank=True)
    spese_gbv = models.FloatField(null=True, blank=True)

    titolo_esecutivo = models.CharField(max_length=255, null=True, blank=True)

    esecutivo = models.BooleanField(null=True, blank=True)
    opposizione = models.BooleanField(null=True, blank=True)

    azione_oid = models.IntegerField(null=True, blank=True)

    forma_tecnica = models.CharField(max_length=255, null=True, blank=True)

    prezzo_di_cessione = models.FloatField(null=True, blank=True)

    capitale_a_scadere = models.FloatField(null=True, blank=True)
    capitale_scaduto = models.FloatField(null=True, blank=True)

    interessi_di_mora = models.FloatField(null=True, blank=True)

    quota_pool = models.FloatField(null=True, blank=True)

    tipo_mutuo_oid = models.IntegerField(null=True, blank=True)

    gbv_aggiornato = models.FloatField(null=True, blank=True)

    macrotipologia = models.CharField(max_length=255, null=True, blank=True)

    capp_ipoteca = models.BooleanField(null=True, blank=True)

    titolo_opposizione = models.CharField(max_length=255, null=True, blank=True)

    old_oid = models.IntegerField(null=True, blank=True)

    gestione_confidi = models.BooleanField(null=True, blank=True)

    percentuale_confidi = models.IntegerField(null=True, blank=True)

    llp = models.FloatField(null=True, blank=True)

    interessi_legali = models.FloatField(null=True, blank=True)

    azione_oid_2 = models.IntegerField(null=True, blank=True)
    azione_oid_3 = models.IntegerField(null=True, blank=True)

    importo_precetto = models.FloatField(null=True, blank=True)
    data_precetto = models.DateField(null=True, blank=True)

    interessi = models.DecimalField(
        max_digits=19,
        decimal_places=2,
        null=True,
        blank=True
    )

    importo_liquidato = models.FloatField(null=True, blank=True)
    importo_da_recuperare = models.FloatField(null=True, blank=True)

    data_liquidazione = models.DateField(null=True, blank=True)

    importo_recuperato = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    gbv_aggiornato_fase_1 = models.FloatField(null=True, blank=True)
    gbv_aggiornato_fase_2 = models.FloatField(null=True, blank=True)

    fase_1_conclusa = models.BooleanField(null=True, blank=True)
    fase_2_conclusa = models.BooleanField(null=True, blank=True)

    principale = models.BooleanField(null=True, blank=True)

    class Meta:
        managed = False
        db_table = "titolo"