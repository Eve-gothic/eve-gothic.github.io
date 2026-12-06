/* Infolinia „Zadzwoń do Eve” — interfejs telefonu (ES module). Konfiguracja (teksty, linki płatności) jest w <script id="hl-cfg"> generowanym przez scripts/build.py.
   Backend: Worker eve-voice (Gry). Rozmowa startuje WYŁĄCZNIE z kliknięcia; na stronie publicznej nie przekazujemy voice ani model. */
(async () => {
  const cfg = JSON.parse(document.getElementById('hl-cfg').textContent);
  const U = cfg.ui, $ = id => document.getElementById(id);
  const phone = $('hl-phone'), line = $('hl-line'), timer = $('hl-timer'), chip = $('hl-chip'), msg = $('hl-msg'), callBtn = $('hl-call'), resumeBtn = $('hl-resume'), callLbl = $('hl-calllbl');
  const fmt = s => { s = Math.max(0, Math.round(s)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
  const fill = (t, o) => t.replace(/\{(\w+)\}/g, (_, k) => (o && o[k] != null ? o[k] : ''));
  try { localStorage.setItem('eveHotlinePath', location.pathname); } catch (_) {}   // dokąd odesłać po płatności (Stripe wraca na stronę główną)

  const setState = s => { phone.dataset.state = s; callBtn.setAttribute('aria-label', s === 'live' || s === 'connecting' ? U.hang : U.call); callLbl.textContent = s === 'live' || s === 'connecting' ? U.hang : U.call; };
  const setLine = t => { line.textContent = t; };
  const showMsg = (t, kind) => { msg.textContent = t || ''; msg.hidden = !t; msg.dataset.kind = kind || ''; };
  setState('idle'); setLine(U.l_idle);

  let V = null, status = null, call = null, idleTimer = null;
  try { V = await import(cfg.api + '/eve-voice.js'); } catch (e) { chip.textContent = U.offline; chip.dataset.kind = 'warn'; }

  function renderStatus(s) {
    status = s; if (!s) { chip.textContent = U.offline; chip.dataset.kind = 'warn'; return; }
    const trialS = s.trial_seconds || 40;
    if (s.paid_seconds > 0) { chip.textContent = fill(U.balance, { t: fmt(s.paid_seconds) }); chip.dataset.kind = 'paid'; timer.textContent = fmt(Math.min(s.paid_seconds, s.max_paid_call_seconds || 1800)); }
    else if (s.trial_available && s.open !== false) { chip.textContent = fill(U.trial, { s: trialS }); chip.dataset.kind = 'trial'; timer.textContent = fmt(trialS); }
    else if (s.open === false) { chip.textContent = U.closed; chip.dataset.kind = 'warn'; timer.textContent = '00:00'; }
    else { chip.textContent = U.trial_gone; chip.dataset.kind = 'warn'; timer.textContent = '00:00'; }
  }
  async function refresh() { if (!V) return; try { renderStatus(await V.voiceStatus()); } catch (_) { renderStatus(null); } }
  chip.textContent = U.loading; await refresh();

  const ERR = { trial_used: 'e_trial_used', rate_limited: 'e_rate', daily_budget_reached: 'e_budget', mic_denied: 'e_mic_denied', mic_unsupported: 'e_mic_unsupported',
                upstream_unavailable: 'e_down', connect_failed: 'e_down', no_data_channel: 'e_down', no_datachannel: 'e_down' };
  function errText(code, info) { const k = ERR[code] || 'e_generic'; return fill(U[k], { m: Math.max(1, Math.ceil(((info && info.retry_after) || 60) / 60)) }); }
  const toIdle = () => { clearTimeout(idleTimer); setState('idle'); phone.dataset.blocked = '0'; resumeBtn.hidden = true; setLine(U.l_idle); refresh(); };

  callBtn.addEventListener('click', () => {
    if (!V) { showMsg(U.offline, 'warn'); return; }
    if (call && call.active) { call.stop('user'); return; }
    clearTimeout(idleTimer); showMsg('');
    call = new V.EveVoice({
      lang: document.documentElement.lang.slice(0, 2),
      onState: (s, info) => {
        if (s === 'connecting') { setState('connecting'); setLine(U.l_connecting); }
        else if (s === 'live') { setState('live'); setLine(U.l_live); phone.dataset.blocked = '0'; resumeBtn.hidden = true; if (info && info.max_seconds) timer.textContent = fmt(info.max_seconds); }
        else if (s === 'audio_blocked') { setLine(U.l_blocked); phone.dataset.blocked = '1'; resumeBtn.hidden = false; }
        else if (s === 'ended') { setState('ended'); setLine(U.l_ended); resumeBtn.hidden = true; refresh(); idleTimer = setTimeout(toIdle, 4000); }
      },
      onTick: (left) => { timer.textContent = fmt(left); },
      onError: (code, info) => { showMsg(errText(code, info), 'err'); toIdle(); },
    });
    call.start();
  });
  resumeBtn.addEventListener('click', () => { if (call && call.resumeAudio) { call.resumeAudio(); resumeBtn.hidden = true; phone.dataset.blocked = '0'; setLine(U.l_live); } });

  // zakup: zawsze przez payUrl() (dopisuje client_reference_id = id urządzenia z tej domeny)
  document.querySelectorAll('[data-buy]').forEach(b => b.addEventListener('click', () => {
    const link = b.dataset.buy; if (!link || !V) return; location.href = V.payUrl(link);
  }));

  // powrót ze Stripe: ?eve_call=paid -> poczekaj na webhook i pokaż saldo
  if (new URLSearchParams(location.search).get('eve_call') === 'paid' && V) {
    phone.scrollIntoView({ block: 'center', behavior: 'smooth' });
    showMsg(U.paid_wait, 'info');
    try {
      const s = await V.waitForMinutes(20000);
      if (s && s.paid_seconds > 0) { renderStatus(s); showMsg(fill(U.paid_ok, { t: fill(U.min, { n: Math.round(s.paid_seconds / 6) / 10 }) }), 'ok'); }
      else showMsg(U.paid_late, 'warn');
    } catch (_) { showMsg(U.paid_late, 'warn'); }
    history.replaceState({}, '', location.pathname);
  }
})();
