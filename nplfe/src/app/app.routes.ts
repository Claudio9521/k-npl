import { Routes } from '@angular/router';

export const routes: Routes = [

  // 🔥 redirect iniziale
  {
    path: '',
    redirectTo: 'sofferenze',
    pathMatch: 'full'
  },

  // 📌 LISTA SOFFERENZE
  {
    path: 'sofferenze',
    loadComponent: () =>
      import('./pages/sofferenza/sofferenza')
        .then(m => m.SofferenzaComponent)
  },

  // 📌 LAYOUT + DETTAGLIO SOFFERENZA
  {
    path: 'sofferenze/:oid',
    loadComponent: () =>
      import('./pages/sofferenza-dettaglio/sofferenza-dettaglio')
        .then(m => m.SofferenzaDettaglio),

    children: [

      // 🔥 default tab
      {
        path: '',
        redirectTo: 'dettaglio',
        pathMatch: 'full'
      },

      // 📄 DETTAGLIO
      {
        path: 'dettaglio',
        loadComponent: () =>
          import('./pages/dettaglio/dettaglio')
            .then(m => m.Dettaglio)
      },

      // 👤 SOGETTI
      
      {
        path: 'soggetti',
        loadComponent: () =>
          import('./pages/soggetti/soggetti')
            .then(m => m.SoggettiComponent)
      },
      
      // 📄 TITOLI
      {
        path: 'titoli',
        loadComponent: () =>
          import('./pages/titoli/titoli')
            .then(m => m.TitoliComponent)
      },
     /*
      // ⚙️ AZIONI
      {
        path: 'azioni',
        loadComponent: () =>
          import('./pages/tabs/azioni/azioni')
            .then(m => m.AzioniComponent)
      },

      // 📦 LOTTI
      {
        path: 'lotti',
        loadComponent: () =>
          import('./pages/tabs/lotti/lotti')
            .then(m => m.LottiComponent)
      },

      // 🛡 GARANZIE
      {
        path: 'garanzie',
        loadComponent: () =>
          import('./pages/tabs/garanzie/garanzie')
            .then(m => m.GaranzieComponent)
      },

      // 📎 ALLEGATI
      {
        path: 'allegati',
        loadComponent: () =>
          import('./pages/tabs/allegati/allegati')
            .then(m => m.AllegatiComponent)
      },

      // 🔄 MOVIMENTI
      {
        path: 'movimenti',
        loadComponent: () =>
          import('./pages/tabs/movimenti/movimenti')
            .then(m => m.MovimentiComponent)
      } */
    ]
  },

  // 🔥 fallback (opzionale ma consigliato)
  {
    path: '**',
    redirectTo: 'sofferenze'
  }
];