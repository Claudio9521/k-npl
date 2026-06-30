import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute } from '@angular/router';
import { SofferenzaService, ISofferenza } from '../../services/sofferenza';

@Component({
  selector: 'app-dettaglio',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './dettaglio.html',
  styleUrls: ['./dettaglio.css']
})
export class Dettaglio implements OnInit {

  sofferenza?: ISofferenza;

  constructor(
    private route: ActivatedRoute,
    private service: SofferenzaService
  ) {}

  ngOnInit(): void {

    // 👇 prende l'oid dal parent route (/sofferenze/:oid)
    const oid = Number(
      this.route.parent?.snapshot.paramMap.get('oid')
    );

    if (!oid || isNaN(oid)) {
      console.error('OID non valido:', oid);
      return;
    }

    this.service.getSofferenzaByOID(oid).subscribe({
      next: (data) => this.sofferenza = data,
      error: (err) => console.error('Errore caricamento sofferenza', err)
    });
  }
}