import { HttpClient } from "@angular/common/http";
import { Injectable } from "@angular/core";
import { Observable } from "rxjs";
import keycloak from "../keycloak.config";

export interface ISofferenza {
  oid: number;
  ndg?: string;
  stato?: string;
  originator?: string;
  note?: string;
  tipo_credito?: string;
  totale_credito?: number;
}

@Injectable({
  providedIn: 'root'
})
export class SofferenzaService {

  // 🔥 UN SOLO BASE URL COERENTE
  private baseUrl = 'http://127.0.0.1:8000/api/sofferenze/';

  constructor(private http: HttpClient) {}

  // 📌 LISTA
  getSofferenze(): Observable<ISofferenza[]> {
    return this.http.get<ISofferenza[]>(this.baseUrl, {
      headers: {
        Authorization: `Bearer ${keycloak.token}`
      }
    });
  }

  // 📌 DETAIL BY ID
  getSofferenzaByOID(oid: number): Observable<ISofferenza> {
    return this.http.get<ISofferenza>(`${this.baseUrl}${oid}/`, {
      headers: {
        Authorization: `Bearer ${keycloak.token}`
      }
    });
  }

  // 📌 CREATE
  create(data: Partial<ISofferenza>) {
  return this.http.post(
    'http://127.0.0.1:8000/api/sofferenze/create/',
    data,
    { headers: { Authorization: `Bearer ${keycloak.token}` } }
  );
}


  // 📌 UPDATE
  update(oid: number, data: Partial<ISofferenza>): Observable<ISofferenza> {
    return this.http.put<ISofferenza>(`${this.baseUrl}${oid}/`, data, {
      headers: {
        Authorization: `Bearer ${keycloak.token}`
      }
    });
  }

  // 📌 DELETE
 delete(oid: number): Observable<void> {
  return this.http.delete<void>(
    `http://127.0.0.1:8000/api/sofferenze/${oid}/delete/`,
    {
      headers: {
        Authorization: `Bearer ${keycloak.token}`
      }
    }
  );
}
}