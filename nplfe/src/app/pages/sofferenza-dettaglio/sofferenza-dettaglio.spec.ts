import { ComponentFixture, TestBed } from '@angular/core/testing';

import { SofferenzaDettaglio } from './sofferenza-dettaglio';

describe('SofferenzaDettaglio', () => {
  let component: SofferenzaDettaglio;
  let fixture: ComponentFixture<SofferenzaDettaglio>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [SofferenzaDettaglio]
    })
    .compileComponents();

    fixture = TestBed.createComponent(SofferenzaDettaglio);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
