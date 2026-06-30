import { TestBed } from '@angular/core/testing';

import { Sofferenza } from './sofferenza';

describe('Sofferenza', () => {
  let service: Sofferenza;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(Sofferenza);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
