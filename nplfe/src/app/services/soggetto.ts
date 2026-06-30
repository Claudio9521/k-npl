import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import keycloak from '../keycloak.config';


// =========================
// INTERFACCIA
// =========================
export interface ISoggetto {
  oid: number;
  sofferenza_oid?: number;

  nominativo?: string;
  nome?: string;
  cognome?: string;

  codice_fiscale?: string;
  partita_iva?: string;

  sesso?: string;
  data_nascita?: string;

  indirizzo?: string;
  civico?: string;
  cap?: string;

  forma_giuridica_oid?: number;
  natura_giuridica_oid?: number;

  ragione_sociale?: string;

  comuni_oid?: number;
  comuni_oid_2?: number;

  estero?: boolean;
  comune_estero_oid?: number;

  telefono?: string;
  cellulare?: string;
  tel_lavoro?: string;
  fax?: string;

  email?: string;

  data_visura?: string;

  fallibile?: boolean;
  info_commerciali?: boolean;
  data_info_commerciali?: string;

  note?: string;

  beni_immobili?: boolean;
  importo_beni_immobili?: number;

  transazioni_pregresse?: boolean;
  importo_transazioni_pregresse?: number;

  totale_segnalato?: number;
  tot_segnalato_ipotecario?: number;
  tot_nostro_segnalato?: number;
  totale_nostro_segnalato_ipotec?: number;

  professione_oid?: number;
  attivita_oid?: number;

  societa_attiva?: boolean;

  data_ultimo_bilancio?: string;
  num_dipendenti?: number;

  motivo_crisi?: string;
  accordo_ristrutturazione?: string;
  pendenti_revocatorie?: string;

  data_fine_attivita?: string;

  tipo_indirizzo_oid?: number;

  localita?: string;

  old_oid?: number;

  pec?: string;
  provincia?: string;
  regione?: string;

  deceduto?: boolean;

  emolumenti_mensili?: number;
  utili_perdita?: number;

  stato_impresa?: string;

  note_2?: string;

  stato_attivita_oid?: number;

  erede?: string;
  quota_possesso?: string;

  foglio?: string;
  particella?: string;
  sub?: string;

  avvocato?: string;
  email_avvocato?: string;
  telefono_avvocato?: string;
  pec_avvocato?: string;

  titolarita_oid?: number;
  titolo_origine_oid?: number;

  codice_cliente?: string;
}


// =========================
// SERVICE
// =========================
@Injectable({
  providedIn: 'root'
})
export class SoggettoService {

  private baseUrl = 'http://127.0.0.1:8000/api/soggetti/';

  constructor(private http: HttpClient) {}

  // LISTA
  getAll(): Observable<ISoggetto[]> {
    return this.http.get<ISoggetto[]>(this.baseUrl, {
      headers: { Authorization: `Bearer ${keycloak.token}` }
    });
  }

  // DETAIL
  getById(oid: number): Observable<ISoggetto> {
    return this.http.get<ISoggetto>(`${this.baseUrl}${oid}/`, {
      headers: { Authorization: `Bearer ${keycloak.token}` }
    });
  }

  // CREATE
  create(data: Partial<ISoggetto>) {
    return this.http.post(
      `${this.baseUrl}create/`,
      data,
      {
        headers: { Authorization: `Bearer ${keycloak.token}` }
      }
    );
  }

  // UPDATE
  update(oid: number, data: Partial<ISoggetto>): Observable<ISoggetto> {
    return this.http.put<ISoggetto>(
      `${this.baseUrl}${oid}/update/`,
      data,
      {
        headers: { Authorization: `Bearer ${keycloak.token}` }
      }
    );
  }
  // =========================
// SOGGETTI PER SOFFERENZA
// =========================
getBySofferenza(oid: number) {
  return this.http.get<ISoggetto[]>(
    `http://127.0.0.1:8000/api/sofferenze/${oid}/soggetti/`,
    {
      headers: { Authorization: `Bearer ${keycloak.token}` }
    }
  );
}

  // DELETE
  delete(oid: number): Observable<void> {
    return this.http.delete<void>(
      `${this.baseUrl}${oid}/delete/`,
      {
        headers: { Authorization: `Bearer ${keycloak.token}` }
      }
    );
  }
}