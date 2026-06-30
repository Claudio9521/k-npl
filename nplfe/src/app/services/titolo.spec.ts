import { TestBed } from '@angular/core/testing';

import { Titolo } from './titolo';

describe('Titolo', () => {
  let service: Titolo;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(Titolo);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
