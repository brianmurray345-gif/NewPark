/* Typing Park Lessons - the animal finger helpers (your artist's final finger animals).
   Each finger is a body plus six face layers on top: calm, blink, happy, sparkle, oops and dizzy.
   Pinky = pig, ring = chick, middle = cat, pointer = panda, thumb = puppy; each hand has its own colours. */
(function () {
  var base = (document.currentScript && document.currentScript.src.replace(/[^/]*$/, '')) || '';
  var ANIMAL = { pinky: 'pig', ring: 'chick', middle: 'cat', pointer: 'panda', thumb: 'puppy' };
  var FACES = ['calm', 'blink', 'happy', 'sparkle', 'oops', 'dizzy'];
  var all = [];

  function src(side, name, face) {
    return base + 'art/animal-' + (side === 'right' ? 'R' : 'L') + '-' + name + (face ? '-' + face : '') + '.webp';
  }

  /** One finger: side 'left' or 'right', name 'pinky' | 'ring' | 'middle' | 'pointer' | 'thumb'. */
  function make(side, name) {
    var el = document.createElement('span');
    el.className = 'finger animal';
    var body = document.createElement('img');
    body.src = src(side, name);
    body.alt = '';
    var face = document.createElement('img');
    face.className = 'face';
    face.alt = '';
    el.appendChild(body);
    el.appendChild(face);
    FACES.forEach(function (f) { new Image().src = src(side, name, f); });   // ready before they're needed

    var mood = 'calm', timer = null, blinking = false;
    function show(f) { face.src = src(side, name, f); }
    var api = {
      el: el, side: side, name: name, animal: ANIMAL[name],
      /** 'calm', 'happy', 'oops', 'dizzy' or 'sparkle'. Happy, oops and dizzy go back to calm by themselves;
          sparkle stays (the end of a lesson). Happy hops, oops and dizzy wobble. */
      setMood: function (m) {
        mood = m;
        show(m);
        el.classList.remove('happy', 'oops');
        clearTimeout(timer);
        if (m === 'happy' || m === 'oops' || m === 'dizzy') {
          void el.offsetWidth;                          // restart the movement
          el.classList.add(m === 'happy' ? 'happy' : 'oops');
          timer = setTimeout(function () { el.classList.remove('happy', 'oops'); api.setMood('calm'); }, m === 'dizzy' ? 1400 : m === 'oops' ? 800 : 550);
        }
      },
      blink: function () {
        if (mood !== 'calm' || blinking) return;
        blinking = true;
        show('blink');
        setTimeout(function () { blinking = false; if (mood === 'calm') show('calm'); }, 140);
      }
    };
    show('calm');
    all.push(api);
    return api;
  }

  // every calm animal blinks now and then, each at its own moment
  (function blinkSoon() {
    setTimeout(function () {
      if (all.length) all[Math.floor(Math.random() * all.length)].blink();
      blinkSoon();
    }, 500 + Math.random() * 900);
  })();

  window.TPFingers = { ANIMAL: ANIMAL, make: make };
})();
