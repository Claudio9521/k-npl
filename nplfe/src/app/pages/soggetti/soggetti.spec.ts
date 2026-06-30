import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Soggetti } from './soggetti';

describe('Soggetti', () => {
  let component: Soggetti;
  let fixture: ComponentFixture<Soggetti>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Soggetti]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Soggetti);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
