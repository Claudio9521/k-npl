import { Component, OnInit } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import keycloak from './keycloak.config';

@Component({
  selector: 'app-root',
  standalone: true,
  templateUrl: './app.html',
  imports: [RouterOutlet]
})
export class AppComponent  {

 /* async ngOnInit() {

    console.log("KEYCLOAK INIT START");

    try {
      const authenticated = await keycloak.init({
        onLoad: 'login-required',
        checkLoginIframe: false,
        pkceMethod: 'S256'
      });

      console.log('AUTH:', authenticated);

      if (!authenticated) {
        console.log("REDIRECT TO LOGIN");
        await keycloak.login();
        return;
      }

      console.log('TOKEN:', keycloak.token);
      console.log('USER:', keycloak.tokenParsed);

    } catch (err) {
      console.error("KEYCLOAK ERROR:", err);
    }
  }*/
}