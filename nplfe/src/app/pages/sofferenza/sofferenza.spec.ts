import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Sofferenza } from './sofferenza';

describe('Sofferenza', () => {
  let component: Sofferenza;
  let fixture: ComponentFixture<Sofferenza>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Sofferenza]
    })
    .compileComponents();

    fixture = TestBed.createComponent(Sofferenza);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
