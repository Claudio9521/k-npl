import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface ITitolo {
  oid: number;
  numero_titolo?: string;
  codice?: string;
  gbv?: number;
  credito_lordo?: number;
  note?: string;
  sofferenza_oid?: number;
}

@Injectable({
  providedIn: 'root'
})
export class TitoloService {

  private baseUrl = 'http://127.0.0.1:8000/api/titoli';

  constructor(private http: HttpClient) {}

  // 🔥 LIST per sofferenza
  getBySofferenza(sofferenzaOid: number): Observable<ITitolo[]> {
    return this.http.get<ITitolo[]>(
      `${this.baseUrl}/sofferenza/${sofferenzaOid}/`
    );
  }

  // 🔥 CREATE
  create(payload: Partial<ITitolo>): Observable<any> {
    return this.http.post(`${this.baseUrl}/create/`, payload);
  }

  // 🔥 UPDATE
  update(oid: number, payload: Partial<ITitolo>): Observable<any> {
    return this.http.put(`${this.baseUrl}/${oid}/update/`, payload);
  }

  // 🔥 DELETE
  delete(oid: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/${oid}/delete/`);
  }
}