import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';

import { SoggettoService, ISoggetto } from '../../services/soggetto';

@Component({
  selector: 'app-soggetti',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './soggetti.html',
  styleUrls: ['./soggetti.css']
})
export class SoggettiComponent implements OnInit {

  soggetti: ISoggetto[] = [];
  loading = false;

  filter: string = '';

  form: Partial<ISoggetto> = {};
  editMode = false;
  currentOid?: number;

  sofferenzaOid!: number;

  constructor(
    private service: SoggettoService,
    private route: ActivatedRoute
  ) {}

  ngOnInit(): void {

    this.route.parent?.paramMap.subscribe(params => {
      const oid = Number(params.get('oid'));

      if (!oid || isNaN(oid)) {
        console.error('OID sofferenza non valido:', oid);
        return;
      }

      this.sofferenzaOid = oid;
      this.load();
    });
  }

  // =========================
  // LISTA
  // =========================
  load(): void {
    this.loading = true;

    this.service.getBySofferenza(this.sofferenzaOid).subscribe({
      next: (data) => {
        this.soggetti = data;
        this.loading = false;
      },
      error: (err) => {
        console.error(err);
        this.soggetti = [];
        this.loading = false;
      }
    });
  }

  // =========================
  // FILTRO
  // =========================
  get filtered(): ISoggetto[] {
    if (!this.filter) return this.soggetti;

    const f = this.filter.toLowerCase();

    return this.soggetti.filter(s =>
      (s.nominativo || '').toLowerCase().includes(f) ||
      (s.codice_fiscale || '').toLowerCase().includes(f) ||
      (s.partita_iva || '').toLowerCase().includes(f)
    );
  }

  // =========================
  // EDIT
  // =========================
  edit(s: ISoggetto): void {
    this.form = { ...s };
    this.currentOid = s.oid;
    this.editMode = true;
  }

  // =========================
  // RESET
  // =========================
  resetForm(): void {
    this.form = {};
    this.editMode = false;
    this.currentOid = undefined;
  }

  // =========================
  // SAVE (FIX IMPORTANTE)
  // =========================
  save(): void {

    if (this.editMode && this.currentOid) {

      this.service.update(this.currentOid, this.form).subscribe(() => {
        this.load();
        this.resetForm();
      });

    } else {

      // 🔥 QUI PASSI ANCHE LA SOFFERENZA
      this.service.create({
        ...this.form,
        sofferenza_oid: this.sofferenzaOid
      }).subscribe(() => {
        this.load();
        this.resetForm();
      });

    }
  }

  // =========================
  // DELETE
  // =========================
  remove(oid: number): void {
    this.service.delete(oid).subscribe(() => {
      this.load();
    });
  }
}