import { TestBed } from '@angular/core/testing';

import { Soggetto } from './soggetto';

describe('Soggetto', () => {
  let service: Soggetto;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(Soggetto);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
