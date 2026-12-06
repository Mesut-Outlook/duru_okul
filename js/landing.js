/* =========================================================
   Duru's Schoolhub — Landing Page Logic
   Bevat: vakken-data, kaart-rendering, uitklap-logica,
          iframe-shell (terugbalk + history-integratie)
   ========================================================= */

// ── User Management & Storage Interception ─────────────────
function getActiveUser() {
  return localStorage.getItem('duru_active_user') || sessionStorage.getItem('duru_active_user');
}

function setActiveUser(username, rememberMe) {
  if (rememberMe) {
    localStorage.setItem('duru_active_user', username);
  } else {
    sessionStorage.setItem('duru_active_user', username);
  }
}

function clearActiveUser() {
  localStorage.removeItem('duru_active_user');
  sessionStorage.removeItem('duru_active_user');
}

function simpleHash(str) {
  var hash = 0;
  for (var i = 0; i < str.length; i++) {
    hash = (hash << 5) - hash + str.charCodeAt(i);
    hash |= 0; // Convert to 32bit integer
  }
  return Math.abs(hash).toString(16);
}

function getUsers() {
  try {
    return JSON.parse(localStorage.getItem('duru_users')) || {};
  } catch (e) {
    return {};
  }
}

function registerLocalUser(username, password) {
  var users = getUsers();
  users[username.toLowerCase()] = simpleHash(password);
  localStorage.setItem('duru_users', JSON.stringify(users));
}

function validateLocalUser(username, password) {
  var users = getUsers();
  var uLower = username.toLowerCase();
  if (users[uLower]) {
    return users[uLower] === simpleHash(password);
  }
  return false;
}

function xorCipher(text, key) {
  var result = '';
  for (var i = 0; i < text.length; i++) {
    result += String.fromCharCode(text.charCodeAt(i) ^ key.charCodeAt(i % key.length));
  }
  return result;
}

function getPrefixedKey(key) {
  if (!key) return key;
  // Exclude system keys. duru_hub_theme is een apparaatvoorkeur zonder
  // voorvoegsel: het <head>-script van de hub én js/vak_thema.js in de
  // vak-sites lezen dezelfde sleutel (vóór 2026-09-22: user_<naam>_…).
  if (key === 'duru_active_user' || key === 'duru_users' || key === 'duru_backup_imported' || key === 'duru_encrypted_backup' || key === 'duru_hub_theme') {
    return key;
  }
  if (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0) {
    var activeUser = getActiveUser();
    if (activeUser) {
      return 'user_' + activeUser + '_' + key;
    }
  }
  return key;
}

// Override prototype for main window
var originalGetItem = window.Storage.prototype.getItem;
var originalSetItem = window.Storage.prototype.setItem;
var originalRemoveItem = window.Storage.prototype.removeItem;

/* ── Opslag vol (2026-12-06) ──────────────────────────────────────────
   Duru's iPad (Safari, ±5 MB per origin; mesut-outlook.github.io wordt gedeeld met
   andere Pages-projecten) schreef twee scheikunde-pogingen niet weg: de motoren
   doen try { setItem } catch {} en tonen tóch het cijfer. Alle schrijfacties gaan
   hierlangs. Bij QuotaExceeded: eerst alleen lokale KOPIEËN weg (andere gebruikers,
   voorvoegselloze duplicaten van eigen sleutels — die staan in de cloud), dan opnieuw.
   Lukt het nog niet: zichtbare melding + grootste sleutels (diagnose). De eigen
   user_<actief>_*-gegevens worden nooit aangeraakt (groeien, nooit krimpen). */
function isOpslagVol(e) {
  return e && (e.name === 'QuotaExceededError' || e.name === 'NS_ERROR_DOM_QUOTA_REACHED' || e.code === 22 || e.code === 1014);
}
function ruimKopieenOp(storage) {
  var actief = getActiveUser(), weg = [];
  if (!actief) return weg;
  var eigen = 'user_' + actief + '_';
  for (var i = 0; i < storage.length; i++) {
    var k = storage.key(i);
    if (!k) continue;
    var andereGebruiker = k.indexOf('user_') === 0 && k.indexOf(eigen) !== 0;
    var duplicaat = k.indexOf('duru_') === 0 && originalGetItem.call(storage, eigen + k) !== null;
    if (andereGebruiker || duplicaat) weg.push(k);
  }
  weg.forEach(function (k) { originalRemoveItem.call(storage, k); });
  return weg;
}
function meldOpslagVol(storage) {
  try {
    var lijst = [];
    for (var i = 0; i < storage.length; i++) { var k = storage.key(i); lijst.push([k, (originalGetItem.call(storage, k) || '').length]); }
    lijst.sort(function (a, b) { return b[1] - a[1]; });
    var totaal = lijst.reduce(function (s, x) { return s + x[1] + x[0].length; }, 0);
    var el = document.getElementById('opslag-vol') || document.createElement('div');
    el.id = 'opslag-vol';
    el.setAttribute('role', 'alert');
    el.style.cssText = 'position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;background:#b91c1c;color:#fff;padding:14px 16px;border-radius:12px;font:15px/1.4 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3)';
    el.innerHTML = '<b>⚠️ Je resultaat is NIET opgeslagen.</b> De opslag van deze browser is vol. Laat dit aan papa zien.' +
      '<div style="font-size:12px;opacity:.85;margin-top:6px">totaal ' + totaal + ' tekens · ' +
      lijst.slice(0, 6).map(function (x) { return x[0] + ' ' + x[1]; }).join(' · ') + '</div>' +
      '<button type="button" style="margin-top:8px;background:#fff;color:#b91c1c;border:0;border-radius:8px;padding:6px 12px;font-weight:600">Sluiten</button>';
    el.querySelector('button').onclick = function () { el.remove(); };
    document.body.appendChild(el);
  } catch (e) { /* melding mag nooit zelf iets breken */ }
}
function veiligSchrijven(storage, key, value) {
  try { originalSetItem.call(storage, key, value); return; }
  catch (e) {
    if (!isOpslagVol(e)) throw e;
    var weg = ruimKopieenOp(storage);
    console.warn('Opslag vol bij ' + key + '; kopieën verwijderd:', weg);
    try { originalSetItem.call(storage, key, value); return; }
    catch (e2) { meldOpslagVol(storage); throw e2; }
  }
}

window.Storage.prototype.getItem = function(key) {
  var prefixedKey = getPrefixedKey(key);
  return originalGetItem.call(this, prefixedKey);
};

/* ⚠️ Niet élke duru_-sleutel hoort een push te starten. pullFromCloud() schrijft
   bij iedere ronde duru_cloud_last_sync weg; die setItem startte dan weer een
   push, die een pull-antwoord verwerkte, die opnieuw last_sync schreef — een
   lus die per open tabblad elke 20 seconden bleef draaien, ook als er niets
   veranderd was. Alleen echte resultaten mogen synchroniseren. */
window.Storage.prototype.setItem = function(key, value) {
  var prefixedKey = getPrefixedKey(key);
  veiligSchrijven(this, prefixedKey, value);
  if (key && (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0)) {
    var nietSyncen = (window.CloudSync && window.CloudSync.NIET_SYNCEN) || [
      'duru_active_user', 'duru_users', 'duru_backup_imported', 'duru_encrypted_backup',
      'duru_hub_theme', 'duru_dashboard_jaar', 'duru_cloud_sync_config',
      'duru_cloud_last_sync', 'duru_cloud_last_remote_ts'
    ];
    if (nietSyncen.indexOf(key) !== -1) return;
    if (window.CloudSync && typeof window.CloudSync.push === 'function') {
      window.CloudSync.push();
    }
  }
};

window.Storage.prototype.removeItem = function(key) {
  var prefixedKey = getPrefixedKey(key);
  originalRemoveItem.call(this, prefixedKey);
};

// ── Score-sync naar de lokale server (gedebounced) ────────
// De examenmotor roept bewaar() na ELK antwoord aan. Ongedebounced
// stuurt één proeftoets ~20 POSTs, en de server herschrijft bij elke
// POST scores.json volledig. We bundelen per sleutel: laatste waarde
// wint, versturen pas na 2s stilte — in de praktijk één keer aan het
// eind van een toets. Zie docs/ENGINE_SPEC.md en server.py.
var scoreSyncPending = {};
var scoreSyncTimers  = {};
var SCORE_SYNC_STILTE_MS = 2000;

function verstuurScore(key, val, gebruikBeacon) {
  var body = JSON.stringify({
    key: key,
    val: val,
    timestamp: new Date().toISOString()
  });

  // Bij het sluiten van de tab is fetch niet betrouwbaar; sendBeacon wel.
  if (gebruikBeacon && navigator.sendBeacon) {
    try {
      navigator.sendBeacon('/api/score', new Blob([body], { type: 'application/json' }));
      return;
    } catch (e) { /* valt terug op fetch */ }
  }

  fetch('/api/score', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: body
  }).catch(function(err) {
    console.warn('Could not sync performance score with local server:', err);
  });
}

function flushScoreSync(key, gebruikBeacon) {
  if (!Object.prototype.hasOwnProperty.call(scoreSyncPending, key)) return;
  var val = scoreSyncPending[key];
  delete scoreSyncPending[key];
  clearTimeout(scoreSyncTimers[key]);
  delete scoreSyncTimers[key];
  verstuurScore(key, val, gebruikBeacon);
}

function flushAlleScoreSync(gebruikBeacon) {
  Object.keys(scoreSyncPending).forEach(function(k) {
    flushScoreSync(k, gebruikBeacon);
  });
}

function queueScoreSync(key, val) {
  scoreSyncPending[key] = val;
  clearTimeout(scoreSyncTimers[key]);
  scoreSyncTimers[key] = setTimeout(function() {
    flushScoreSync(key, false);
  }, SCORE_SYNC_STILTE_MS);
}

// Niets verliezen als Duru de tab sluit of wegklikt midden in een toets.
window.addEventListener('pagehide', function() { flushAlleScoreSync(true); });
document.addEventListener('visibilitychange', function() {
  if (document.visibilityState === 'hidden') flushAlleScoreSync(true);
});

// ── Vakken-data ───────────────────────────────────────────
// Elk vak heeft: id, titel, icoon, kleur (CSS-variabele-naam),
// beschrijving en ofwel een href (directe link) ofwel een
// onderwerpen-array (uitklapbare categorie).
// HAVO 3-kaarten worden afgeleid uit js/vakken.js (titel/icoon/sleutel staan
// daar één keer). De archiefvakken hieronder blijven hier: dat is puur
// navigatie, met een uitklapbare categorie die geen tegenhanger in het
// statistiekregister heeft.
var VAKKEN = window.DURU_VAKKEN.landingKaarten().concat([
  {
    id: 'natuurkunde',
    titel: 'Natuurkunde (NASK)',
    icoon: '⚛️',
    kleur: 'blauw',          // indigo/blauw accent
    beschrijving: 'Snelheid, elektriciteit en meer — oefen theorie en sommen.',
    href: './archief/2025-2026/nask/',
    jaar: '2025-2026',
    archief: true
  },
  {
    id: 'wiskunde',
    titel: 'Wiskunde',
    icoon: '⚖️',
    kleur: 'teal',           // teal/turquoise accent
    beschrijving: 'Hoofdstuk 8 — Vergelijkingen: termen, de balans en het snijpunt.',
    href: './archief/2025-2026/wiskunde/',
    jaar: '2025-2026',
    archief: true
  },
  {
    id: 'economie',
    titel: 'Economie',
    icoon: '💶',
    kleur: 'groen',          // groen/goud accent (past bij de Economie-site)
    beschrijving: 'De overheid, belasting en de schatkist — alles over economie.',
    href: './archief/2025-2026/economi/',
    jaar: '2025-2026',
    archief: true
  },
  {
    id: 'geschiedenis',
    titel: 'Geschiedenis',
    icoon: '🕰️',
    kleur: 'oranje',         // warm oranje/historisch accent
    beschrijving: 'De Eerste en Tweede Wereldoorlog, het interbellum en Nederland in de oorlog.',
    href: './archief/2025-2026/geschiedenis/',
    jaar: '2025-2026',
    archief: true
  },
  {
    id: 'nederlands',
    titel: 'Nederlands',
    icoon: '📖',
    kleur: 'oranje',         // warm oranje/rood accent
    beschrijving: 'Taal en leesvaardigheid — klik om de onderwerpen te zien.',
    archief: true,
    jaar: '2025-2026',
    // Geen href: dit is een uitklapbare categorie
    onderwerpen: [
      {
        titel: 'Begrijpend Lezen',
        icoon: '🧠',
        beschrijving: 'Teksten analyseren en vragen beantwoorden met Meester Max.',
        href: './archief/2025-2026/nederlands/begrijpend-lezen/'
      },
      {
        titel: 'Spelling & Grammatica',
        icoon: '✍️',
        beschrijving: 'Werkwoordspelling, voegwoorden, interpunctie en zinsdelen ontleden.',
        href: './archief/2025-2026/nederlands/spelling/'
      }
    ]
  }
]);

// ── Iframe-shell staat ────────────────────────────────────
// Bijhouden of we de iframe-modus zelf hebben geopend (om
// popstate van externe navigatie te onderscheiden).
var _iframeActief = false;

// ── Iframe openen ─────────────────────────────────────────
/**
 * Opent een vak in de iframe-shell.
 * @param {string} href  - Relatief pad naar de sub-site, bv. './nask/'
 * @param {string} icoon - Emoji icoon van het vak/onderwerp
 * @param {string} titel - Naam van het vak/onderwerp
 */
function openInIframe(href, icoon, titel) {
  var shell   = document.getElementById('iframe-shell');
  var frame   = document.getElementById('vak-frame');
  var label   = document.getElementById('terugbalk-vak');
  var loading = document.getElementById('vak-loading');

  if (!shell || !frame || !label) return;

  // Label instellen
  label.textContent = icoon + ' ' + titel;  // nbsp voor iets ruimte

  // Laadindicator tonen totdat het vak geladen is
  if (loading) loading.classList.add('actief');

  // Iframe src pas nu zetten (lazy load)
  frame.src = href;

  // Grid verbergen, shell tonen
  document.body.classList.add('iframe-actief');
  shell.setAttribute('aria-hidden', 'false');

  // History: nieuwe state zodat Back werkt
  if (!_iframeActief) {
    history.pushState({ vakIframe: true, href: href, icoon: icoon, titel: titel }, '', '');
  }
  _iframeActief = true;

  // Focus naar terugknop voor toegankelijkheid
  var knop = document.getElementById('terug-knop');
  if (knop) knop.focus();
}

// ── Terugkeren naar het grid ──────────────────────────────
/**
 * Sluit de iframe-shell en toont het vakken-grid weer.
 * @param {boolean} [viaPop] - true als aangeroepen vanuit popstate handler
 */
function sluitIframe(viaPop) {
  var shell   = document.getElementById('iframe-shell');
  var frame   = document.getElementById('vak-frame');
  var loading = document.getElementById('vak-loading');

  if (!shell || !frame) return;

  if (loading) loading.classList.remove('actief');

  // Iframe stoppen (about:blank zodat sub-site niet op achtergrond draait
  // én de iframe niet per ongeluk de hub-pagina zelf herlaadt)
  frame.src = 'about:blank';

  // Shell verbergen, grid tonen
  document.body.classList.remove('iframe-actief');
  shell.setAttribute('aria-hidden', 'true');

  _iframeActief = false;

  // Re-render subject cards and update statistics with newly earned XP/exam scores
  renderVakken();
  if (typeof window.loadDashboardData === 'function') {
    window.loadDashboardData();
  }
  if (typeof window.renderParentDashboard === 'function') {
    window.renderParentDashboard();
  }
  if (window.CloudSync && typeof window.CloudSync.push === 'function') {
    window.CloudSync.push();
  }

  // Als we NIET via popstate terugkeren, moeten we zelf Back simuleren
  // zodat de pushState-entry uit de history-stack verdwijnt.
  if (!viaPop) {
    history.back();
  }
}

// ── Hulpfuncties ──────────────────────────────────────────

/**
 * Maakt een directe-link kaart (Natuurkunde / Economie / Wiskunde).
 * De kaart is nu een <button>-achtige <div> die het iframe opent
 * in plaats van een volledige paginanavigatie.
 * @param {Object} vak
 * @returns {HTMLElement}
 */
function maakDirecteKaart(vak) {
  // Gebruik een <a> voor SEO en toegankelijkheid, maar onderschep de klik
  var kaart = document.createElement('a');
  kaart.href = vak.href;
  kaart.className = 'vak-kaart vak-kaart--direct vak-kaart--' + vak.kleur;
  kaart.setAttribute('aria-label', vak.titel + ' openen');

  kaart.innerHTML =
    '<div class="vak-kaart__top">' +
      '<span class="vak-kaart__icoon">' + vak.icoon + '</span>' +
      '<span class="vak-kaart__badge vak-badge--' + vak.kleur + '">Open →</span>' +
    '</div>' +
    '<h2 class="vak-kaart__titel">' + vak.titel + '</h2>' +
    '<p class="vak-kaart__beschrijving">' + vak.beschrijving + '</p>';

  // Klik onderscheppen: open in iframe in plaats van navigeren
  kaart.addEventListener('click', function(e) {
    e.preventDefault();
    openInIframe(vak.href, vak.icoon, vak.titel);
  });

  return kaart;
}

/**
 * Maakt een uitklapbare categorie-kaart (Nederlands).
 * @param {Object} vak
 * @returns {HTMLElement}
 */
function maakCategorieKaart(vak) {
  var wrapper = document.createElement('div');
  wrapper.className = 'vak-kaart vak-kaart--categorie vak-kaart--' + vak.kleur;
  wrapper.setAttribute('role', 'button');
  wrapper.setAttribute('tabindex', '0');
  wrapper.setAttribute('aria-expanded', 'false');
  wrapper.setAttribute('aria-label', vak.titel + ' uitklappen');

  // Header (altijd zichtbaar)
  var header = document.createElement('div');
  header.className = 'vak-kaart__header';
  header.innerHTML =
    '<div class="vak-kaart__top">' +
      '<span class="vak-kaart__icoon">' + vak.icoon + '</span>' +
      '<span class="vak-kaart__pijl vak-badge--' + vak.kleur + '" aria-hidden="true">▾</span>' +
    '</div>' +
    '<h2 class="vak-kaart__titel">' + vak.titel + '</h2>' +
    '<p class="vak-kaart__beschrijving">' + vak.beschrijving + '</p>';

  // Uitklapgebied
  var klap = document.createElement('div');
  klap.className = 'vak-kaart__klap';
  klap.setAttribute('aria-hidden', 'true');

  var klapBinnen = document.createElement('div');
  klapBinnen.className = 'vak-kaart__klap-binnen';

  var klapTitel = document.createElement('p');
  klapTitel.className = 'vak-kaart__klap-kop';
  klapTitel.textContent = 'Kies een onderwerp:';
  klapBinnen.appendChild(klapTitel);

  // Render elk onderwerp als een sub-link
  vak.onderwerpen.forEach(function(ow) {
    var link = document.createElement('a');
    link.href = ow.href;
    link.className = 'onderwerp-link onderwerp-link--' + vak.kleur;
    link.innerHTML =
      '<span class="onderwerp-link__icoon">' + ow.icoon + '</span>' +
      '<span class="onderwerp-link__tekst">' +
        '<strong>' + ow.titel + '</strong>' +
        '<span>' + ow.beschrijving + '</span>' +
      '</span>' +
      '<span class="onderwerp-link__pijl">→</span>';

    // Klik onderscheppen: open onderwerp in iframe
    link.addEventListener('click', function(e) {
      e.preventDefault();
      openInIframe(ow.href, ow.icoon, ow.titel);
    });

    klapBinnen.appendChild(link);
  });

  klap.appendChild(klapBinnen);
  wrapper.appendChild(header);
  wrapper.appendChild(klap);

  // ── Toggle-logica ──────────────────────────────────────
  function toggle(e) {
    // Klik op een sub-link: niet de kaart zelf togglen
    // (de sub-link heeft zijn eigen click-handler die het iframe opent)
    if (e && e.target && e.target.closest('.onderwerp-link')) return;

    var open = wrapper.getAttribute('aria-expanded') === 'true';
    wrapper.setAttribute('aria-expanded', open ? 'false' : 'true');
    klap.setAttribute('aria-hidden', open ? 'true' : 'false');

    var pijl = header.querySelector('.vak-kaart__pijl');
    if (pijl) pijl.textContent = open ? '▾' : '▴';

    // Animatie: max-height truc voor smooth uitklap
    if (!open) {
      klap.style.maxHeight = klapBinnen.scrollHeight + 'px';
    } else {
      klap.style.maxHeight = '0';
    }
  }

  wrapper.addEventListener('click', toggle);
  wrapper.addEventListener('keydown', function(e) {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      toggle(e);
    }
  });

  return wrapper;
}

/**
 * Rendert alle vakken in het #vakken-grid element.
 */
function bouwKaart(vak) {
  return (vak.onderwerpen && vak.onderwerpen.length > 0)
    ? maakCategorieKaart(vak)
    : maakDirecteKaart(vak);
}

// Vakgebieden — bepaalt de logische groepering + volgorde op de landing.
var DOMEINEN = [
  { id: 'talen', titel: 'Talen',                 sub: 'lezen, schrijven & spreken' },
  { id: 'exact', titel: 'Exact & Natuur',         sub: 'rekenen, meten & onderzoeken' },
  { id: 'mens',  titel: 'Mens & Maatschappij',    sub: 'de wereld om je heen' }
];

/**
 * Leest voortgang van een actief HAVO 3-vak uit localStorage.
 * - gedaan/totaal = hoeveel VERSCHILLENDE proeftoetsen gemaakt zijn van het
 *   totaal (manifest). Dit is wat de balk toont: "hoe ver ben ik".
 *   (Tot 2026-09-22 toonde de balk het gemiddelde van de beste scores — een
 *   vak met 2 van 30 toetsen gemaakt stond dan op "90%".)
 * - cijfer = gemiddelde van de LAATSTE poging per toets, per poging eerst
 *   afgerond op één decimaal — precies zoals js/dashboard.js het rekent, zodat
 *   kaart en statistiekenpagina hetzelfde cijfer tonen (2026-09-27).
 * Toetsen die niet (meer) in het manifest staan tellen mee als gedaan én in
 * het totaal: Duru heeft ze echt gemaakt.
 * @returns {{gedaan:number, totaal:number, cijfer:(string|null)}}
 */
function leesVakData(vak) {
  var uit = { gedaan: 0, totaal: 0, cijfer: null };
  if (!vak.sleutel) return uit;
  var C = window.DURU_CIJFER;
  try {
    var HF = window.DURU_HOOFDSTUKKEN && window.DURU_HOOFDSTUKKEN.vakken &&
             window.DURU_HOOFDSTUKKEN.vakken[vak.vakId];
    var inManifest = (HF && HF.examenHoofdstuk) || {};
    Object.keys((HF && HF.aantalExamens) || {}).forEach(function (nr) {
      uit.totaal += Number(HF.aantalExamens[nr]) || 0;
    });

    var EX = JSON.parse(localStorage.getItem(vak.sleutel + '_examens_v1') || '{}') || {};
    var hist = (EX.history || []).filter(function (h) { return h && typeof h.pct === 'number'; });

    var uniek = {};
    hist.forEach(function (h) { if (h.examId) uniek[h.examId] = 1; });
    Object.keys(uniek).forEach(function (id) {
      uit.gedaan++;
      if (!(id in inManifest)) uit.totaal++;
    });

    if (hist.length) {
      // Laatste poging per toets (history is nieuwste-eerst), zoals dashboard.js.
      var cijfers = C.laatstePerToets(hist).map(function (h) {
        return { c: Math.round(C.vanPct(h.pct) * 10) / 10 };
      });
      uit.cijfer = C.tekst(C.gemiddelde(cijfers, 'c'));
      uit.klasse = C.klasse(C.gemiddelde(cijfers, 'c'), cijfers.length);
    }
  } catch (e) { /* corrupt/leeg → nullen */ }
  return uit;
}

/**
 * Bouwt een warme HAVO 3-vakkaart (of "binnenkort"-kaart als er nog geen
 * site/data is). Actieve kaarten openen het vak in de iframe-shell.
 * @param {Object} vak
 * @returns {HTMLElement}
 */
// Telefoon: lettercode i.p.v. emoji in de vakrij (Duru Okul iPhone-ontwerp, 2026-10-16).
var VAK_KORT = { scheikunde: 'Sk', geschiedenis: 'Gs', aardrijkskunde: 'Ak', natuurkunde: 'Nk', maatschappijleer: 'Ml' };
function vakKort(vak) {
  var id = vak.vakId || vak.id || '';
  return VAK_KORT[id] || (vak.titel || '?').slice(0, 2);
}

function maakVakKaartHavo3(vak) {
  var binnenkort = !!vak.binnenkort;
  var el = document.createElement(binnenkort ? 'div' : 'a');
  el.className = 'havo3-kaart havo3-kaart--' + (vak.domein || 'exact') +
                 (binnenkort ? ' havo3-kaart--binnenkort' : '');

  var rechtsboven, balk, voet;
  if (binnenkort) {
    rechtsboven = '<span class="havo3-chip">Binnenkort</span>';
    balk = '';
    voet = '<span class="havo3-kaart__cijfer"><small>nog niet beschikbaar</small></span>';
  } else {
    el.href = vak.href;
    var d = leesVakData(vak);
    var vg = d.totaal ? Math.min(100, Math.round(d.gedaan / d.totaal * 100)) : 0;
    rechtsboven = '<span class="havo3-pct" title="Aantal verschillende proeftoetsen dat je gemaakt hebt">' +
      (d.totaal ? d.gedaan + ' / ' + d.totaal + ' toetsen' : 'nog geen toetsen') + '</span>';
    balk = '<div class="havo3-balk" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + vg +
      '" aria-label="' + d.gedaan + ' van ' + d.totaal + ' toetsen gemaakt"><div class="havo3-balk__vul" style="width:' + vg + '%"></div></div>';
    voet =
      '<span class="havo3-kaart__cijfer' + (d.klasse ? ' c-' + d.klasse : '') + '">' +
        (d.cijfer ? d.cijfer + ' <small>gem.</small>' : '<small>nog geen cijfer</small>') +
      '</span>';
  }

  el.innerHTML =
    '<div class="havo3-kaart__top">' +
      '<span class="havo3-kaart__icoon" data-kort="' + vakKort(vak) + '" aria-hidden="true">' + escH(vakKort(vak)) + '</span>' + rechtsboven +
    '</div>' +
    '<div><p class="havo3-kaart__naam">' + vak.titel +
      (!binnenkort && NIEUW_OPEN[vak.vakId] ? ' <span class="havo3-nieuw">+' + NIEUW_OPEN[vak.vakId] + ' nieuw</span>' : '') + '</p>' +
      '<p class="havo3-kaart__hfd">' + (vak.beschrijving || '') + '</p></div>' +
    balk +
    '<div class="havo3-kaart__voet">' + voet + '</div>';

  if (!binnenkort) {
    el.addEventListener('click', function (e) {
      e.preventDefault();
      openInIframe(vak.href, vak.icoon, vak.titel);
    });
  }
  return el;
}

// ── Startpagina: Ga verder · Deze week · Nieuw toegevoegd · Laatst gemaakt ──
// Claude Design (2026-10-28): https://claude.ai/artifact/XoUZ37btF9JxP2crvVynTV
// "Nieuw" komt uit manifest examenInfo[id][1] = git-datum waarop het databestand
// werd toegevoegd (tools/build_hoofdstukken.js). Schrijft niets.
var NIEUW_DAGEN = 7;
var NIEUW_OPEN = {};   // vakId → aantal nieuwe, nog niet gemaakte toetsen (voor de vakkaart)
var DAG_KORT = ['zo', 'ma', 'di', 'wo', 'do', 'vr', 'za'];
var MAAND_KORT = ['jan', 'feb', 'mrt', 'apr', 'mei', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov', 'dec'];

function startManifest(vakId) {
  return (window.DURU_HOOFDSTUKKEN && window.DURU_HOOFDSTUKKEN.vakken &&
          window.DURU_HOOFDSTUKKEN.vakken[vakId]) || {};
}
// Tijdstip van een poging: att_<ms> of "28-10-2026, 20:15" — nooit new Date(tekst) (leest 10 mei).
function pogingTijd(h) {
  var m = /^att_(\d{12,})/.exec(h.attemptId || '');
  if (m) return Number(m[1]);
  m = /^(\d\d?)-(\d\d?)-(\d{4}),?\s+(\d\d?):(\d\d)/.exec(h.datum || '');
  return m ? new Date(+m[3], m[2] - 1, +m[1], +m[4], +m[5]).getTime() : 0;
}
function isoDag(d) {
  return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
}
function dagLabel(t, metTijd) {
  var d = new Date(t), nu = new Date();
  var dagen = Math.round((new Date(nu.getFullYear(), nu.getMonth(), nu.getDate()) -
                          new Date(d.getFullYear(), d.getMonth(), d.getDate())) / 864e5);
  var tijd = metTijd ? ' ' + ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2) : '';
  if (dagen === 0) return 'vandaag' + tijd;
  if (dagen === 1) return 'gisteren' + tijd;
  if (dagen < 7) return DAG_KORT[d.getDay()] + ' ' + d.getDate() + ' ' + MAAND_KORT[d.getMonth()] + tijd;
  return d.getDate() + ' ' + MAAND_KORT[d.getMonth()];
}
function escH(s) {
  return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function startData() {
  var vakken = VAKKEN.filter(function (v) { return !v.archief && !v.binnenkort && v.sleutel; });
  var pogingen = [], gedaan = {};
  vakken.forEach(function (vak) {
    var EX = {};
    try { EX = JSON.parse(localStorage.getItem(vak.sleutel + '_examens_v1') || '{}') || {}; } catch (e) { /* leeg */ }
    var g = gedaan[vak.vakId] = {};
    (EX.history || []).forEach(function (h) {
      if (!h || typeof h.pct !== 'number') return;
      if (h.examId) g[h.examId] = 1;
      pogingen.push({ vak: vak, h: h, t: pogingTijd(h) });
    });
  });
  pogingen.sort(function (a, b) { return b.t - a.t; });
  return { vakken: vakken, pogingen: pogingen, gedaan: gedaan };
}

// Nieuwe toetsen van de laatste NIEUW_DAGEN dagen, per vak + hoofdstuk (datum = nieuwste toevoeging).
function nieuweGroepen(d) {
  var grens = new Date(); grens.setDate(grens.getDate() - NIEUW_DAGEN);
  grens = isoDag(grens);
  var per = {}, lijst = [];
  d.vakken.forEach(function (vak) {
    var M = startManifest(vak.vakId), info = M.examenInfo || {}, hf = M.examenHoofdstuk || {};
    Object.keys(info).forEach(function (id) {
      var datum = info[id][1];
      if (datum <= grens) return;
      var k = vak.vakId + '|' + hf[id];
      if (!per[k]) lijst.push(per[k] = { vak: vak, datum: datum, nr: hf[id], ids: [], open: [] });
      if (datum > per[k].datum) per[k].datum = datum;
      per[k].ids.push(id);
      if (!d.gedaan[vak.vakId][id]) per[k].open.push(id);
    });
  });
  lijst.sort(function (a, b) { return a.datum < b.datum ? 1 : a.datum > b.datum ? -1 : 0; });
  return lijst;
}

function hfNaam(vakId, nr) {
  var HF = window.DURU_HF, m = HF && HF.meta(vakId, nr);
  if (!m) return 'Overige toetsen';
  var k = HF.kort(vakId, nr);
  return (k === m.titel ? '' : k + ' ') + m.titel;
}

// Ga verder: hoofdstuk van de laatste poging, eerste open toets ná die toets
// (in manifestvolgorde). Hoofdstuk af → eerste open toets van de nieuwste groep.
function volgendeToets(d, groepen) {
  var p = d.pogingen[0];
  if (p) {
    var vakId = p.vak.vakId, M = startManifest(vakId), hf = M.examenHoofdstuk || {};
    var nr = hf[p.h.examId] != null ? hf[p.h.examId] : p.h.hoofdstuk;
    var ids = Object.keys(hf).filter(function (id) { return hf[id] === nr; });
    var g = d.gedaan[vakId], i = ids.indexOf(p.h.examId);
    var volg = ids.slice(i + 1).concat(ids.slice(0, i + 1)).filter(function (id) { return !g[id]; })[0];
    if (volg) {
      return { vak: p.vak, id: volg, titel: (M.examenInfo[volg] || [volg])[0], kop: hfNaam(vakId, nr),
               klaar: ids.filter(function (id) { return g[id]; }).length, totaal: ids.length };
    }
  }
  var n = groepen.filter(function (x) { return x.open.length; })[0];
  if (!n) return null;
  var info = startManifest(n.vak.vakId).examenInfo || {};
  return { vak: n.vak, id: n.open[0], titel: (info[n.open[0]] || [n.open[0]])[0], kop: hfNaam(n.vak.vakId, n.nr),
           klaar: n.ids.length - n.open.length, totaal: n.ids.length, nieuw: true };
}

function badgeHtml(vak) {
  return '<span class="hs-badge hs-d-' + (vak.domein || 'exact') + '" aria-hidden="true">' + escH(vakKort(vak)) + '</span>';
}

function berekenDagStreak(pogingen) {
  if (!pogingen || !pogingen.length) return 0;
  var dagen = {};
  pogingen.forEach(function (p) { if (p.t) dagen[isoDag(new Date(p.t))] = 1; });
  var d = new Date();
  if (!dagen[isoDag(d)]) d.setDate(d.getDate() - 1);
  var streak = 0;
  while (dagen[isoDag(d)]) {
    streak++;
    d.setDate(d.getDate() - 1);
  }
  return streak;
}

function renderStart() {
  var paneel = document.getElementById('start-paneel');
  var datumEl = document.getElementById('hero-datum');
  if (datumEl) {
    var s = new Date().toLocaleDateString('nl-NL', { weekday: 'long', day: 'numeric', month: 'long' });
    datumEl.textContent = s.charAt(0).toUpperCase() + s.slice(1);
  }
  if (!paneel) return;
  var C = window.DURU_CIJFER;
  var d = startData(), groepen = nieuweGroepen(d), volg = volgendeToets(d, groepen);
  NIEUW_OPEN = {};
  groepen.forEach(function (n) { NIEUW_OPEN[n.vak.vakId] = (NIEUW_OPEN[n.vak.vakId] || 0) + n.open.length; });

  var nu = new Date();
  var maandag = new Date(nu.getFullYear(), nu.getMonth(), nu.getDate() - ((nu.getDay() + 6) % 7)).getTime();
  var week = d.pogingen.filter(function (p) { return p.t >= maandag; });
  var weekGem = week.length ? C.tekst(C.gemiddelde(week.map(function (p) { return { c: C.vanPct(p.h.pct) }; }), 'c')) : '—';
  var streak = berekenDagStreak(d.pogingen);
  var nieuwTotaal = groepen.reduce(function (s, x) { return s + x.ids.length; }, 0);

  var h = '<div class="hs-rij hs-rij--top">';
  if (volg) {
    var vg = volg.totaal ? Math.round(volg.klaar / volg.totaal * 100) : 0;
    h += '<section class="hs-verder" aria-labelledby="hs-verder-kop">' +
      '<span class="hs-over">' + (volg.nieuw ? 'Nieuw voor jou' : 'Ga verder waar je was') + '</span>' +
      '<div><h2 id="hs-verder-kop">' + escH(volg.vak.titel) + ' · ' + escH(volg.kop) + '</h2>' +
      '<p>Volgende toets: <b>' + escH(volg.titel) + '</b></p></div>' +
      '<div class="hs-voortgang"><div class="hs-balk" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + vg +
        '" aria-label="' + volg.klaar + ' van ' + volg.totaal + ' gemaakt"><div style="width:' + vg + '%"></div></div>' +
      '<span>' + volg.klaar + ' van ' + volg.totaal + ' gemaakt</span></div>' +
      '<div class="hs-knoppen">' +
        '<button type="button" class="hs-knop" data-start-vak="' + escH(volg.vak.vakId) + '" data-start-id="' + escH(volg.id) + '">' +
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg>Start toets</button>' +
        '<button type="button" class="hs-knop hs-knop--rand" data-open-vak="' + escH(volg.vak.vakId) + '">Naar ' + escH(volg.vak.titel) + '</button>' +
      '</div></section>';
  }
  h += '<section class="hs-kaart hs-week" aria-label="Deze week">' +
    '<span class="hs-over">Deze week</span>' +
    '<div class="hs-getallen hs-getallen--3"><div><b>' + week.length + '</b><span>pogingen</span></div>' +
    '<div><b>' + weekGem + '</b><span>gemiddeld cijfer</span></div>' +
    '<div><b>' + (streak ? '🔥 ' + streak : '0') + '</b><span>' + (streak === 1 ? 'dag op rij' : 'dagen op rij') + '</span></div></div>' +
    (nieuwTotaal ? '<div class="hs-nieuwtip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.8H20l-4.9 3.6 1.9 5.8L12 14.6 7 18.2l1.9-5.8L4 8.8h6.1z"/></svg>' +
      '<span><b>' + nieuwTotaal + ' nieuwe toetsen</b> in de laatste ' + NIEUW_DAGEN + ' dagen</span></div>' : '') +
    '</section></div>';

  h += '<div class="hs-rij hs-rij--lijsten">';
  if (groepen.length) {
    h += '<section class="hs-kaart" aria-labelledby="hs-nieuw-kop"><div class="hs-kop"><h2 id="hs-nieuw-kop">Nieuw toegevoegd</h2>' +
      (groepen.length > 3 ? '<button type="button" class="hs-link hs-meer" data-meer="1" aria-expanded="false">Toon alle ' + groepen.length + '</button>'
        : '<span>laatste ' + NIEUW_DAGEN + ' dagen</span>') + '</div><ul class="hs-lijst hs-lijst--nieuw">';
    groepen.forEach(function (n, i) {
      var klaar = !n.open.length;
      h += '<li' + (i >= 3 ? ' class="hs-x' + (i >= 4 ? '' : '3') + '"' : '') + '><button type="button" class="hs-regel" data-open-vak="' + escH(n.vak.vakId) + '" data-scherm="examens">' +
        badgeHtml(n.vak) + '<span class="hs-tekst"><b>' + escH(n.vak.titel) + ' · ' + escH(hfNaam(n.vak.vakId, n.nr)) + '</b>' +
        '<small>' + n.ids.length + (n.ids.length === 1 ? ' toets' : ' toetsen') + ' · ' + dagLabel(new Date(n.datum + 'T12:00:00').getTime()) + '</small></span>' +
        '<span class="hs-chip ' + (klaar ? 'hs-chip--klaar' : 'hs-chip--open') + '">' +
          (klaar ? 'Alles gemaakt' : (n.ids.length - n.open.length) + ' / ' + n.ids.length) + '</span></button></li>';
    });
    h += '</ul></section>';
  }
  if (d.pogingen.length) {
    h += '<section class="hs-kaart" aria-labelledby="hs-laatst-kop"><div class="hs-kop"><h2 id="hs-laatst-kop">Laatst gemaakt</h2>' +
      '<button type="button" class="hs-link" data-naar-logboek="1">Alle resultaten</button></div><ul class="hs-lijst hs-lijst--laatst">';
    d.pogingen.slice(0, 4).forEach(function (p) {
      var c = C.vanPct(p.h.pct), kan = !!(p.h.antwoorden && p.h.attemptId);
      var duur = p.h.duurSec ? ' · ' + Math.max(1, Math.round(p.h.duurSec / 60)) + ' min' : '';
      h += '<li><div class="hs-regel hs-regel--poging">' + badgeHtml(p.vak) +
        '<span class="hs-tekst"><b>' + escH(p.h.examTitel || p.h.examId) + '</b>' +
        '<small>' + escH(p.vak.titel) + ' · ' + (p.t ? dagLabel(p.t, true) : escH(p.h.datum || '')) + duur + '</small></span>' +
        (kan ? '<button type="button" class="hs-link" data-fouten-vak="' + escH(p.vak.vakId) + '" data-fouten-id="' + escH(p.h.attemptId) + '">Fouten</button>' : '') +
        '<span class="hs-cijfer c-' + C.klasse(c) + '">' + C.tekst(c) + '</span></div></li>';
    });
    h += '</ul></section>';
  }
  h += '</div>';
  paneel.innerHTML = h;
}

// Opent een vak en voert daarna een actie uit in de vak-site (toets starten, review, toetslijst).
function openVakMet(vakId, actie) {
  var vak = VAKKEN.filter(function (v) { return !v.archief && v.vakId === vakId; })[0];
  var frame = document.getElementById('vak-frame');
  if (!vak || !frame) return;
  if (actie) {
    frame.addEventListener('load', function () {
      try { actie(frame.contentWindow.DURU); } catch (err) { /* vak toont dan zijn startpagina */ }
    }, { once: true });
  }
  openInIframe(vak.href, vak.icoon, vak.titel);
}

document.addEventListener('click', function (e) {
  if (!e.target.closest || !e.target.closest('#start-paneel')) return;
  var b = e.target.closest('[data-start-id],[data-fouten-id],[data-open-vak],[data-naar-logboek],[data-meer]');
  if (!b) return;
  if (b.hasAttribute('data-meer')) {
    var open = b.closest('.hs-kaart').classList.toggle('hs-alle');
    b.setAttribute('aria-expanded', open);
    b.textContent = open ? 'Toon minder' : 'Toon alle ' + b.closest('.hs-kaart').querySelectorAll('li').length;
  } else if (b.hasAttribute('data-start-id')) {
    var id = b.getAttribute('data-start-id');
    openVakMet(b.getAttribute('data-start-vak'), function (DURU) { DURU.examenStart(id); });
  } else if (b.hasAttribute('data-fouten-id')) {
    var att = b.getAttribute('data-fouten-id');
    openVakMet(b.getAttribute('data-fouten-vak'), function (DURU) { DURU.renderPastAttemptReview(att); });
  } else if (b.hasAttribute('data-open-vak')) {
    var scherm = b.getAttribute('data-scherm');
    openVakMet(b.getAttribute('data-open-vak'), scherm ? function (DURU) { DURU.gaNaar(scherm); } : null);
  } else {
    var tab = document.querySelector('.hub-tab[data-target="statistieken-view"]');
    if (tab) tab.click();
  }
});

var ACTIEF_DOMEIN = 'alle';

function renderDomeinFilter(grid) {
  var vakkenKop = document.querySelector('.hs-vakkenkop');
  if (!vakkenKop) return;
  var bar = document.getElementById('domein-filter-rij');
  if (!bar) {
    bar = document.createElement('div');
    bar.id = 'domein-filter-rij';
    bar.className = 'hs-filter-rij';
    bar.setAttribute('role', 'group');
    bar.setAttribute('aria-label', 'Filter vakken op gebied');
    vakkenKop.insertAdjacentElement('afterend', bar);
  }
  var opties = [{ id: 'alle', titel: 'Alle' }].concat(DOMEINEN.map(function (d) {
    return { id: d.id, titel: d.titel };
  }));
  bar.innerHTML = opties.map(function (o) {
    var aan = ACTIEF_DOMEIN === o.id;
    return '<button type="button" class="hs-filter-pill' + (aan ? ' actief' : '') + '" data-domein="' + escH(o.id) + '" aria-pressed="' + aan + '">' + escH(o.titel) + '</button>';
  }).join('');
  bar.querySelectorAll('.hs-filter-pill').forEach(function (btn) {
    btn.addEventListener('click', function () {
      ACTIEF_DOMEIN = btn.getAttribute('data-domein') || 'alle';
      renderDomeinFilter(grid);
      grid.querySelectorAll('.havo3-domein').forEach(function (sec) {
        sec.hidden = ACTIEF_DOMEIN !== 'alle' && !sec.classList.contains('d-' + ACTIEF_DOMEIN);
      });
    });
  });
  grid.querySelectorAll('.havo3-domein').forEach(function (sec) {
    sec.hidden = ACTIEF_DOMEIN !== 'alle' && !sec.classList.contains('d-' + ACTIEF_DOMEIN);
  });
}

function renderVakken() {
  renderStart();
  var grid = document.getElementById('vakken-grid');
  if (!grid) return;
  grid.innerHTML = '';

  // Splits actieve (HAVO 3) vakken en gearchiveerde (MAVO 2) vakken.
  var actief = [];
  var archief = [];
  VAKKEN.forEach(function (vak) {
    (vak.archief ? archief : actief).push(vak);
  });

  if (actief.length === 0) {
    // Nog geen enkel HAVO 3-vak: vriendelijke placeholder.
    grid.classList.remove('heeft-domeinen');
    var ph = document.createElement('div');
    ph.className = 'havo3-placeholder';
    ph.innerHTML =
      '<span class="havo3-placeholder__icoon" aria-hidden="true">📘</span>' +
      '<strong>HAVO 3 vakken komen eraan</strong>' +
      '<span>Zodra Duru een hoofdstuk af heeft, voegen we het materiaal toe en maken we de toetsen klaar.</span>';
    grid.appendChild(ph);
  } else {
    // Groepeer actieve vakken per vakgebied (domein) in aparte secties.
    grid.classList.add('heeft-domeinen');
    DOMEINEN.forEach(function (dom) {
      var vakken = actief.filter(function (v) { return (v.domein || 'exact') === dom.id; });
      if (vakken.length === 0) return;

      var sectie = document.createElement('section');
      sectie.className = 'havo3-domein d-' + dom.id;
      sectie.innerHTML =
        '<div class="havo3-domein__kop">' +
          '<span class="havo3-domein__streep" aria-hidden="true"></span>' +
          '<h2>' + dom.titel + '</h2><span>' + dom.sub + '</span>' +
        '</div>';

      var g = document.createElement('div');
      g.className = 'havo3-grid';
      vakken.forEach(function (v) { g.appendChild(maakVakKaartHavo3(v)); });
      sectie.appendChild(g);
      grid.appendChild(sectie);
    });
    renderDomeinFilter(grid);
  }

  // Arşiv (MAVO 2) — inklapbare sectie onder het grid.
  if (archief.length > 0) renderArchief(archief);
}

// Schooljaar → niveau-label (voor de archief-koppen). Vul aan bij nieuw jaar.
var JAAR_NIVEAU = {
  '2025-2026': 'MAVO 2',
  '2026-2027': 'HAVO 3'
};

/**
 * Rendert de inklapbare "Archief"-sectie, gegroepeerd PER SCHOOLJAAR
 * (nieuwste jaar bovenaan). Elk vak valt onder zijn `jaar` (default 2025-2026).
 * @param {Array} archief
 */
function renderArchief(archief) {
  var grid = document.getElementById('vakken-grid');
  if (!grid || !grid.parentNode) return;
  if (document.getElementById('archief-sectie')) return; // niet dubbel renderen

  // Groepeer per schooljaar.
  var perJaar = {};
  archief.forEach(function(vak) {
    var j = vak.jaar || '2025-2026';
    (perJaar[j] = perJaar[j] || []).push(vak);
  });
  var jaren = Object.keys(perJaar).sort().reverse(); // nieuwste eerst

  var sectie = document.createElement('section');
  sectie.className = 'archief-sectie';
  sectie.id = 'archief-sectie';
  sectie.setAttribute('aria-label', 'Archief vorige schooljaren');

  var toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'archief-toggle';
  toggle.setAttribute('aria-expanded', 'false');
  toggle.setAttribute('aria-controls', 'archief-inhoud');
  toggle.innerHTML =
    '<span class="archief-toggle__label">Archief — vorige schooljaren</span>' +
    '<span class="archief-pijl" aria-hidden="true">▾</span>';

  var inhoud = document.createElement('div');
  inhoud.className = 'archief-inhoud';
  inhoud.id = 'archief-inhoud';
  inhoud.hidden = true;

  jaren.forEach(function(j) {
    var groep = document.createElement('div');
    groep.className = 'archief-jaar';
    var niveau = JAAR_NIVEAU[j] ? ' · ' + JAAR_NIVEAU[j] : '';
    groep.innerHTML = '<h3 class="archief-jaar__kop">' + j + niveau + '</h3>';

    var g = document.createElement('div');
    g.className = 'archief-grid';
    perJaar[j].forEach(function(vak) { g.appendChild(bouwKaart(vak)); });
    groep.appendChild(g);
    inhoud.appendChild(groep);
  });

  toggle.addEventListener('click', function() {
    var open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', open ? 'false' : 'true');
    inhoud.hidden = open;
    var pijl = toggle.querySelector('.archief-pijl');
    if (pijl) pijl.textContent = open ? '▾' : '▴';
  });

  sectie.appendChild(toggle);
  sectie.appendChild(inhoud);
  // Direct na het grid plaatsen, vóór de tip-banner.
  grid.parentNode.insertBefore(sectie, grid.nextSibling);
}

// ── Init bij DOM-gereed ───────────────────────────────────
document.addEventListener('DOMContentLoaded', function() {

  // ── Thema-schakelaar (licht/donker) ─────────────────────────
  // Keuze in localStorage 'duru_hub_theme' ('light'/'dark'). Zonder
  // keuze volgt de site het OS. Het <head>-script heeft de .dark-klasse
  // al gezet vóór het renderen; hier houden we knop-icoon + klik bij.
  (function initTheme() {
    var THEME_KEY = 'duru_hub_theme';
    var btn = document.getElementById('theme-toggle');
    var mq = window.matchMedia('(prefers-color-scheme: dark)');

    function opgeslagen() {
      try { return localStorage.getItem(THEME_KEY); } catch (e) { return null; }
    }
    // Eenmalig: oude keuze onder user_<naam>_duru_hub_theme overnemen.
    try {
      if (!opgeslagen() && getActiveUser()) {
        var oud = originalGetItem.call(localStorage, 'user_' + getActiveUser() + '_' + THEME_KEY);
        if (oud) originalSetItem.call(localStorage, THEME_KEY, oud);
      }
    } catch (e) { /* geen toegang tot opslag */ }
    function isDonker() {
      var k = opgeslagen();
      return k ? k === 'dark' : mq.matches;
    }
    function pasToe(donker) {
      document.documentElement.classList.toggle('dark', donker);
      if (btn) {
        // Toon het icoon van de modus waar je NAARTOE schakelt.
        btn.innerHTML = '<svg class="hic" viewBox="0 0 24 24" aria-hidden="true">' + (donker
          ? '<circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M1 12h2M21 12h2M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42"/>'
          : '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>') + '</svg>';
        btn.setAttribute('aria-pressed', String(donker));
      }
    }

    pasToe(isDonker());

    if (btn) {
      btn.addEventListener('click', function() {
        var nieuwDonker = !document.documentElement.classList.contains('dark');
        try { localStorage.setItem(THEME_KEY, nieuwDonker ? 'dark' : 'light'); } catch (e) {}
        pasToe(nieuwDonker);
      });
    }

    // Volg live het OS-thema zolang de gebruiker zelf niets koos.
    var onSysteem = function() { if (!opgeslagen()) pasToe(mq.matches); };
    if (mq.addEventListener) mq.addEventListener('change', onSysteem);
    else if (mq.addListener) mq.addListener(onSysteem);
  })();

  var isGitHubPages = window.location.hostname.indexOf('github.io') !== -1;

  /* Ingetrokken / verwijderde toetsen: pogingen mogen niet meer meegeteld of gesynchroniseerd worden */
  var VERWIJDERDE_EXAMENS = {
    "ex-h3-ak-72": 1, "ex-h3-ak-73": 1, "ex-h3-ak-74": 1, "ex-h3-ak-75": 1, "ex-h3-ak-76": 1,
    "ex-h3-ak-77": 1, "ex-h3-ak-78": 1, "ex-h3-ak-79": 1, "ex-h3-ak-80": 1, "ex-h3-ak-81": 1
  };
  /* Losse pogingen die nooit door Duru gemaakt zijn (2026-11-06: headless testrun van de
     ontwikkelaar synchroniseerde 10 lege 0/20-pogingen naar scores_v2/duru). Per attemptId,
     zodat de samenvoeger ze op elk apparaat laat vallen — gewoon wissen in de cloud werkt niet,
     elk apparaat met een lokale kopie zou ze terugzetten (samenvoegen = union). */
  var VERWIJDERDE_POGINGEN = {
    "att_1793987724267": 1, "att_1793987726393": 1, "att_1793987728408": 1, "att_1793987730563": 1,
    "att_1793987732614": 1, "att_1793987734657": 1, "att_1793987736705": 1, "att_1793987738978": 1,
    "att_1793987741156": 1, "att_1793987743245": 1
  };
  function isVerwijderd(att) {
    return !att || !att.examId || VERWIJDERDE_EXAMENS[att.examId] || VERWIJDERDE_POGINGEN[att.attemptId];
  }

  function schoonVerwijderdeExamensOp() {
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (k && (k.indexOf("_examens_") !== -1 || k.indexOf("_examens") !== -1)) {
          var raw = localStorage.getItem(k);
          if (!raw) continue;
          var hasDeleted = false;
          Object.keys(VERWIJDERDE_EXAMENS).concat(Object.keys(VERWIJDERDE_POGINGEN)).forEach(function (did) {
            if (raw.indexOf(did) !== -1) hasDeleted = true;
          });
          if (!hasDeleted) continue;
          var parsed = JSON.parse(raw);
          if (!parsed) continue;
          var dirty = false;
          if (Array.isArray(parsed.history)) {
            var schoon = parsed.history.filter(function (h) {
              return !(h && (VERWIJDERDE_EXAMENS[h.examId] || VERWIJDERDE_POGINGEN[h.attemptId]));
            });
            if (schoon.length !== parsed.history.length) {
              parsed.history = schoon;
              dirty = true;
            }
          }
          if (parsed.beste) {
            Object.keys(VERWIJDERDE_EXAMENS).forEach(function (did) {
              if (parsed.beste[did] !== undefined) { delete parsed.beste[did]; dirty = true; }
            });
          }
          if (parsed.laatste) {
            Object.keys(VERWIJDERDE_EXAMENS).forEach(function (did) {
              if (parsed.laatste[did] !== undefined) { delete parsed.laatste[did]; dirty = true; }
            });
          }
          if (dirty) {
            localStorage.setItem(k, JSON.stringify(parsed));
          }
        }
      }
    } catch (e) {
      console.warn("Fout bij opschonen verwijderde examens:", e);
    }
  }
  schoonVerwijderdeExamensOp();

  /* ⚠️ PURE samenvoeger: krijgt {key, val}-items uit ALLE bronnen (cloud,
     server, localStorage) en geeft {sleutel: samengevoegde waarde} terug.
     Schrijft zelf niets, zodat zowel het lees- als het schrijfpad van de sync
     hem kan gebruiken. De regel die hij afdwingt: SAMENVOEGEN MAG GROEIEN,
     NOOIT KRIMPEN — XP/streak/pogingen via max, medailles en history via union.
     Zie CLAUDE.md → "Bulut senkron & birleştirme değişmezi". */
  function mergeScoreItems(items) {
    if (!Array.isArray(items)) return {};
    var allKeys = {};
    items.forEach(function(item) {
      if (item && item.key) {
        allKeys[item.key] = true;
      }
    });

    var resultaat = {};

    Object.keys(allKeys).forEach(function(key) {
      var newVal = null;
      var bronnen = items;

      if (key === 'begrijpend_lezen_history') {
        var uniqueAttemptsBL = {};
        bronnen.forEach(function(item) {
          if (item && item.key === key && Array.isArray(item.val)) {
            item.val.forEach(function(att) {
              var uniqId = att.timestamp || (att.startingText + '_' + att.grade + '_' + att.score);
              uniqueAttemptsBL[uniqId] = att;
            });
          }
        });
        var mergedBL = Object.keys(uniqueAttemptsBL).map(function(k) { return uniqueAttemptsBL[k]; });
        mergedBL.sort(function(a, b) {
          return new Date(b.timestamp).getTime() - new Date(a.timestamp).getTime();
        });
        newVal = mergedBL;
      } 
      else if (key.indexOf('_examens_v1') !== -1) {
        var uniqueAttempts = {};
        bronnen.forEach(function(item) {
          if (item && item.key === key && item.val && Array.isArray(item.val.history)) {
            item.val.history.forEach(function(att) {
              if (isVerwijderd(att)) return;
              var uniqId = att.attemptId || (att.examId + '_' + att.datum + '_' + att.pct);
              uniqueAttempts[uniqId] = att;
            });
          }
        });
        var mergedHistory = Object.keys(uniqueAttempts).map(function(k) { return uniqueAttempts[k]; });
        mergedHistory.sort(function(a, b) {
          return parseAttemptDate(b) - parseAttemptDate(a);
        });
        
        var beste = {};
        var laatste = {};
        mergedHistory.forEach(function(att) {
          if (att.examId && !VERWIJDERDE_EXAMENS[att.examId]) {
            if (laatste[att.examId] === undefined) {
              laatste[att.examId] = att.pct;
            }
            if (beste[att.examId] === undefined || att.pct > beste[att.examId]) {
              beste[att.examId] = att.pct;
            }
          }
        });
        
        newVal = {
          beste: beste,
          laatste: laatste,
          history: mergedHistory
        };
      } 
      else if (key.indexOf('_v1') !== -1) {
        var xp = 0;
        var maxStreak = 0;
        var badges = {};
        var besteTopic = {};
        var gedaan = {};
        var pogingen = {};
        var titels = {};
        
        bronnen.forEach(function(item) {
          if (item && item.key === key && item.val) {
            var val = item.val;
            if (val.xp && val.xp > xp) xp = val.xp;
            if (val.streak && val.streak > maxStreak) maxStreak = val.streak;
            if (val.maxStreak && val.maxStreak > maxStreak) maxStreak = val.maxStreak;
            if (val.badges) {
              Object.keys(val.badges).forEach(function(bid) {
                badges[bid] = val.badges[bid];
              });
            }
            if (val.beste) {
              Object.keys(val.beste).forEach(function(tid) {
                if (besteTopic[tid] === undefined || val.beste[tid] > besteTopic[tid]) {
                  besteTopic[tid] = val.beste[tid];
                }
              });
            }
            if (val.gedaan) {
              Object.keys(val.gedaan).forEach(function(tid) {
                gedaan[tid] = val.gedaan[tid];
              });
            }
            if (val.pogingen) {
              Object.keys(val.pogingen).forEach(function(tid) {
                if (pogingen[tid] === undefined || val.pogingen[tid] > pogingen[tid]) {
                  pogingen[tid] = val.pogingen[tid];
                }
              });
            }
            if (val.titels) {
              Object.keys(val.titels).forEach(function(tid) {
                titels[tid] = val.titels[tid];
              });
            }
          }
        });
        
        newVal = {
          xp: xp,
          streak: maxStreak,
          badges: badges,
          beste: besteTopic,
          gedaan: gedaan,
          pogingen: pogingen,
          titels: titels
        };
      }
      
      if (newVal) resultaat[key] = newVal;
    });

    return resultaat;
  }

  /* Schrijft de samenvoeging naar localStorage. De LOKALE waarde gaat als extra
     bron mee: vóór 2026-09-20 gebeurde dat niet en werd alles wat alléén lokaal
     bestond (XP, medailles, pogingen, history) overschreven door wat de cloud
     toevallig had — 865 XP en 5 medailles werden 95 XP en 1 medaille. */
  /* voorGebruiker (optioneel): schrijf onder user_<naam>_ in plaats van onder
     de actieve gebruiker. Zo haalt het ouderpaneel Duru's cloud-knoop binnen
     (alleen lezen): rechtstreeks via de originele Storage-methodes, dus zonder
     push — een ouderapparaat mag nooit namens Duru naar de cloud schrijven. */
  function restoreScores(data, voorGebruiker) {
    if (!Array.isArray(data)) return 0;

    var lees = function (key) { return localStorage.getItem(key); };
    var schrijf = function (key, val) { localStorage.setItem(key, val); };
    if (voorGebruiker) {
      var pre = 'user_' + voorGebruiker + '_';
      lees = function (key) { return originalGetItem.call(localStorage, pre + key); };
      schrijf = function (key, val) { originalSetItem.call(localStorage, pre + key, val); };
    }

    var bronnen = data.slice();
    var sleutels = {};
    data.forEach(function(item) { if (item && item.key) sleutels[item.key] = true; });
    Object.keys(sleutels).forEach(function(key) {
      try {
        var lokaalRuw = lees(key);
        if (lokaalRuw) bronnen.push({ key: key, val: JSON.parse(lokaalRuw) });
      } catch (e) { /* onleesbare lokale waarde: alleen de andere bronnen */ }
    });

    var samengevoegd = mergeScoreItems(bronnen);
    var restoredCount = 0;
    Object.keys(samengevoegd).forEach(function(key) {
      var newValStr = JSON.stringify(samengevoegd[key]);
      if (lees(key) !== newValStr) {
        schrijf(key, newValStr);
        restoredCount++;
      }
    });

    return restoredCount;
  }

  /* cloud_sync.js zocht window.restoreScores en vond niets, dus viel het terug
     op zijn eigen blinde overschrijf-tak — de directe oorzaak van het verlies op
     2026-09-20. Beide expliciet exporteren: DURU_MERGE beschermt óók het
     schrijfpad, zodat een verarmde localStorage de cloud niet kan uitkleden. */
  window.restoreScores = restoreScores;
  window.DURU_MERGE = mergeScoreItems;

  function migratePreExistingLocalScores(username) {
    var unprefixedData = [];
    var originalGetItem = window.Storage.prototype.getItem;
    var originalSetItem = window.Storage.prototype.setItem;
    
    for (var i = 0; i < localStorage.length; i++) {
      var key = localStorage.key(i);
      if (key && (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0)) {
        if (key.indexOf('user_') !== 0) {
          if (key === 'duru_active_user' || key === 'duru_users' || key === 'duru_backup_imported' || key === 'duru_encrypted_backup' || key === 'duru_hub_theme') {
            continue;
          }
          var valStr = originalGetItem.call(localStorage, key);
          if (valStr) {
            try {
              var val = JSON.parse(valStr);
              unprefixedData.push({ key: key, val: val });
            } catch (e) {
              console.warn('Failed to parse local unprefixed key:', key, e);
            }
          }
        }
      }
    }
    
    if (unprefixedData.length > 0) {
      var prevActiveUser = originalGetItem.call(localStorage, 'duru_active_user');
      originalSetItem.call(localStorage, 'duru_active_user', username);
      
      restoreScores(unprefixedData);
      
      var originalRemoveItem = window.Storage.prototype.removeItem;
      unprefixedData.forEach(function(item) {
        originalRemoveItem.call(localStorage, item.key);
      });
      
      if (prevActiveUser) {
        originalSetItem.call(localStorage, 'duru_active_user', prevActiveUser);
      } else {
        originalRemoveItem.call(localStorage, 'duru_active_user');
      }
    }
  }

  // We initialize the User Authentication interface
  initUserAuth();

  if (!isGitHubPages && getActiveUser()) {
    // Restore scores from server database on load if logged in (merging all historical logs)
    fetch('/api/score?t=' + new Date().getTime())
      .then(function(res) {
        if (!res.ok) throw new Error('HTTP status ' + res.status);
        return res.json();
      })
      .then(function(data) {
        var count = restoreScores(data);
        if (count > 0) {
          window.location.reload();
        }
      })
      .catch(function(err) {
        console.warn('Could not restore scores from server:', err);
      });
  }

  function parseAttemptDate(att) {
    if (att.attemptId && att.attemptId.indexOf('att_') === 0) {
      var ts = parseInt(att.attemptId.replace('att_', ''), 10);
      if (!isNaN(ts)) return ts;
    }
    if (att.datum) {
      var clean = att.datum.replace(',', '');
      var parts = clean.split(' ');
      if (parts.length >= 2) {
        var dParts = parts[0].split('-');
        var tParts = parts[1].split(':');
        if (dParts.length === 3 && tParts.length >= 2) {
          return new Date(dParts[2], dParts[1] - 1, dParts[0], tParts[0], tParts[1]).getTime();
        }
      }
    }
    return 0;
  }

  function initUserAuth() {
    var overlay = document.getElementById('login-overlay');
    var userStatus = document.getElementById('user-status-container');
    var userDisplay = document.getElementById('user-display-name-text');
    var logoutBtn = document.getElementById('logout-btn');

    var tabLogin = document.getElementById('auth-tab-login');
    var tabRegister = document.getElementById('auth-tab-register');
    var confirmContainer = document.getElementById('auth-confirm-container');
    var rememberContainer = document.getElementById('auth-remember-container');
    var submitBtn = document.getElementById('auth-submit-btn');
    var errorEl = document.getElementById('auth-error');

    var form = document.getElementById('auth-form');
    var usernameInput = document.getElementById('auth-username');
    var passwordInput = document.getElementById('auth-password');
    var confirmInput = document.getElementById('auth-password-confirm');
    var rememberInput = document.getElementById('auth-remember');

    var isRegisterMode = false;

    // 1. Check if user is logged in
    var activeUser = getActiveUser();
    if (activeUser) {
      if (overlay) overlay.style.display = 'none';
      if (userStatus) userStatus.style.display = 'flex';
      
      var isParentUser = (activeUser.toLowerCase() === 'baba' || activeUser.toLowerCase() === 'veli' || activeUser.toLowerCase() === 'mesut');
      if (userDisplay) {
        userDisplay.textContent = isParentUser ? ('👨‍👧 ' + (activeUser === 'baba' ? 'Baba' : activeUser) + ' (Veli)')
          : activeUser.charAt(0).toUpperCase() + activeUser.slice(1);
      }
      // Taal volgt de gebruiker: leerling Nederlands, ouder Turks.
      var logoutTekst = isParentUser ? 'Çıkış Yap' : 'Uitloggen';
      if (logoutBtn) {
        logoutBtn.querySelector('.logout-tekst').textContent = logoutTekst;
        logoutBtn.setAttribute('aria-label', logoutTekst);
        logoutBtn.title = logoutTekst;
      }

      // Always auto-migrate any unprefixed scores created in standalone tabs
      migratePreExistingLocalScores(activeUser);

      var ouderTab = document.getElementById('tab-ouder-btn');
      if (isParentUser) {
        if (ouderTab) ouderTab.style.display = 'inline-flex';
        setTimeout(function() {
          if (ouderTab) {
            ouderTab.click();
          }
        }, 150);
      } else {
        if (ouderTab) ouderTab.style.display = 'none';
      }
    } else {
      if (overlay) overlay.style.display = 'flex';
      if (userStatus) userStatus.style.display = 'none';
    }

    // Quick Login Buttons
    var quickDuru = document.getElementById('quick-login-duru');
    var quickBaba = document.getElementById('quick-login-baba');
    if (quickDuru) {
      quickDuru.addEventListener('click', function() {
        if (usernameInput) usernameInput.value = 'duru';
        if (passwordInput) passwordInput.value = '12341234';
        if (form) {
          var event = new Event('submit', { cancelable: true, bubbles: true });
          form.dispatchEvent(event);
        }
      });
    }
    // Veli: alleen de naam invullen — het wachtwoord typt de ouder zelf.
    // (Tot 2026-09-22 vulde deze knop '12341234' in = Duru's wachtwoord,
    //  dus Duru kwam met één klik in het ouderpaneel.)
    if (quickBaba) {
      quickBaba.addEventListener('click', function() {
        if (usernameInput) usernameInput.value = 'baba';
        if (passwordInput) { passwordInput.value = ''; passwordInput.focus(); }
      });
    }

    // 2. Tab switching
    var passLabel = document.getElementById('auth-pass-label');
    var togglePassBtn = document.getElementById('auth-toggle-pass');

    if (togglePassBtn && passwordInput) {
      togglePassBtn.addEventListener('click', function() {
        var isPwd = passwordInput.type === 'password';
        passwordInput.type = isPwd ? 'text' : 'password';
        togglePassBtn.setAttribute('aria-pressed', isPwd ? 'true' : 'false');
      });
    }

    if (tabLogin && tabRegister) {
      tabLogin.addEventListener('click', function() {
        isRegisterMode = false;
        tabLogin.style.borderBottom = '2px solid #064e3b';
        tabLogin.style.color = '#1d1d1f';
        tabLogin.style.fontWeight = '600';
        tabRegister.style.borderBottom = '2px solid transparent';
        tabRegister.style.color = '#6e6e73';
        tabRegister.style.fontWeight = '400';
        if (passLabel) passLabel.textContent = 'Şifre:';
        if (confirmContainer) confirmContainer.style.display = 'none';
        if (rememberContainer) rememberContainer.style.display = 'flex';
        if (submitBtn) submitBtn.textContent = 'Giriş Yap';
        if (errorEl) errorEl.style.display = 'none';
        if (confirmInput) confirmInput.required = false;
      });

      tabRegister.addEventListener('click', function() {
        isRegisterMode = true;
        tabRegister.style.borderBottom = '2px solid #064e3b';
        tabRegister.style.color = '#1d1d1f';
        tabRegister.style.fontWeight = '600';
        tabLogin.style.borderBottom = '2px solid transparent';
        tabLogin.style.color = '#6e6e73';
        tabLogin.style.fontWeight = '400';
        if (passLabel) passLabel.textContent = 'Şifre (Min. 8 rakam/karakter):';
        if (confirmContainer) confirmContainer.style.display = 'flex';
        if (rememberContainer) rememberContainer.style.display = 'none';
        if (submitBtn) submitBtn.textContent = 'Kayıt Ol';
        if (errorEl) errorEl.style.display = 'none';
        if (confirmInput) confirmInput.required = true;
      });
    }

    // 3. Form submit
    if (form) {
      form.addEventListener('submit', function(e) {
        e.preventDefault();
        if (errorEl) errorEl.style.display = 'none';

        var username = usernameInput.value.trim();
        var password = passwordInput.value;
        var rememberMe = rememberInput.checked;

        if (!username || !password) {
          showError('Vul alle velden in.');
          return;
        }

        if (isRegisterMode) {
          // Register mode
          if (password.length < 8) {
            showError('Wachtwoord moet minimaal 8 tekens lang zijn.');
            return;
          }

          if (password !== confirmInput.value) {
            showError('Wachtwoorden komen niet overeen.');
            return;
          }

          var uLower = username.toLowerCase();
          if (uLower === 'duru' || uLower === 'baba' || uLower === 'veli' || uLower === 'mesut') {
            showError('Deze gebruikersnaam is al gereserveerd.');
            return;
          }

          var users = getUsers();
          if (users[uLower]) {
            showError('Deze gebruikersnaam bestaat al.');
            return;
          }

          // Save new user
          registerLocalUser(username, password);
          migratePreExistingLocalScores(username);
          setActiveUser(username, true); // auto-remember on register
          window.location.reload();
        } else {
          // Login mode
          var uLower = username.toLowerCase();
          var users = getUsers();

          if (uLower === 'baba' || uLower === 'veli' || uLower === 'mesut') {
            // Veli-wachtwoord (2026-09-22). Vroeger werd elk wachtwoord van
            // ≥ 6 tekens geaccepteerd én opgeslagen — er was geen slot.
            // Nu: Duru's wachtwoord mag het nooit zijn; is er op dit apparaat
            // nog geen eigen veli-wachtwoord, dan wordt het eerste geldige
            // wachtwoord het veli-wachtwoord; daarna alleen dat.
            var zwak = !users[uLower] || users[uLower] === simpleHash('12341234');
            if (password === '12341234') {
              showError('Bu, Duru\'nun şifresi. Veli için farklı bir şifre yazın.');
              return;
            }
            if (zwak) {
              if (password.length < 6) {
                showError('Veli şifresi en az 6 karakter olmalı. Bu şifre bundan sonra veli şifresi olur.');
                return;
              }
              registerLocalUser(uLower, password);
            } else if (!validateLocalUser(uLower, password)) {
              showError('Şifre yanlış.');
              return;
            }
            setActiveUser(uLower, rememberMe);
            window.location.reload();
            return;
          }

          if (uLower === 'duru') {
            // Special login for duru
            if (password === '12341234') {
              // Check if already registered locally and backup imported
              var users = getUsers();
              var backupDone = localStorage.getItem('duru_backup_imported');
              if (users['duru'] && backupDone) {
                // Log in locally
                migratePreExistingLocalScores('duru');
                setActiveUser('duru', rememberMe);
                window.location.reload();
              } else {
                // First time login - try to decrypt scores_backup.json
                if (submitBtn) submitBtn.textContent = 'Voortgang laden...';
                // scores_backup.json is van de site gehaald (2026-11-06, was publiek); de voortgang komt
                // nu uit de cloud-sync. Bestaat het bestand lokaal nog (server.py), dan wordt het gebruikt.
                fetch('./scores_backup.json')
                  .then(function(res) { return res.ok ? res.json() : null; })
                  .catch(function() { return null; })
                  .then(function(data) {
                    if (!(data && data.encrypted && data.data)) data = null;
                      try {
                        var parsedScores = [];
                        if (data) {
                        var decryptedText = xorCipher(atob(data.data), 'duru:12341234');
                        // Oudere backup-export verloor niet-Latin1 tekens (bv. een "–" in
                        // examtitels) door een lossy Latin1-omzetting; die bytes komen terug
                        // als ongeldige controle-tekens die JSON.parse() laten crashen.
                        decryptedText = decryptedText.replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]/g, '–');
                        parsedScores = JSON.parse(decryptedText);
                        if (!parsedScores || !Array.isArray(parsedScores)) parsedScores = [];
                        }

                        // Import local pre-existing unprefixed keys
                        var originalGetItem = window.Storage.prototype.getItem;
                        for (var i = 0; i < localStorage.length; i++) {
                          var key = localStorage.key(i);
                          if (key && (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0)) {
                            if (key.indexOf('user_') !== 0) {
                              if (key === 'duru_active_user' || key === 'duru_users' || key === 'duru_backup_imported' || key === 'duru_encrypted_backup' || key === 'duru_hub_theme') {
                                continue;
                              }
                              var valStr = originalGetItem.call(localStorage, key);
                              if (valStr) {
                                try {
                                  var val = JSON.parse(valStr);
                                  parsedScores.push({ key: key, val: val });
                                } catch (e) {
                                  console.warn('Failed to parse local unprefixed key:', key, e);
                                }
                              }
                            }
                          }
                        }
                        
                        // Temporarily set active user so restoreScores writes to prefixed keys
                        setActiveUser('duru', rememberMe);
                        
                        // Restore (this will automatically merge the backup and the local unprefixed scores!)
                        restoreScores(parsedScores);

                        // Clean up the local unprefixed keys
                        var originalRemoveItem = window.Storage.prototype.removeItem;
                        var keysToRemove = [];
                        for (var i = 0; i < localStorage.length; i++) {
                          var key = localStorage.key(i);
                          if (key && (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0)) {
                            if (key.indexOf('user_') !== 0) {
                              if (key === 'duru_active_user' || key === 'duru_users' || key === 'duru_backup_imported' || key === 'duru_encrypted_backup' || key === 'duru_hub_theme') {
                                continue;
                              }
                              keysToRemove.push(key);
                            }
                          }
                        }
                        keysToRemove.forEach(function(k) {
                          originalRemoveItem.call(localStorage, k);
                        });
                        
                        // Register locally
                        registerLocalUser('duru', '12341234');
                        localStorage.setItem('duru_backup_imported', 'true');
                        
                        window.location.reload();
                      } catch (decErr) {
                        console.error(decErr);
                        showError('Fout bij het ontcijferen van de gegevens.');
                        clearActiveUser();
                        if (submitBtn) submitBtn.textContent = 'Giriş Yap';
                      }
                  });
              }
            } else {
              showError('Gebruikersnaam of wachtwoord onjuist.');
            }
          } else {
            // Regular user login
            if (validateLocalUser(username, password)) {
              migratePreExistingLocalScores(username);
              setActiveUser(username, rememberMe);
              window.location.reload();
            } else {
              showError('Gebruikersnaam of wachtwoord onjuist.');
            }
          }
        }
      });
    }

    // 4. Logout action
    if (logoutBtn) {
      logoutBtn.addEventListener('click', function() {
        clearActiveUser();
        window.location.reload();
      });
    }

    function showError(msg) {
      if (errorEl) {
        errorEl.textContent = msg;
        errorEl.style.display = 'block';
      }
    }
  }

  renderVakken();

  // Intercept local storage writes, reads, and deletes inside the iframe
  var frame = document.getElementById('vak-frame');
  if (frame) {
    frame.addEventListener('load', function() {
      var loading = document.getElementById('vak-loading');
      if (loading) loading.classList.remove('actief');
      try {
        var win = frame.contentWindow;
        if (!win || !win.Storage) return;
        
        // Override getItem
        win.Storage.prototype.getItem = function(key) {
          var prefixedKey = getPrefixedKey(key);
          return originalGetItem.call(this, prefixedKey);
        };
        
        // Override removeItem
        win.Storage.prototype.removeItem = function(key) {
          var prefixedKey = getPrefixedKey(key);
          originalRemoveItem.call(this, prefixedKey);
        };
        
        // Override setItem with sync logic
        win.Storage.prototype.setItem = function(key, value) {
          var prefixedKey = getPrefixedKey(key);
          veiligSchrijven(this, prefixedKey, value);
          
          if (isGitHubPages) return;
          
          // Wrap sync logic in try-catch to guarantee it never crashes the calling app
          try {
            if (key && (key.indexOf('duru_') === 0 || key.indexOf('begrijpend_lezen_') === 0)) {
              var parsedVal = null;
              try {
                parsedVal = JSON.parse(value);
              } catch (e) {
                parsedVal = value;
              }
              
              // Gebundeld versturen i.p.v. bij elk antwoord — zie queueScoreSync.
              queueScoreSync(key, parsedVal);
            }
          } catch (syncErr) {
            console.warn('Error in localStorage interception sync:', syncErr);
          }
        };
      } catch (e) {
        console.warn('Iframe storage interception bypassed or same-origin security blocked:', e);
      }
    });
  }

  // ── Terugknop ─────────────────────────────────────────
  var terugKnop = document.getElementById('terug-knop');
  if (terugKnop) {
    terugKnop.addEventListener('click', function() {
      sluitIframe(false);
    });
  }

  // ── Merk (logo + "Duru's Schoolhub") = terug naar start ─
  // Sluit een open vak-iframe, toont het vakken-overzicht en
  // scrolt naar boven. De href="./" blijft als fallback zonder JS.
  var merkHome = document.getElementById('merk-home');
  if (merkHome) {
    merkHome.addEventListener('click', function(e) {
      e.preventDefault();

      if (_iframeActief) sluitIframe(false);

      var vakkenTab = document.querySelector('.hub-tab[data-target="vakken-view"]');
      if (vakkenTab && !vakkenTab.classList.contains('active')) vakkenTab.click();

      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // ── Escape-toets sluit het iframe ─────────────────────
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape' && _iframeActief) {
      sluitIframe(false);
    }
  });

  // ── Browser Back-knop (popstate) ──────────────────────
  // Als de gebruiker op Terug klikt en de state bevat vakIframe,
  // sluiten we de iframe-shell in plaats van de pagina te verlaten.
  window.addEventListener('popstate', function(e) {
    if (_iframeActief) {
      // We zijn in iframe-modus: terug = grid tonen
      sluitIframe(true);
    }
  });

  // ── Begintoestand: als de pagina wordt geladen zonder state,
  //    zorg dat er een "baseline" history-entry bestaat zodat
  //    pushState later altijd een stap terug kan zetten.
  if (!history.state || !history.state.vakIframe) {
    history.replaceState({ vakIframe: false }, '', '');
  }

  // ── Deep link: ./#vak=<id> opent dat vak meteen in de iframe-shell.
  //    Een vak-site die los (buiten de hub) geopend wordt, stuurt hierheen
  //    door: los geopend ziet de site het user_<naam>_-voorvoegsel niet en
  //    toont dan 0 XP / "nog niet gedaan" (zie havo3/<vak>/index.html).
  var diep = /^#vak=([\w-]+)$/.exec(location.hash || '');
  if (diep) {
    history.replaceState({ vakIframe: false }, '', location.pathname + location.search);
    var doel = VAKKEN.filter(function (v) { return !v.archief && !v.binnenkort && v.vakId === diep[1]; })[0];
    if (doel) openInIframe(doel.href, doel.icoon, doel.titel);
  }
});
