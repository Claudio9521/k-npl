import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Titoli } from './titoli';

describe('Titoli', () => {
  let component: Titoli;
  let fixture: ComponentFixture<Titoli>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Titoli]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Titoli);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
