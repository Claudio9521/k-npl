import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterOutlet, RouterLink, RouterLinkActive } from '@angular/router'

import { SofferenzaService, ISofferenza } from '../../services/sofferenza';

@Component({
  selector: 'app-sofferenza-dettaglio',
  standalone: true,
  imports: [CommonModule, RouterOutlet,RouterLink,RouterLinkActive],
  templateUrl: './sofferenza-dettaglio.html',
  styleUrls: ['./sofferenza-dettaglio.css']
})
export class SofferenzaDettaglio implements OnInit {

  sofferenza?: ISofferenza;
  oid!: number;

  constructor(
    private route: ActivatedRoute,
    private service: SofferenzaService
  ) {}

  ngOnInit(): void {

    // 🔥 FUNZIONA SEMPRE (anche con child routes)
    this.route.paramMap.subscribe(params => {

      const oid = Number(params.get('oid'));

      if (!oid || isNaN(oid)) {
        console.error('OID non valido:', params.get('oid'));
        return;
      }

      this.oid = oid;

      this.loadSofferenza(oid);
    });
  }

  private loadSofferenza(oid: number): void {
    this.service.getSofferenzaByOID(oid).subscribe({
      next: (data) => {
        this.sofferenza = data;
      },
      error: (err) => {
        console.error('Errore caricamento sofferenza:', err);
      }
    });
  }
}
