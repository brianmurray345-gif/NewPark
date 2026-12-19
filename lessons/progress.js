/* Typing Park Lessons - saved progress.
   Everything about saving lives in this one file, so it can later be swapped for user accounts
   without touching the lessons. For now progress is kept in this browser (localStorage). */
(function () {
  var KEY = 'typingpark-lessons-v1';

  function load() {
    try {
      var data = JSON.parse(localStorage.getItem(KEY));
      if (data && typeof data === 'object' && data.lessons) return data;
    } catch (e) { /* private mode or broken data: start fresh */ }
    return { lessons: {} };
  }

  function save(data) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) { /* storage full or blocked */ }
  }

  window.TPProgress = {
    /** What is saved for one lesson: { stars, bestAccuracy, bestWpm, done, line } or null. */
    get: function (id) {
      return load().lessons[id] || null;
    },

    /** A finished lesson: keeps the best stars, accuracy and speed. */
    finish: function (id, result) {
      var data = load();
      var old = data.lessons[id] || {};
      data.lessons[id] = {
        done: true,
        stars: Math.max(old.stars || 0, result.stars),
        bestAccuracy: Math.max(old.bestAccuracy || 0, result.accuracy),
        bestWpm: Math.max(old.bestWpm || 0, result.wpm),
        line: 0
      };
      save(data);
      return data.lessons[id];
    },

    /** A lesson left part way: remembers which line to resume from. */
    saveLine: function (id, line) {
      var data = load();
      var entry = data.lessons[id] || {};
      entry.line = line;
      data.lessons[id] = entry;
      save(data);
    },

    /** Forget the resume point (Restart). */
    clearLine: function (id) {
      this.saveLine(id, 0);
    }
  };
})();
