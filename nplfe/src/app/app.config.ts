import { ApplicationConfig, APP_INITIALIZER } from '@angular/core';
import { provideRouter } from '@angular/router';

import { HTTP_INTERCEPTORS } from '@angular/common/http';


import { KeycloakService } from 'keycloak-angular';
// import { initializeKeycloak } from './keycloak.config';

import { routes } from './app.routes';
import { AuthInterceptor } from './auth-interceptor';
import { provideHttpClient } from '@angular/common/http';

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    provideHttpClient()

  ]

   
  
};