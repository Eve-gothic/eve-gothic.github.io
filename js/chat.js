(function () {
  'use strict';

  var cfgEl = document.getElementById('eve-chat-cfg');
  var root = document.querySelector('[data-chat]');
  if (!cfgEl || !root) return;

  var cfg;
  try { cfg = JSON.parse(cfgEl.textContent); } catch (e) { return; }

  var KEY_DEV = 'eve_chat_device_v1';
  var KEY_HIST = 'eve_chat_history_v1_' + cfg.lang;
  var KEY_MEM = 'eve_chat_memory_v1';
  var MAX_STORED = 40;
  var MAX_SEND = 16;
  var MAX_FACTS = 16;

  var msgsEl = root.querySelector('[data-chat-msgs]');
  var chipsEl = root.querySelector('[data-chat-chips]');
  var formEl = root.querySelector('[data-chat-form]');
  var inputEl = root.querySelector('[data-chat-input]');
  var sendEl = root.querySelector('[data-chat-send]');
  var remEl = root.querySelector('[data-chat-rem]');
  var limitEl = root.querySelector('[data-chat-limit]');
  var resetBtn = root.querySelector('[data-chat-reset]');

  var memToggle = root.querySelector('[data-mem-toggle]');
  var memCount = root.querySelector('[data-mem-count]');
  var memPanel = root.querySelector('[data-mem-panel]');
  var memName = root.querySelector('[data-mem-name]');
  var memSaveName = root.querySelector('[data-mem-save-name]');
  var memList = root.querySelector('[data-mem-list]');
  var memForm = root.querySelector('[data-mem-form]');
  var memInput = root.querySelector('[data-mem-input]');
  var memClear = root.querySelector('[data-mem-clear]');

  function getDevice() {
    try {
      var id = localStorage.getItem(KEY_DEV);
      if (id && id.length >= 8) return id;
      id = (window.crypto && crypto.randomUUID)
        ? crypto.randomUUID()
        : ('eve-' + Math.random().toString(36).slice(2) + Date.now().toString(36));
      localStorage.setItem(KEY_DEV, id);
      return id;
    } catch (e) {
      return 'eve-ephemeral';
    }
  }

  function loadHistory() {
    try {
      var raw = localStorage.getItem(KEY_HIST);
      var arr = raw ? JSON.parse(raw) : [];
      if (Array.isArray(arr)) {
        return arr.filter(function (m) {
          return m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string' && m.content.trim();
        }).slice(-MAX_STORED);
      }
    } catch (e) {}
    return [];
  }

  function saveHistory() {
    try { localStorage.setItem(KEY_HIST, JSON.stringify(history.slice(-MAX_STORED))); } catch (e) {}
  }

  function loadMem() {
    try {
      var raw = localStorage.getItem(KEY_MEM);
      var obj = raw ? JSON.parse(raw) : null;
      if (obj && typeof obj === 'object') {
        return {
          name: typeof obj.name === 'string' ? obj.name.trim().slice(0, 40) : '',
          facts: Array.isArray(obj.facts) ? obj.facts.filter(function (f) { return typeof f === 'string' && f.trim(); }).slice(0, MAX_FACTS) : []
        };
      }
    } catch (e) {}
    return { name: '', facts: [] };
  }

  function saveMem() {
    try { localStorage.setItem(KEY_MEM, JSON.stringify(memory)); } catch (e) {}
    renderMem();
  }

  function buildMemoryArray() {
    var out = [];
    if (memory.name) out.push('User name: ' + memory.name);
    for (var i = 0; i < memory.facts.length; i++) {
      out.push(memory.facts[i]);
    }
    return out;
  }

  function addFact(text) {
    var clean = (text || '').trim().replace(/\s+/g, ' ').slice(0, 140);
    if (!clean) return false;
    var low = clean.toLowerCase();
    for (var i = 0; i < memory.facts.length; i++) {
      if (memory.facts[i].toLowerCase() === low) return false;
    }
    memory.facts.unshift(clean);
    if (memory.facts.length > MAX_FACTS) memory.facts = memory.facts.slice(0, MAX_FACTS);
    saveMem();
    return true;
  }

  function extractMemoryFromText(text) {
    var t = (text || '').trim();
    if (!t) return;
    // Proste wykrywanie imienia (PL/EN/ES/PT/IT/FR/DE)
    var namePatterns = [
      /\b(?:mam na imi[eę]|nazywam si[eę]|m[oó]w mi)\s+([A-ZŁŚĆŹŻÓĄĘ][a-złśćźżóąęń]{1,24})/i,
      /\b(?:my name is|i'm|i am|call me)\s+([A-Z][a-z]{1,24})\b/i,
      /\b(?:me llamo|soy|mi chiamo|je m'appelle|ich hei[ßs]e|meu nome [eé])\s+([A-ZÀ-ÿ][a-zà-ÿ]{1,24})/i
    ];
    for (var i = 0; i < namePatterns.length; i++) {
      var m = t.match(namePatterns[i]);
      if (m && m[1]) {
        var cand = m[1].trim();
        var stop = /^(nie|tak|tu|tutaj|teraz|bardzo|tylko|juz|już|here|fine|good|great|happy|tired|sorry|just|not|very)$/i;
        if (!stop.test(cand) && cand.length >= 2) {
          memory.name = cand.charAt(0).toUpperCase() + cand.slice(1);
          saveMem();
          break;
        }
      }
    }
    // Proste wykrywanie upodobań/miejsca
    var factPatterns = [
      /\b(mieszkam w [^.!?,\n]{2,40})/i,
      /\b(lubi[eę] [^.!?,\n]{3,60})/i,
      /\b(uwielbiam [^.!?,\n]{3,60})/i,
      /\b(i live in [^.!?,\n]{2,40})/i,
      /\b(i love [^.!?,\n]{3,60})/i,
      /\b(i like [^.!?,\n]{3,60})/i
    ];
    for (var j = 0; j < factPatterns.length; j++) {
      var fm = t.match(factPatterns[j]);
      if (fm && fm[1]) {
        addFact(fm[1]);
        break;
      }
    }
  }

  function renderMem() {
    var count = (memory.name ? 1 : 0) + memory.facts.length;
    if (memCount) memCount.textContent = String(count);
    if (memName) memName.value = memory.name || '';
    if (!memList) return;
    memList.innerHTML = '';
    if (!memory.facts.length && !memory.name) {
      var empty = document.createElement('li');
      empty.className = 'chat-fact-empty';
      empty.textContent = cfg.emptyMem;
      memList.appendChild(empty);
      return;
    }
    memory.facts.forEach(function (fact, idx) {
      var li = document.createElement('li');
      li.className = 'chat-fact';
      var sp = document.createElement('span');
      sp.textContent = fact;
      var rm = document.createElement('button');
      rm.type = 'button';
      rm.className = 'chat-fact-rm';
      rm.setAttribute('aria-label', 'Remove');
      rm.textContent = '×';
      rm.addEventListener('click', function () {
        memory.facts.splice(idx, 1);
        saveMem();
      });
      li.appendChild(sp);
      li.appendChild(rm);
      memList.appendChild(li);
    });
  }

  function makeBubble(role, text, extraClass) {
    var wrap = document.createElement('div');
    wrap.className = 'chat-msg ' + (role === 'user' ? 'me' : 'eve') + (extraClass ? ' ' + extraClass : '');
    if (role !== 'user') {
      var img = document.createElement('img');
      img.className = 'chat-msg-av';
      img.src = cfg.avatar;
      img.alt = 'Eve';
      img.width = 34;
      img.height = 34;
      wrap.appendChild(img);
    }
    var bubble = document.createElement('div');
    bubble.className = 'chat-bubble';
    bubble.textContent = text;
    wrap.appendChild(bubble);
    return wrap;
  }

  function scrollBottom() {
    msgsEl.scrollTop = msgsEl.scrollHeight;
  }

  function renderChips() {
    if (!chipsEl) return;
    chipsEl.innerHTML = '';
    if (history.length > 0 || !Array.isArray(cfg.starters) || !cfg.starters.length) {
      chipsEl.hidden = true;
      return;
    }
    chipsEl.hidden = false;
    cfg.starters.forEach(function (txt) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'chat-chip';
      b.textContent = txt;
      b.addEventListener('click', function () {
        sendMessage(txt);
      });
      chipsEl.appendChild(b);
    });
  }

  function renderMessages() {
    msgsEl.innerHTML = '';
    msgsEl.appendChild(makeBubble('assistant', cfg.greeting));
    history.forEach(function (m) {
      msgsEl.appendChild(makeBubble(m.role, m.content));
    });
    renderChips();
    scrollBottom();
  }

  function updateRemaining(rem, lim) {
    if (!remEl || typeof rem !== 'number') return;
    var max = typeof lim === 'number' ? lim : 30;
    remEl.textContent = cfg.remTpl.replace('{n}', String(rem)).replace('{max}', String(max));
    remEl.hidden = false;
    if (rem <= 0) {
      setLimited(true);
    }
  }

  function setLimited(isLimited) {
    if (limitEl) limitEl.hidden = !isLimited;
    if (inputEl) inputEl.disabled = isLimited;
    if (sendEl) sendEl.disabled = isLimited;
  }

  function autoResize() {
    inputEl.style.height = 'auto';
    inputEl.style.height = Math.min(inputEl.scrollHeight, 130) + 'px';
  }

  var device = getDevice();
  var history = loadHistory();
  var memory = loadMem();
  var busy = false;

  async function sendMessage(rawText) {
    var text = (rawText || '').trim();
    if (!text || busy) return;
    busy = true;
    sendEl.disabled = true;
    inputEl.value = '';
    autoResize();

    extractMemoryFromText(text);
    history.push({ role: 'user', content: text });
    saveHistory();
    msgsEl.appendChild(makeBubble('user', text));
    renderChips();

    var typingNode = makeBubble('assistant', cfg.typing, 'typing');
    msgsEl.appendChild(typingNode);
    scrollBottom();

    var payload = {
      lang: cfg.lang,
      device: device,
      messages: history.slice(-MAX_SEND),
      memory: buildMemoryArray()
    };

    try {
      var res = await fetch(cfg.api, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      var data = {};
      try { data = await res.json(); } catch (e) {}
      typingNode.remove();

      if (res.status === 429 || res.status === 503 || data.limit_reached) {
        if (data.reply) {
          history.push({ role: 'assistant', content: String(data.reply) });
          saveHistory();
          msgsEl.appendChild(makeBubble('assistant', String(data.reply)));
          scrollBottom();
        } else {
          history.pop();
          saveHistory();
        }
        updateRemaining(0, data.limit || 30);
        setLimited(true);
        busy = false;
        return;
      }
      if (!res.ok || !data.reply) {
        throw new Error(data.error || ('HTTP ' + res.status));
      }

      history.push({ role: 'assistant', content: String(data.reply) });
      saveHistory();
      msgsEl.appendChild(makeBubble('assistant', String(data.reply)));
      updateRemaining(data.remaining, data.limit);
      scrollBottom();
    } catch (e) {
      typingNode.remove();
      msgsEl.appendChild(makeBubble('assistant', cfg.errMsg, 'err'));
      scrollBottom();
    } finally {
      busy = false;
      if (!limitEl || limitEl.hidden) sendEl.disabled = false;
      inputEl.focus();
    }
  }

  formEl.addEventListener('submit', function (e) {
    e.preventDefault();
    sendMessage(inputEl.value);
  });

  inputEl.addEventListener('input', autoResize);
  inputEl.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage(inputEl.value);
    }
  });

  function clearAllChatStorage() {
    try {
      var toRemove = [];
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (k && (k.indexOf('eve_chat_history_v1_') === 0 || k === KEY_MEM)) {
          toRemove.push(k);
        }
      }
      for (var j = 0; j < toRemove.length; j++) {
        localStorage.removeItem(toRemove[j]);
      }
    } catch (e) {}
  }

  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      var hasData = history.length > 0 || memory.name || memory.facts.length > 0;
      if (hasData && cfg.resetConfirm && !window.confirm(cfg.resetConfirm)) return;
      history = [];
      memory = { name: '', facts: [] };
      clearAllChatStorage();
      if (memPanel && !memPanel.hidden) {
        memPanel.hidden = true;
        if (memToggle) memToggle.setAttribute('aria-expanded', 'false');
      }
      renderMem();
      renderMessages();
      if (inputEl) inputEl.focus();
    });
  }

  if (memToggle && memPanel) {
    memToggle.addEventListener('click', function () {
      var open = memPanel.hidden;
      memPanel.hidden = !open;
      memToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  if (memSaveName && memName) {
    memSaveName.addEventListener('click', function () {
      memory.name = memName.value.trim().slice(0, 40);
      saveMem();
    });
  }

  if (memForm && memInput) {
    memForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (addFact(memInput.value)) memInput.value = '';
    });
  }

  if (memClear) {
    memClear.addEventListener('click', function () {
      memory = { name: '', facts: [] };
      saveMem();
    });
  }

  renderMem();
  renderMessages();
})();
