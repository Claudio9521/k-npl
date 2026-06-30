import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';

import { TitoloService, ITitolo } from '../../services/titolo';

@Component({
  selector: 'app-titoli',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './titoli.html',
  styleUrls: ['./titoli.css']
})
export class TitoliComponent implements OnInit {

  titoli: ITitolo[] = [];
  loading = false;

  filter: string = '';

  form: Partial<ITitolo> = {};
  editMode = false;
  currentOid?: number;

  sofferenzaOid!: number;

  constructor(
    private service: TitoloService,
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
  // LOAD
  // =========================
  load(): void {
    this.loading = true;

    this.service.getBySofferenza(this.sofferenzaOid).subscribe({
      next: (data) => {
        this.titoli = data;
        this.loading = false;
      },
      error: (err) => {
        console.error(err);
        this.titoli = [];
        this.loading = false;
      }
    });
  }

  // =========================
  // FILTER
  // =========================
  get filtered(): ITitolo[] {
    if (!this.filter) return this.titoli;

    return this.titoli.filter(t =>
      (t.numero_titolo || '').toLowerCase().includes(this.filter.toLowerCase()) ||
      (t.codice || '').toLowerCase().includes(this.filter.toLowerCase())
    );
  }

  // =========================
  // EDIT
  // =========================
  edit(t: ITitolo): void {
    this.form = { ...t };
    this.currentOid = t.oid;
    this.editMode = true;
  }

  resetForm(): void {
    this.form = {};
    this.editMode = false;
    this.currentOid = undefined;
  }

  // =========================
  // SAVE
  // =========================
  save(): void {

    if (this.editMode && this.currentOid) {

      this.service.update(this.currentOid, this.form).subscribe(() => {
        this.load();
        this.resetForm();
      });

    } else {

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