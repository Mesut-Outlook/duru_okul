/* =========================================================
   Duru's Wiskunde (HAVO 3) — Bootstrap
   Maakt het globale DURU-object klaar VOORDAT de databestanden laden.
   Elk databestand roept DURU.register({...}) / DURU.registerExamen({...}) aan.
   Smoke-test-site: nog geen onderwerpen (oefenquizzes), alleen een proeftoets.
   ========================================================= */
(function () {
  window.DURU = window.DURU || {};

  // Nog geen hoofdstukken/onderwerpen — die komen zodra Duru materiaal aanlevert.
  DURU.hoofdstukken = [
    {
      // Herkansing van de schooltoets H3 (stof H1 + H2). nr 91 = alleen een sleutel; getoond als `label`.
      nr: 91,
      label: "Herkansing H3",
      titel: "Herkansing toets H3",
      icoon: "🔁",
      kleur: "#ea580c",
      beschrijving: "Per toetsvraag van de herkansing één toets van 10 vragen: snijpunt lijnen, substitueren, exponentiële groei, haakjes & berg/dal, parabolen herkennen, top, nulpunten, brug en tabel."
    },
    {
      nr: 1,
      titel: "Lineaire en exponentiële formules",
      icoon: "📈",
      kleur: "#c2185b",
      beschrijving: "§1.1 Lineaire formules opstellen (richtingscoëfficiënt, startgetal, evenwijdige lijnen), §1.2 Lijnen snijden (snijpunt berekenen) en §1.3 Formules substitueren (eerst herleiden, haakjes wegwerken, vereenvoudigen), §1.4 Exponentiële groei (groeifactor, terugrekenen) en §1.5 Groeifactor en tijd (andere tijdseenheid)."
    },
    {
      nr: 2,
      titel: "Parabolen",
      icoon: "⛰️",
      kleur: "#7c3aed",
      beschrijving: "Hoofdstuk 2 van het HAVO 3-boek: parabolen. Oefenstof en proeftoetsen volgen."
    },
    {
      nr: 3,
      titel: "Vlakke figuren",
      icoon: "📐",
      kleur: "#0891b2",
      beschrijving: "§3.1 F-hoeken en Z-hoeken (trapezium), §3.2 Spiegelen in een lijn en een punt, §3.3 Driehoek tekenen (scherp- en stomphoekig), §3.4 Gelijkvormige driehoeken en §3.5 Rekenen met gelijkvormigheid (factor, oppervlakte × k²)."
    },
    {
      // Herhaling van MAVO 2 (geen hoofdstuk uit het HAVO 3-boek). nr 90 = alleen een sleutel;
      // overal getoond als `label`. Duru heeft deze toetsen gemaakt → ids/inhoud blijven.
      nr: 90,
      label: "Herhaling MAVO 2",
      titel: "Statistiek",
      icoon: "📊",
      kleur: "#0d9488",
      beschrijving: "Verhoudingstabellen, cirkeldiagrammen, frequentietabellen, staaf- en lijndiagrammen, gemiddelde, modus, mediaan en steelbladdiagrammen."
    }
  ];
  // "Hoofdstuk 1" of het label van een niet-boekhoofdstuk ("Herhaling MAVO 2")
  DURU.hfNaam = function (h) { return h.label || ("Hoofdstuk " + h.nr); };
  DURU.onderwerpen = [];
  DURU._byId = {};

  /**
   * Registreer een onderwerp.
   * Verwacht: { id, hoofdstuk, paragraaf, titel, korteUitleg, icoon, kleur, theorie, vragen:[...] }
   */
  DURU.register = function (onderwerp) {
    if (!onderwerp || !onderwerp.id) {
      console.warn("DURU.register: onderwerp zonder id genegeerd", onderwerp);
      return;
    }
    onderwerp.vragen = onderwerp.vragen || [];
    DURU.onderwerpen.push(onderwerp);
    DURU._byId[onderwerp.id] = onderwerp;
  };

  DURU.getOnderwerp = function (id) { return DURU._byId[id]; };
  DURU.onderwerpenVan = function (nr) {
    return DURU.onderwerpen.filter(function (o) { return o.hoofdstuk === nr; });
  };
})();

// Storage delegation to parent window (if running in iframe) to prevent early storage read issues
if (window.parent && window.parent !== window && window.parent.localStorage) {
  Storage.prototype.getItem = function(key) {
    return window.parent.localStorage.getItem(key);
  };
  Storage.prototype.setItem = function(key, value) {
    window.parent.localStorage.setItem(key, value);
  };
  Storage.prototype.removeItem = function(key) {
    window.parent.localStorage.removeItem(key);
  };
}
