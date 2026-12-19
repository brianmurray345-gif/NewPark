/* Typing Park Lessons - the finger people (from the designer's Photoshop files: a body and three faces each). */
(function () {
  // Which finger person plays which finger (Claude's choice for the prototype):
  // pointer = the one with the tie, middle = lipstick, ring = big grin, pinky = bow, thumb = unsure.
  var WHO = { pointer: 1, middle: 2, ring: 4, pinky: 3, thumb: 5 };
  // Each person's three faces, by mood.
  var FACES = {
    1: { calm: 3, happy: 1, oops: 2 },
    2: { calm: 1, happy: 2, oops: 3 },
    3: { calm: 1, happy: 2, oops: 3 },
    4: { calm: 1, happy: 2, oops: 3 },
    5: { calm: 1, happy: 2, oops: 3 }
  };
  var base = (document.currentScript && document.currentScript.src.replace(/[^/]*$/, '')) || '';

  function make(person, mood) {
    var el = document.createElement('span');
    el.className = 'finger';
    var body = document.createElement('img');
    body.src = base + 'art/finger-' + person + '-body.png';
    body.alt = '';
    var face = document.createElement('img');
    face.className = 'face';
    face.alt = '';
    el.appendChild(body);
    el.appendChild(face);
    var api = {
      el: el,
      person: person,
      mood: null,
      setMood: function (m) {
        if (api.mood === m) return;
        api.mood = m;
        face.src = base + 'art/finger-' + person + '-face-' + FACES[person][m] + '.png';
      }
    };
    api.setMood(mood || 'calm');
    // preload the other faces so a change of mood is instant
    ['calm', 'happy', 'oops'].forEach(function (m) { new Image().src = base + 'art/finger-' + person + '-face-' + FACES[person][m] + '.png'; });
    return api;
  }

  window.TPFingers = { WHO: WHO, make: make };
})();
