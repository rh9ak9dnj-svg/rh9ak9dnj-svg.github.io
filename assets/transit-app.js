/* WonBack — Seoul transit pass calculator UI. Depends on assets/transit.js (window.WonBackTransit). */
(function () {
  'use strict';

  var T = window.WonBackTransit;
  var $ = function (sel) { return document.querySelector(sel); };

  var els = {
    days: $('#days'),
    trips: $('#trips'),
    fare: $('#fare'),
    travellers: $('#travellers'),
    climateCard: $('#climate-card'),
    tmoneyCard: $('#tmoney-card'),
    airport: $('#airport'),
    climateTotal: $('#climate-total'),
    tmoneyTotal: $('#tmoney-total'),
    climatePerDay: $('#climate-perday'),
    tmoneyPerDay: $('#tmoney-perday'),
    saveAmount: $('#save-amount'),
    saveLabel: $('#save-label'),
    verdict: $('#verdict'),
    verdictNote: $('#verdict-note'),
    planList: $('#plan-list'),
    planEmpty: $('#plan-empty'),
    bdTransit: $('#bd-transit'),
    bdPayg: $('#bd-payg'),
    bdCard: $('#bd-card'),
    bdAirport: $('#bd-airport'),
    copy: $('#copy-plan')
  };

  // ---------- formatting ----------
  function group(n) {
    var s = String(Math.round(Math.abs(n)));
    return s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }
  function won(n) { return '\u20A9' + group(n); }
  function pct(n) { return (Math.round(n * 10) / 10).toFixed(1); }

  function options() {
    return {
      days: T.toInt(els.days.value),
      tripsPerDay: T.toInt(els.trips.value),
      fare: T.toInt(els.fare.value) || T.SUBWAY_FARE,
      travellers: T.toInt(els.travellers.value) || 1,
      climateCard: els.climateCard.value,
      tmoneyCard: els.tmoneyCard.value,
      airportLeg: els.airport.value
    };
  }

  function segmentLabel(seg, people) {
    if (seg.kind === 'pass') {
      return seg.days === 1 ? '1-day Climate Card' : seg.days + '-day Climate Card';
    }
    return seg.days === 1 ? '1 day paying per ride' : seg.days + ' days paying per ride';
  }

  /** Same pass bought several times over a long stay is one line with a count, not eight. */
  function groupSegments(segments) {
    var out = [];
    segments.forEach(function (seg) {
      var key = seg.kind + '|' + seg.days + '|' + seg.price;
      var hit = null;
      for (var i = 0; i < out.length; i++) {
        if (out[i].key === key) { hit = out[i]; break; }
      }
      if (hit) { hit.count += 1; }
      else { out.push({ key: key, kind: seg.kind, days: seg.days, price: seg.price, count: 1 }); }
    });
    return out;
  }

  function render() {
    var o = options();
    var r = T.compare(o);
    var people = r.travellers;

    els.climateTotal.textContent = won(r.costs.climate.total);
    els.tmoneyTotal.textContent = won(r.costs.tmoney.total);
    els.climatePerDay.textContent = r.days ? won(r.costs.climate.perDay) + ' a day' : '—';
    els.tmoneyPerDay.textContent = r.days ? won(r.costs.tmoney.perDay) + ' a day' : '—';

    // Verdict
    if (!r.days) {
      els.verdict.textContent = 'Tell us how long you are staying';
      els.verdictNote.textContent = 'Enter the days you will be riding in Seoul and roughly how many rides a day you will take.';
      els.saveLabel.textContent = 'Difference';
      els.saveAmount.textContent = '—';
    } else if (r.verdict === 'pass') {
      els.saveLabel.textContent = 'You save with the pass';
      els.saveAmount.textContent = won(r.savings);
      els.verdict.textContent = 'Buy the Climate Card';
      els.verdictNote.textContent = 'Cheaper than tapping a card for every ride, once your stay and ride pattern are taken into account.';
    } else if (r.plan.passDays === 0) {
      els.saveLabel.textContent = 'Nothing to save';
      els.saveAmount.textContent = won(0);
      els.verdict.textContent = 'Skip the pass — pay per ride';
      els.verdictNote.textContent = 'At this many rides a day, no Seoul transit pass is cheaper than paying per ride.';
    } else if (r.difference === 0) {
      els.saveLabel.textContent = 'Same price either way';
      els.saveAmount.textContent = won(0);
      els.verdict.textContent = 'Either way costs the same';
      els.verdictNote.textContent = 'The pass and paying per ride come to the same total for this stay. Take the pass if you would rather stop counting rides.';
    } else {
      els.saveLabel.textContent = 'T-money is cheaper by';
      els.saveAmount.textContent = won(r.savings);
      els.verdict.textContent = 'Pay per ride instead';
      els.verdictNote.textContent = r.plan.tmoneyDays > 0
        ? 'A pass still leaves you paying for some days, and the extra rides do not cover it.'
        : 'With the card fee included, the pass costs more than tapping your card for every ride at this ride count.';
    }

    // Plan
    els.planList.innerHTML = '';
    if (r.days) {
      groupSegments(r.plan.segments).forEach(function (seg) {
        var li = document.createElement('li');
        var who = document.createElement('span');
        who.className = 'who';
        who.textContent = segmentLabel(seg) + (seg.count > 1 ? ' \u00D7 ' + seg.count : '');
        var amt = document.createElement('span');
        amt.className = 'amt';
        amt.textContent = seg.price ? won(seg.price * seg.count) : 'included';
        li.appendChild(who);
        li.appendChild(amt);
        els.planList.appendChild(li);
      });
      if (r.plan.segments.length > 1) {
        var totalLi = document.createElement('li');
        var totalWho = document.createElement('span');
        totalWho.className = 'who';
        totalWho.textContent = 'Pass and rides together';
        var totalAmt = document.createElement('span');
        totalAmt.className = 'amt';
        totalAmt.textContent = won(r.costs.climate.transit + r.costs.climate.payg);
        totalLi.appendChild(totalWho);
        totalLi.appendChild(totalAmt);
        els.planList.appendChild(totalLi);
      }

      if (r.plan.passDays > 0) {
        var note = document.createElement('li');
        var noteText = document.createElement('span');
        noteText.className = 'note';
        noteText.textContent = 'Covers Seoul subway and Seoul-licensed buses only. No Shinbundang Line, GTX, or buses licensed outside Seoul.';
        note.appendChild(noteText);
        els.planList.appendChild(note);
      }
      if (T.toInt(els.days.value) > T.MAX_DAYS) {
        var capLi = document.createElement('li');
        var capText = document.createElement('span');
        capText.className = 'note warn';
        capText.textContent = 'Your stay is ' + group(T.toInt(els.days.value)) + ' days. The prices above cover the first ' +
          T.MAX_DAYS + ' days only — a longer stay repeats the same pattern, so multiply the daily figures.';
        capLi.appendChild(capText);
        els.planList.appendChild(capLi);
      }
      if (o.airportLeg !== 'none') {
        var air = document.createElement('li');
        var airText = document.createElement('span');
        airText.className = 'note';
        airText.textContent = o.airportLeg === 'both'
          ? 'Airport: arriving by AREX is paid separately, because the pass cannot be used to board at Incheon Airport. Leaving, the pass can cover the AREX all-stop train if you board inside Seoul.'
          : 'Airport: the AREX all-stop fare to Seoul is paid separately; the pass cannot be used to board at Incheon Airport.';
        air.appendChild(airText);
        els.planList.appendChild(air);
      }
    }
    els.planEmpty.hidden = !!r.days;
    els.copy.disabled = !r.days;

    // Climate Card breakdown
    els.bdTransit.textContent = won(r.costs.climate.transit);
    els.bdPayg.textContent = won(r.costs.climate.payg);
    els.bdCard.textContent = won(r.costs.climate.cardFee);
    els.bdAirport.textContent = won(r.costs.climate.airport);

    var be = r.breakEven;
    var hint = $('#break-even-hint');
    if (hint) {
      if (!r.days) {
        hint.textContent = 'The break-even point for your plan appears here.';
      } else {
        hint.textContent = be
          ? 'Above ' + pct(be) + ' rides a day, the pass part of this plan pays for itself.'
          : 'No pass in this plan — you are better off paying per ride.';
      }
    }
  }

  function copyPlan() {
    var o = options();
    var r = T.compare(o);
    if (!r.days) return;
    var enteredDays = T.toInt(els.days.value);
    var lines = ['Seoul transit: Climate Card vs T-money'];
    // 2027-01-01: over 60 days the engine prices the first 60 only (MAX_DAYS) and the
    // page shows a warning note — but the copied plan said "60 days, about …" as if
    // that were the whole stay, and carried no note at all.
    var stay = enteredDays > r.days
      ? 'First ' + r.days + ' of ' + enteredDays + ' days'
      : r.days + ' days';
    lines.push(stay + ', about ' + r.tripsPerDay + ' rides a day, ' + r.travellers + (r.travellers === 1 ? ' traveller' : ' travellers'));
    // Same grouping as the plan list: eight 7-day passes are one line with a count,
    // not eight identical lines in the pasted plan.
    groupSegments(r.plan.segments).forEach(function (seg) {
      lines.push('\u00B7 ' + segmentLabel(seg) + (seg.count > 1 ? ' \u00D7 ' + seg.count : '') + ': ' + won(seg.price * seg.count));
    });
    lines.push('Climate Card total: ' + won(r.costs.climate.total) + ' (' + won(r.costs.climate.perDay) + ' a day)');
    lines.push('T-money total: ' + won(r.costs.tmoney.total) + ' (' + won(r.costs.tmoney.perDay) + ' a day)');
    lines.push(r.difference === 0
      ? (r.plan.passDays > 0
        ? 'Same total with the Climate Card or paying per ride'
        : 'No pass is cheaper at this ride count \u2014 pay per ride')
      : r.verdict === 'pass'
      ? 'Cheaper with the Climate Card by ' + won(r.savings)
      : 'Cheaper paying per ride by ' + won(r.savings));
    if (enteredDays > r.days) {
      lines.push('Note: you entered ' + enteredDays + ' days. The prices cover the first ' + r.days +
        ' days only \u2014 a longer stay repeats the same pattern, so multiply the daily figures.');
    }
    lines.push('Fares checked 16 Dec 2026: subway ' + won(T.SUBWAY_FARE) + ', bus ' + won(T.BUS_FARE) + '. WonBack');

    var text = lines.join('\n');
    var done = function () { toast('Plan copied'); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done); });
    } else {
      fallbackCopy(text, done);
    }
  }

  function fallbackCopy(text, done) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); done(); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
  }

  var toastTimer;
  function toast(msg) {
    var el = $('#toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'toast';
      el.className = 'toast';
      el.setAttribute('role', 'status');
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove('show'); }, 2200);
  }

  // ---------- wiring ----------
  [els.days, els.trips, els.travellers].forEach(function (el) {
    el.addEventListener('input', render);
    el.addEventListener('blur', function () {
      var v = T.toInt(el.value);
      if (v) el.value = group(v);
    });
  });
  [els.fare, els.climateCard, els.tmoneyCard, els.airport].forEach(function (el) {
    el.addEventListener('change', render);
  });
  els.copy.addEventListener('click', copyPlan);

  // Start
  render();
  // Tables: mark one that still overflows its box so the CSS edge shade shows.
  (function () {
    var wraps = [].slice.call(document.querySelectorAll('.table-wrap'));
    function sync() {
      wraps.forEach(function (w) {
        w.setAttribute('data-scroll', w.scrollWidth > w.clientWidth + 1 ? '1' : '0');
      });
    }
    sync();
    window.addEventListener('resize', sync);
    window.addEventListener('load', sync);
  })();
})();
