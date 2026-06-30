import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import keycloak from "../../keycloak.config";


import { ISofferenza, SofferenzaService } from '../../services/sofferenza';
import { ElementRef, ViewChild } from '@angular/core';


@Component({
  selector: 'app-sofferenza',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './sofferenza.html',
  styleUrls: ['./sofferenza.css']
})
export class SofferenzaComponent implements OnInit {

  sofferenze: ISofferenza[] = [];
  filterOid?: number;

  form: Partial<ISofferenza> = {};
  editMode = false;
  currentOid?: number;

  sofferenzeLoaded = false;

  constructor(private service: SofferenzaService,private router:Router) {}

  ngOnInit(): void {
    this.load();
  }
  openDetail(oid: number): void {
  this.router.navigate(['/sofferenze', oid]);
}

  load(): void {
    this.service.getSofferenze().subscribe({
      next: (data: ISofferenza[]) => {
        this.sofferenze = Array.isArray(data) ? data : [data];
        this.sofferenzeLoaded = true;
      },
      error: (err: any) => {
        console.error(err);
        this.sofferenze = [];
        this.sofferenzeLoaded = true;
      }
    });
  }
 
  searchByOid(): void {
  if (!this.filterOid) {
    this.load();
    return;
  }

  this.service.getSofferenzaByOID(this.filterOid).subscribe({
    next: (data: ISofferenza) => {
      this.sofferenze = data ? [data] : [];
    },
    error: (err) => {
      console.error(err);
      this.sofferenze = [];
    }
  });
}
logout(): void {
  keycloak.logout({
    redirectUri: window.location.origin
  });
}

    

  startNew(): void {
    this.form = {};
    this.editMode = false;
    this.currentOid = undefined;
  }

  reset(): void {
    this.filterOid = undefined;
    this.form = {};
    this.editMode = false;
    this.currentOid = undefined;
    this.load();
  }

@ViewChild('formSection') formSection!: ElementRef;

edit(s: ISofferenza): void {
  this.form = {
    oid: s.oid,
    ndg: s.ndg,
    stato: s.stato,
    originator: s.originator,
    note: s.note,
    tipo_credito: s.tipo_credito,
    totale_credito: s.totale_credito
  };

  this.currentOid = s.oid;
  this.editMode = true;

  setTimeout(() => {
    this.formSection.nativeElement.scrollIntoView({
      behavior: 'smooth',
      block: 'start'
    });
  });
}

  


  save(): void {
    if (this.editMode && this.currentOid) {
      this.service.update(this.currentOid, this.form)
        .subscribe(() => this.load());
    } else {
      this.service.create(this.form)
        .subscribe(() => this.load());
    }
  }

  remove(oid: number): void {
    this.service.delete(oid)
      .subscribe(() => this.load());
  }
}