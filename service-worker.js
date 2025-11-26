// Service Worker for Lewis Navigator
// Enables offline support and PWA capabilities

const CACHE_NAME = 'lewis-navigator-v1';
const urlsToCache = [
  '/',
  '/templates/navigator.html',
  '/api/cities',
  '/static/manifest.json'
];

// Install event - cache essential files
self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      return cache.addAll(urlsToCache).catch(err => {
        console.log('Cache addAll error:', err);
        return Promise.resolve();
      });
    })
  );
  self.skipWaiting();
});

// Activate event - clean up old caches
self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
  self.clients.claim();
});

// Fetch event - serve from cache, fallback to network
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') {
    return;
  }

  event.respondWith(
    caches.match(event.request).then(response => {
      if (response) {
        return response;
      }

      return fetch(event.request).then(response => {
        if (!response || response.status !== 200) {
          return response;
        }

        const responseToCache = response.clone();
        caches.open(CACHE_NAME).then(cache => {
          cache.put(event.request, responseToCache);
        });

        return response;
      }).catch(err => {
        return caches.match(event.request).catch(err => {
          return new Response('Offline - Unable to load resource');
        });
      });
    })
  );
});

// Background Sync for route saves
self.addEventListener('sync', event => {
  if (event.tag === 'sync-routes') {
    event.waitUntil(
      // Sync route data when back online
      self.clients.matchAll().then(clients => {
        clients.forEach(client => {
          client.postMessage({
            type: 'SYNC_ROUTES',
            data: 'Routes synchronized'
          });
        });
      })
    );
  }
});
