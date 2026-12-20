/*
 * WonBack — Seoul transit pass calculation core
 * Pure functions only: no DOM, no network. Safe to unit test in Node/QuickJS.
 *
 * Rule sources (re-checked 16 Dec 2026; first checked 29 Nov 2026):
 *  - Climate Card 30-day pass ended: pre-paid top-ups to 31 Aug 2026, last day of use
 *    29 Sep 2026; post-paid ended 30 Sep 2026. From 1 Oct 2026 only the short-term
 *    passes (1/2/3/5/7 days) are sold.  [Seoul Metropolitan Government, 30일권 운영종료 FAQ]
 *  - Short-term pass prices: 1 day 5,000 / 2 days 8,000 / 3 days 10,000 / 5 days 15,000 /
 *    7 days 20,000 KRW; youth 7-day 13,000. Physical card 3,000 KRW, mobile card free
 *    (Android 12+; iOS users take the physical card).  [Seoul, 기후동행카드(단기권) 소개,
 *    page revised 12 Oct 2026]
 *  - Coverage from 1 Oct 2026: subway inside Seoul + alighting at Incheon Airport T1/T2,
 *    Seoul-licensed city and village buses (night and circular included). Excluded:
 *    Shinbundang Line, GTX, subway outside Seoul, wide-area and airport buses, buses
 *    licensed by other cities. Boarding at Incheon Airport T1/T2 is not allowed.
 *  - Subway base fare 1,550 KRW (since 28 Jun 2025), 10 km then +100 per 5 km;
 *    single-journey ticket +100 with a 500 KRW deposit refunded at the exit.
 *  - Seoul city bus 1,500 KRW, village bus 1,200 KRW.  [Seoul, 교통 요금 안내]
 *  - Integrated transfer fare: one base fare per journey when you tag out and board the
 *    next vehicle within 30 minutes (60 minutes 21:00-07:00), up to 5 boardings.
 *  - AREX all-stop Seoul Station 4,750 (T1) / 5,350 (T2); express 13,000; airport
 *    limousine 17,000 (no Climate Card).  [AREX, airport limousine operating company]
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  root.WonBackTransit = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var SUBWAY_FARE = 1550;
  var BUS_FARE = 1500;
  var MAEUL_FARE = 1200;

  // [days, price] — short-term Climate Card, still sold after the 30-day pass ended
  var PASSES = [
    { days: 1, price: 5000 },
    { days: 2, price: 8000 },
    { days: 3, price: 10000 },
    { days: 5, price: 15000 },
    { days: 7, price: 20000 }
  ];
  var YOUTH_7DAY = 13000;

  var PHYSICAL_CARD_FEE = 3000;
  var TMONEY_CARD_FEE = 4000;
  var SINGLE_TICKET_EXTRA = 100;
  var AREX_ALL_STOP_T1 = 4750;
  var AREX_ALL_STOP_T2 = 5350;
  var AREX_EXPRESS = 13000;
  var AIRPORT_LIMOUSINE = 17000;

  var MAX_DAYS = 60;

  function toInt(value) {
    var s = String(value == null ? '' : value).trim();
    if (!s || s.charAt(0) === '-') return 0;
    var n = Number(s.replace(/[^0-9.]/g, ''));
    if (!isFinite(n) || n < 0) return 0;
    return Math.floor(n);
  }

  function passPrice(days) {
    for (var i = 0; i < PASSES.length; i++) {
      if (PASSES[i].days === days) return PASSES[i].price;
    }
    return null;
  }

  /**
   * Cheapest way to cover `days` days: any mix of short-term passes and
   * pay-as-you-go days. The pass day is free once bought; a pay-as-you-go day
   * costs tripsPerDay × fare.
   *
   * Returns { total, segments: [{kind:'pass'|'tmoney', days, price}], passDays, tmoneyDays }
   * Segments are ordered passes first (longest first), then the pay-as-you-go days.
   */
  function cheapestMix(days, tripsPerDay, fare) {
    var n = Math.min(toInt(days), MAX_DAYS);
    var dayCost = toInt(tripsPerDay) * toInt(fare);
    if (n === 0) return { total: 0, segments: [], passDays: 0, tmoneyDays: 0 };

    var cost = [0];
    var from = [null];
    for (var d = 1; d <= n; d++) {
      cost[d] = Infinity;
      from[d] = null;

      if (cost[d - 1] + dayCost <= cost[d]) {
        cost[d] = cost[d - 1] + dayCost;
        from[d] = { kind: 'tmoney', days: 1, price: dayCost };
      }
      for (var i = 0; i < PASSES.length; i++) {
        var p = PASSES[i];
        if (p.days <= d && cost[d - p.days] + p.price <= cost[d]) {
          cost[d] = cost[d - p.days] + p.price;
          from[d] = { kind: 'pass', days: p.days, price: p.price };
        }
      }
    }

    var raw = [];
    var cursor = n;
    while (cursor > 0 && from[cursor]) {
      var step = from[cursor];
      raw.push({ kind: step.kind, days: step.days, price: step.price });
      cursor -= step.days;
    }
    raw.reverse();

    var segments = [];
    raw.forEach(function (s) {
      var last = segments[segments.length - 1];
      if (last && last.kind === 'tmoney' && s.kind === 'tmoney') {
        last.days += s.days;
        last.price += s.price;
      } else {
        segments.push({ kind: s.kind, days: s.days, price: s.price });
      }
    });

    var passes = segments.filter(function (s) { return s.kind === 'pass'; })
      .sort(function (a, b) { return b.days - a.days; });
    var payg = segments.filter(function (s) { return s.kind === 'tmoney'; });
    var ordered = passes.concat(payg);

    var passDays = 0, tmoneyDays = 0;
    ordered.forEach(function (s) {
      if (s.kind === 'pass') passDays += s.days; else tmoneyDays += s.days;
    });

    return { total: cost[n], segments: ordered, passDays: passDays, tmoneyDays: tmoneyDays };
  }

  /** Cheapest set of passes that covers exactly `days` days, nothing paid per ride. */
  function cheapestPasses(days) {
    var n = Math.min(toInt(days), MAX_DAYS);
    if (n === 0) return { total: 0, segments: [], passDays: 0, tmoneyDays: 0 };

    var cost = [0];
    var from = [null];
    for (var d = 1; d <= n; d++) {
      cost[d] = Infinity;
      from[d] = null;
      for (var i = 0; i < PASSES.length; i++) {
        var p = PASSES[i];
        if (p.days <= d && cost[d - p.days] + p.price <= cost[d]) {
          cost[d] = cost[d - p.days] + p.price;
          from[d] = { days: p.days, price: p.price };
        }
      }
    }
    if (!isFinite(cost[n])) return { total: Infinity, segments: [], passDays: 0, tmoneyDays: 0 };

    var segments = [];
    var cursor = n;
    while (cursor > 0 && from[cursor]) {
      segments.push({ kind: 'pass', days: from[cursor].days, price: from[cursor].price });
      cursor -= from[cursor].days;
    }
    segments.sort(function (a, b) { return b.days - a.days; });
    return { total: cost[n], segments: segments, passDays: n, tmoneyDays: 0 };
  }

  /**
   * Compare the two ways to pay for a Seoul stay.
   * opts: {
   *   days, tripsPerDay, fare, travellers,
   *   climateCard: 'mobile' | 'physical',
   *   tmoneyCard: 'buy' | 'have' | 'contactless',
   *   airportLeg: 'none' | 'arrival' | 'both'
   * }
   */
  function compare(opts) {
    opts = opts || {};
    var days = Math.min(toInt(opts.days), MAX_DAYS);
    var trips = toInt(opts.tripsPerDay);
    var fare = toInt(opts.fare) || SUBWAY_FARE;
    var people = Math.max(1, toInt(opts.travellers) || 1);
    var card = opts.climateCard === 'physical' ? 'physical' : 'mobile';
    var tmoneyCard = opts.tmoneyCard || 'buy';
    var leg = opts.airportLeg === 'arrival' || opts.airportLeg === 'both' ? opts.airportLeg : 'none';

    var mix = cheapestMix(days, trips, fare);
    var passOnly = cheapestPasses(days);
    var rideCost = days * trips * fare;

    // A plan paid partly per ride needs a T-money card, which is a real cost. Compare the
    // mixed plan against an all-pass plan *including* the card, so the pass that removes
    // the card purchase can win.
    function split(m) {
      var p = 0, g = 0;
      m.segments.forEach(function (s) { if (s.kind === 'pass') p += s.price; else g += s.price; });
      var fee = (p > 0 && card === 'physical' ? PHYSICAL_CARD_FEE : 0) +
        (g > 0 && tmoneyCard === 'buy' ? TMONEY_CARD_FEE : 0);
      return { pass: p, payg: g, fee: fee, total: p + g + fee };
    }
    var a = split(mix), b = split(passOnly);
    var chosen = b.total < a.total ? passOnly : mix;
    var plan = b.total < a.total ? b : a;
    var passSpend = plan.pass;
    var paygSpend = plan.payg;

    // --- T-money side: every day paid per ride -------------------------------
    // This side always taps a card, so a card bought for the trip is a cost here.
    var tmoneyCardFee = 0;
    if (days > 0 && tmoneyCard === 'buy') tmoneyCardFee = TMONEY_CARD_FEE * people;

    var airportLegs = leg === 'none' ? 0 : leg === 'arrival' ? 1 : 2;
    // On the T-money side the airport trains are paid with the same card.
    var tmoneyAirport = airportLegs * AREX_ALL_STOP_T1;
    var tmoneyTotal = (rideCost * people) + tmoneyCardFee + (tmoneyAirport * people);

    // --- Climate Card side: pass days unlimited, rest per ride --------------
    var hasPayg = paygSpend > 0;
    var climateCardFee = plan.fee * people;
    var climateAirport = 0;
    if (airportLegs > 0) {
      // Arriving: the pass cannot be used to board at Incheon Airport T1/T2, so the
      // airport-to-Seoul leg is paid with a ticket either way (single-journey ticket if
      // there is no T-money card in the plan).
      climateAirport += hasPayg ? AREX_ALL_STOP_T1 : AREX_ALL_STOP_T1 + SINGLE_TICKET_EXTRA;
      // Leaving: a journey that starts inside Seoul may end at Incheon Airport T1/T2,
      // so it is covered when the last day of the stay is a pass day.
      if (leg === 'both' && hasPayg) climateAirport += AREX_ALL_STOP_T1;
    }
    var climatePayg = paygSpend;
    var climateTotal = (passSpend * people) + (climatePayg * people) + climateCardFee +
      (climateAirport * people);

    var difference = tmoneyTotal - climateTotal; // positive: the pass saves money
    var verdict = chosen.passDays === 0 ? 'tmoney' : difference > 0 ? 'pass' : 'tmoney';

    return {
      days: days,
      tripsPerDay: trips,
      fare: fare,
      travellers: people,
      climateCard: card,
      tmoneyCard: tmoneyCard,
      airportLeg: leg,
      plan: {
        segments: chosen.segments.map(function (s) {
          return { kind: s.kind, days: s.days, price: s.price * people };
        }),
        passDays: chosen.passDays,
        tmoneyDays: chosen.tmoneyDays
      },
      costs: {
        climate: {
          transit: passSpend * people,
          cardFee: climateCardFee,
          payg: climatePayg * people,
          airport: climateAirport * people,
          total: climateTotal,
          perDay: days > 0 ? climateTotal / days : 0
        },
        tmoney: {
          rides: rideCost * people,
          cardFee: tmoneyCardFee,
          airport: tmoneyAirport * people,
          total: tmoneyTotal,
          perDay: days > 0 ? tmoneyTotal / days : 0
        }
      },
      difference: difference,
      savings: Math.abs(difference),
      verdict: verdict,
      // Rides a day at which the pass part of the plan stops being the expensive choice.
      breakEven: chosen.passDays ? passSpend / (chosen.passDays * fare) : null
    };
  }

  /** Rides a day needed for a pass to beat pay-as-you-go across the days it covers. */
  function breakEvenTrips(price, days, fare) {
    var d = toInt(days), f = toInt(fare) || SUBWAY_FARE;
    if (!d || !f) return null;
    return toInt(price) / (d * f);
  }

  /** Per-pass comparison used by the article and the results panel. */
  function passTable(fare) {
    var f = toInt(fare) || SUBWAY_FARE;
    return PASSES.map(function (p) {
      return {
        days: p.days,
        price: p.price,
        perDay: p.price / p.days,
        breakEvenTrips: p.price / (p.days * f)
      };
    });
  }

  return {
    SUBWAY_FARE: SUBWAY_FARE,
    BUS_FARE: BUS_FARE,
    MAEUL_FARE: MAEUL_FARE,
    PASSES: PASSES,
    YOUTH_7DAY: YOUTH_7DAY,
    PHYSICAL_CARD_FEE: PHYSICAL_CARD_FEE,
    TMONEY_CARD_FEE: TMONEY_CARD_FEE,
    SINGLE_TICKET_EXTRA: SINGLE_TICKET_EXTRA,
    AREX_ALL_STOP_T1: AREX_ALL_STOP_T1,
    AREX_ALL_STOP_T2: AREX_ALL_STOP_T2,
    AREX_EXPRESS: AREX_EXPRESS,
    AIRPORT_LIMOUSINE: AIRPORT_LIMOUSINE,
    MAX_DAYS: MAX_DAYS,
    toInt: toInt,
    passPrice: passPrice,
    cheapestMix: cheapestMix,
    cheapestPasses: cheapestPasses,
    compare: compare,
    breakEvenTrips: breakEvenTrips,
    passTable: passTable
  };
});
