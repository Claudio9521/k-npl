import { bootstrapApplication } from '@angular/platform-browser';
import { provideRouter } from '@angular/router';
import { provideHttpClient, withInterceptorsFromDi } from '@angular/common/http';
import { HTTP_INTERCEPTORS } from '@angular/common/http';

import { AppComponent } from './app/app';
import { routes } from './app/app.routes';

import keycloak from './app/keycloak.config';
import { AuthInterceptor } from './app/auth-interceptor';

console.log("BOOTSTRAP START");

async function initApp() {
  try {

    console.log("KEYCLOAK INIT START");

    const authenticated = await keycloak.init({
      onLoad: 'login-required',
      checkLoginIframe: false,
      pkceMethod: 'S256'
    });

    console.log("AUTH:", authenticated);

    if (!authenticated) {
      console.log("NOT AUTHENTICATED → LOGIN");
      await keycloak.login();
      return;
    }

    console.log("LOGIN OK");
    console.log("TOKEN:", keycloak.token);

    // 🔥 REFRESH TOKEN AUTOMATICO
    setInterval(() => {
      keycloak.updateToken(30)
        .then((refreshed) => {
          if (refreshed) {
            console.log("TOKEN REFRESHED");
          }
        })
        .catch(() => {
          console.warn("TOKEN EXPIRED → LOGIN AGAIN");
          keycloak.login();
        });
    }, 20000);

    // 🚀 BOOTSTRAP APP SOLO DOPO LOGIN
    await bootstrapApplication(AppComponent, {
      providers: [
        provideRouter(routes),
        provideHttpClient(withInterceptorsFromDi()),
        {
          provide: HTTP_INTERCEPTORS,
          useClass: AuthInterceptor,
          multi: true
        }
      ]
    });

    console.log("APP STARTED");

  } catch (err) {
    console.error("KEYCLOAK ERROR:", err);
  }
}

initApp();