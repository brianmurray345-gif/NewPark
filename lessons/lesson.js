/* Typing Park Lessons - the lesson screen: meet the keys, type the lines, see the results. */
(function () {
  var params = new URLSearchParams(location.search);
  var lesson = TPCourse.lesson(params.get('id') || 'g1-01');
  if (!lesson) { location.href = 'index.html'; return; }
  var grade = TPCourse.grade(lesson.grade);
  var unit = TPCourse.unit(lesson.unit);
  document.title = lesson.title + ' | ' + grade.name + ' Typing Lesson | Typing Park';
  document.getElementById('title').textContent = grade.short + ' · ' + lesson.num + '. ' + lesson.title;
  var back = document.getElementById('back');
  back.href = 'grade.html?g=' + grade.id;
  back.innerHTML = '&larr; ' + grade.name;

  // ---------------- keys, fingers and Shift ----------------
  var FINGER = {};
  function assign(keys, hand, finger) { keys.split('').forEach(function (k) { FINGER[k] = { hand: hand, finger: finger }; }); }
  assign('`1qaz', 'left', 'pinky'); assign('2wsx', 'left', 'ring'); assign('3edc', 'left', 'middle'); assign('45rtfgvb', 'left', 'pointer');
  assign('67yuhjnm', 'right', 'pointer'); assign('8ik,', 'right', 'middle'); assign('9ol.', 'right', 'ring'); assign("0-=p[]\\;'/", 'right', 'pinky');
  FINGER[' '] = { hand: 'both', finger: 'thumb' };
  FINGER['\n'] = { hand: 'right', finger: 'pinky' };
  FINGER['\b'] = { hand: 'right', finger: 'pinky' };
  FINGER['\t'] = { hand: 'left', finger: 'pinky' };
  var SHIFTED = { '~': '`', '!': '1', '@': '2', '#': '3', '$': '4', '%': '5', '^': '6', '&': '7', '*': '8', '(': '9', ')': '0',
                  '_': '-', '+': '=', '{': '[', '}': ']', '|': '\\', ':': ';', '"': "'", '<': ',', '>': '.', '?': '/' };
  function base(c) { return SHIFTED[c] || c.toLowerCase(); }
  function needsShift(c) { return !!SHIFTED[c] || (c !== c.toLowerCase()); }
  function shiftSide(c) { var f = FINGER[base(c)]; return f && f.hand === 'left' ? 'right' : 'left'; }   // the other hand
  var NAMES = { '\n': 'Enter', '\b': 'Backspace', '\t': 'Tab', ' ': 'the space bar' };

  // ---------------- the keyboard ----------------
  var ROWS = [
    [['`'], ['1'], ['2'], ['3'], ['4'], ['5'], ['6'], ['7'], ['8'], ['9'], ['0'], ['-'], ['='], ['delete', 1.8, '\b']],
    [['tab', 1.5, '\t'], ['q'], ['w'], ['e'], ['r'], ['t'], ['y'], ['u'], ['i'], ['o'], ['p'], ['['], [']'], ['\\', 1.3]],
    [['caps', 1.8], ['a'], ['s'], ['d'], ['f'], ['g'], ['h'], ['j'], ['k'], ['l'], [';'], ["'"], ['enter', 2.1, '\n']],
    [['shift', 2.4, 'shift-left'], ['z'], ['x'], ['c'], ['v'], ['b'], ['n'], ['m'], [','], ['.'], ['/'], ['shift', 2.6, 'shift-right']],
    [[' ', 7]]
  ];
  var keyEls = {};
  var kb = document.getElementById('keyboard');
  var lessonKeys = (lesson.keys || []).map(base);
  ROWS.forEach(function (row) {
    var r = document.createElement('div'); r.className = 'krow';
    row.forEach(function (k) {
      var el = document.createElement('div');
      var label = k[0], wide = k[1] || 1, id = k[2] || label;
      el.className = 'key' + (label.length > 1 ? ' small' : '') + (label === 'f' || label === 'j' ? ' bump' : '');
      el.style.width = 'calc(var(--u) * ' + wide + ' + ' + (6 * (wide - 1)) + 'px)';
      el.textContent = label === ' ' ? '' : label.length > 1 ? label : label.toUpperCase();
      keyEls[id] = el;
      if (lessonKeys.indexOf(id) >= 0) el.classList.add('lesson-key');
      r.appendChild(el);
    });
    kb.appendChild(r);
  });

  // ---------------- the two hands of animal helpers ----------------
  var ORDER = ['pinky', 'ring', 'middle', 'pointer', 'thumb'];
  var HEIGHT = { pinky: 96, ring: 114, middle: 124, pointer: 114, thumb: 86 };
  var fingers = { left: {}, right: {} };
  var handsEl = document.getElementById('hands');
  ['left', 'right'].forEach(function (side) {
    var h = document.createElement('div'); h.className = 'hand ' + side;
    (side === 'left' ? ORDER : ORDER.slice().reverse()).forEach(function (name) {
      var f = TPFingers.make(side, name);
      f.el.style.setProperty('--h', HEIGHT[name] + 'px');
      if (name === 'thumb') f.el.classList.add('thumb');
      f.el.title = side + ' ' + name + ' (' + f.animal + ')';
      h.appendChild(f.el);
      fingers[side][name] = f;
    });
    handsEl.appendChild(h);
  });
  function allFingers(fn) { ['left', 'right'].forEach(function (s) { ORDER.forEach(function (n) { fn(fingers[s][n]); }); }); }
  /** The helpers for a character: the finger that types it, plus the other pinky when Shift is needed. */
  function fingersFor(ch) {
    var f = FINGER[base(ch)];
    if (!f) return [];
    var list = f.hand === 'both' ? [fingers.left.thumb, fingers.right.thumb] : [fingers[f.hand][f.finger]];
    if (needsShift(ch)) list.push(fingers[shiftSide(ch)].pinky);
    return list;
  }

  // ---------------- the lesson ----------------
  var lines = lesson.lines.slice();
  var line = 0, pos = 0, typed = 0, wrong = 0, started = null, running = false, missesInARow = 0, timer = null;
  var shiftHeld = { left: false, right: false };
  var tilesEl = document.getElementById('tiles');
  var say = document.getElementById('say');
  var eyesUp = !!lesson.eyesUp;
  if (lesson.name || params.get('resume') == null) TPProgress.clearLine(lesson.id);
  else line = Math.min((TPProgress.get(lesson.id) || {}).line || 0, Math.max(0, lines.length - 1));

  function totalChars() { return lines.reduce(function (n, l) { return n + l.length; }, 0); }
  function doneChars() { var n = 0; for (var i = 0; i < line; i++) n += lines[i].length; return n + pos; }
  function tileText(ch) { return ch === '\n' ? '⏎' : ch === '\b' ? '⌫' : ch === '\t' ? '⇥' : ch; }

  function showLine() {
    tilesEl.innerHTML = '';
    var text = lines[line];
    tilesEl.classList.toggle('compact', text.length > 15);
    var word = null;
    text.split('').forEach(function (ch, i) {
      var t = document.createElement('div');
      t.className = 'tile' + (ch === ' ' ? ' space' : '') + ('\n\b\t'.indexOf(ch) >= 0 ? ' special' : '');
      t.textContent = ch === ' ' ? '' : tileText(ch);
      if (ch === ' ') { tilesEl.appendChild(t); word = null; return; }
      if (!word) { word = document.createElement('div'); word.className = 'word'; tilesEl.appendChild(word); }
      word.appendChild(t);
    });
    mark();
  }
  function tileAt(i) { return tilesEl.querySelectorAll('.tile')[i]; }
  function current() { return lines[line][pos]; }
  function mark() {
    var tiles = tilesEl.querySelectorAll('.tile');
    for (var i = 0; i < tiles.length; i++) { tiles[i].classList.toggle('done', i < pos); tiles[i].classList.toggle('now', i === pos); }
    Object.keys(keyEls).forEach(function (k) { keyEls[k].classList.remove('now'); });
    allFingers(function (f) { f.el.classList.remove('active'); });
    var ch = current();
    if (!eyesUp) {
      var k = keyEls[base(ch)];
      if (k) k.classList.add('now');
      if (needsShift(ch)) keyEls['shift-' + shiftSide(ch)].classList.add('now');
      fingersFor(ch).forEach(function (f) { f.el.classList.add('active'); });
    }
    if (!lesson.seconds) document.getElementById('bar').style.width = (100 * doneChars() / totalChars()) + '%';
    say.textContent = eyesUp ? 'Eyes up: no hints! Let your fingers find the keys.' : hint(ch);
  }
  function hint(ch) {
    var f = FINGER[base(ch)];
    var who = f ? (f.hand === 'both' ? 'your thumb' : 'your ' + f.hand + ' ' + f.finger + ' finger') : 'your finger';
    var shift = needsShift(ch) ? 'Hold the ' + shiftSide(ch) + ' Shift and type ' : 'Type ';
    if (NAMES[ch]) return 'Press ' + NAMES[ch] + ' with ' + who;
    return shift + (/[a-z]/i.test(ch) ? ch.toUpperCase() : ch) + ' with ' + who;
  }
  function mood(list, m) { list.forEach(function (f) { f.setMood(m); }); }

  function onKey(e) {
    if (e.key === 'Shift') { shiftHeld[e.code === 'ShiftRight' ? 'right' : 'left'] = true; return; }
    if (!running || e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key === 'Enter' ? '\n' : e.key === 'Backspace' ? '\b' : e.key === 'Tab' ? '\t' : e.key;
    if (k.length !== 1) return;                  // arrows, Caps Lock and so on
    e.preventDefault();                          // no scrolling, no page change, no quick-find
    var caps = e.getModifierState && e.getModifierState('CapsLock');
    document.getElementById('caps').classList.toggle('show', !!caps);
    var want = current();
    if (started === null) { started = performance.now(); if (lesson.seconds) startClock(); }
    var right = k === want || (caps && /[a-z]/i.test(want) && k.toLowerCase() === want.toLowerCase());
    var ruleMsg = null;
    if (right && lesson.shiftRule && needsShift(want)) {
      var side = shiftSide(want);
      if (!shiftHeld[side]) { right = false; ruleMsg = 'Use the ' + side + ' Shift for this one: the other hand from the letter!'; }
    }
    if (right) {
      typed++; missesInARow = 0;
      mood(fingersFor(want), 'happy');
      pos++;
      if (pos >= lines[line].length) {
        line++; pos = 0;
        if (line >= lines.length) { finish(); return; }
        if (!lesson.name) TPProgress.saveLine(lesson.id, line);
        showLine();
      } else mark();
    } else {
      wrong++; missesInARow++;
      var tile = tileAt(pos);
      tile.classList.remove('oops'); void tile.offsetWidth; tile.classList.add('oops');
      setTimeout(function () { tile.classList.remove('oops'); }, 320);
      mood(fingersFor(want), missesInARow >= 3 ? 'dizzy' : 'oops');   // three misses in a row: dizzy
      if (ruleMsg) say.textContent = ruleMsg;
    }
  }
  document.addEventListener('keydown', onKey);
  document.addEventListener('keyup', function (e) { if (e.key === 'Shift') shiftHeld[e.code === 'ShiftRight' ? 'right' : 'left'] = false; });
  window.addEventListener('blur', function () { shiftHeld.left = shiftHeld.right = false; });

  // a timed check: the bar counts down
  function startClock() {
    var end = performance.now() + lesson.seconds * 1000;
    timer = setInterval(function () {
      var left = Math.max(0, end - performance.now());
      document.getElementById('bar').style.width = (100 * left / (lesson.seconds * 1000)) + '%';
      document.getElementById('clock').textContent = Math.ceil(left / 1000) + 's';
      if (left <= 0) { clearInterval(timer); if (running) finish(); }
    }, 200);
  }

  // ---------------- the cards: meet the keys, and the results ----------------
  function card(html) {
    var shade = document.createElement('div'); shade.className = 'card-shade';
    var c = document.createElement('div'); c.className = 'card'; c.setAttribute('role', 'dialog'); c.innerHTML = html;
    shade.appendChild(c); document.body.appendChild(shade);
    return shade;
  }
  function esc(s) { var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

  /** Name lessons: lines from the child's own name (letters only, small letters; kept on this page only, never saved). */
  function nameLines(first, last) {
    function clean(s) { return (s || '').toLowerCase().replace(/[^a-z]/g, '').slice(0, 14); }
    first = clean(first) || 'friend'; last = clean(last) || 'park';
    var w = lesson.name === 'first' ? [first] : lesson.name === 'last' ? [last] : [first + ' ' + last];
    var out = [];
    for (var i = 0; i < 6; i++) {
      var l = w[0];
      if (lesson.name !== 'both' && i % 2 === 1 && (l.length * 2 + 1) <= 16) l = l + ' ' + l;
      out.push(l);
    }
    return out;
  }

  function intro() {
    running = false;
    var keysHtml = (lesson.keys || []).filter(function (k) { return k !== ' '; }).slice(0, 6).map(function (k) {
      return '<div class="tile' + ('\n\b\t'.indexOf(k) >= 0 ? ' special' : '') + '">' + esc(/[a-z]/.test(k) ? k.toUpperCase() : tileText(k)) + '</div>';
    }).join('');
    var nameBox = lesson.name ? '<div class="name-box">' +
      (lesson.name !== 'last' ? '<label>First name <input id="first" autocomplete="off" spellcheck="false" maxlength="14"></label>' : '') +
      (lesson.name !== 'first' ? '<label>Last name <input id="last" autocomplete="off" spellcheck="false" maxlength="14"></label>' : '') + '</div>' : '';
    var extra = lesson.goal ? '<p class="goal">Goal: ' + lesson.goal + '% right or better</p>' :
                lesson.seconds ? '<p class="goal">You have ' + lesson.seconds + ' seconds</p>' : '';
    var shade = card(
      '<p class="unit-name">' + esc(grade.name + ' · ' + unit.title) + '</p>' +
      '<h2>' + esc(lesson.title) + '</h2>' +
      '<div class="meet" id="meet">' + (keysHtml ? '<div class="bigkeys">' + keysHtml + '</div>' : '') + '</div>' +
      '<p>' + esc(lesson.intro) + '</p>' + nameBox + extra +
      '<div class="buttons"><button class="pill blue" id="go">' + (line > 0 ? 'Keep going' : 'Start') + '</button></div>' +
      '<p class="hint">or press Enter</p>');
    var meet = shade.querySelector('#meet');
    var first = (lesson.keys || []).filter(function (k) { return FINGER[base(k)] && k !== ' '; });
    var a = first.length ? FINGER[base(first[0])] : { hand: 'left', finger: 'pointer' };
    var b = first.length > 1 ? FINGER[base(first[first.length - 1])] : { hand: 'right', finger: a.finger };
    var h1 = TPFingers.make(a.hand === 'right' ? 'right' : 'left', a.finger);
    var h2 = TPFingers.make(b.hand === 'left' && a.hand === 'left' ? 'right' : (b.hand === 'left' ? 'left' : 'right'), b.finger);
    h1.el.classList.add('idle'); h2.el.classList.add('idle');
    meet.insertBefore(h1.el, meet.firstChild); meet.appendChild(h2.el);
    setTimeout(function () { h1.setMood('happy'); h2.setMood('happy'); }, 400);   // a hello hop
    function go() {
      if (lesson.name) {
        lines = nameLines((shade.querySelector('#first') || {}).value, (shade.querySelector('#last') || {}).value);
        line = 0;
      }
      document.removeEventListener('keydown', onIntroKey);
      shade.remove(); running = true; showLine();
    }
    function onIntroKey(e) { if (e.key === 'Enter') { e.preventDefault(); go(); } }
    shade.querySelector('#go').addEventListener('click', go);
    var firstInput = shade.querySelector('input');
    (firstInput || shade.querySelector('#go')).focus();
    document.addEventListener('keydown', onIntroKey);
  }

  function finish() {
    running = false;
    clearInterval(timer);
    var seconds = lesson.seconds ? Math.min(lesson.seconds, (performance.now() - started) / 1000) :
                  Math.max(1, (performance.now() - (started || performance.now())) / 1000);
    var accuracy = Math.round(100 * typed / Math.max(1, typed + wrong));
    var wpm = Math.round((typed / 5) / (Math.max(1, seconds) / 60));
    // stars: 3 for 95% right or better, 2 for 85% or better, otherwise 1
    var stars = accuracy >= 95 ? 3 : accuracy >= 85 ? 2 : 1;
    TPProgress.finish(lesson.id, { stars: stars, accuracy: accuracy, wpm: wpm });
    allFingers(function (f) { f.el.classList.remove('active'); f.setMood('sparkle'); });
    var next = TPCourse.next(lesson.id);
    var msg = stars === 3 ? 'Amazing!' : stars === 2 ? 'Great job!' : 'Well done!';
    var goal = lesson.goal ? (accuracy >= lesson.goal ? '<p class="goal ok">Goal reached: ' + lesson.goal + '% right!</p>' :
                                                        '<p class="goal">Goal: ' + lesson.goal + '% right. Try again to reach it!</p>') : '';
    card(
      '<h2>' + msg + '</h2>' +
      '<div class="stars big" aria-label="' + stars + ' of 3 stars">' + [1, 2, 3].map(function (s) { return '<span class="star' + (s <= stars ? ' on' : '') + '"></span>'; }).join('') + '</div>' +
      '<div class="facts"><span><b>' + accuracy + '%</b>right</span><span><b>' + wpm + '</b>words a minute</span><span><b>' + Math.round(seconds) + 's</b>time</span></div>' +
      goal + '<p class="target">' + esc(grade.name) + ' target: ' + esc(grade.target) + '</p>' +
      '<div class="buttons">' +
        (next ? '<a class="pill orange" href="lesson.html?id=' + next.id + '">Next lesson</a>' : '') +
        '<a class="pill blue" href="lesson.html?id=' + lesson.id + '">Try again</a>' +
        '<a class="pill" href="grade.html?g=' + grade.id + '">' + esc(grade.name) + ' lessons</a>' +
      '</div>' +
      '<a class="game-link" href="../games/typing-dash.html">Practise your keys in Typing Dash &rarr;</a>' +
      '<p class="hint">Enter: ' + (next ? 'next lesson' : 'try again') + '</p>');
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); location.href = 'lesson.html?id=' + (next ? next.id : lesson.id); }
    });
    window.TPLastResult = { stars: stars, accuracy: accuracy, wpm: wpm };
  }

  if (lines.length) showLine();
  intro();
})();
