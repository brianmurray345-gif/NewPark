/* Typing Park Lessons - the animal finger helpers (from the coloured example in the Typing Park coloring sheets).
   Each finger is its own animal, coloured like its keys: pinky = pig, ring = owl, middle = cat, pointer = panda,
   thumb = puppy. The left and right hands have different colours, as in the coloring sheet. */
(function () {
  var base = (document.currentScript && document.currentScript.src.replace(/[^/]*$/, '')) || '';
  var ANIMAL = { pinky: 'pig', ring: 'owl', middle: 'cat', pointer: 'panda', thumb: 'puppy' };

  /** One finger: side 'left' or 'right', name 'pinky' | 'ring' | 'middle' | 'pointer' | 'thumb'. */
  function make(side, name) {
    var el = document.createElement('span');
    el.className = 'finger animal';
    var img = document.createElement('img');
    img.src = base + 'art/animal-' + (side === 'right' ? 'R' : 'L') + '-' + name + '.webp';
    img.alt = '';
    el.appendChild(img);
    var timer = null;
    return {
      el: el,
      side: side,
      name: name,
      animal: ANIMAL[name],
      /** 'happy' = a little hop, 'oops' = a wobble; the animals have one face, so the mood is in the movement. */
      setMood: function (m) {
        el.classList.remove('happy', 'oops');
        if (m !== 'happy' && m !== 'oops') return;
        void el.offsetWidth;                       // restart the animation
        el.classList.add(m);
        clearTimeout(timer);
        timer = setTimeout(function () { el.classList.remove(m); }, 700);
      }
    };
  }

  window.TPFingers = { ANIMAL: ANIMAL, make: make };
})();
