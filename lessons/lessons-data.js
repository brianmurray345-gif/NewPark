/* Typing Park Lessons - the course.
   A lesson is a title, a short "meet the keys" intro and a list of lines to type.
   Adding a lesson = adding an entry here. Lessons without lines show as "coming soon". */
window.TPCourse = {
  grades: [
    { id: 'k', name: 'Kindergarten', short: 'K', topic: 'The home row', ready: true },
    { id: 'g1', name: 'Grade 1', short: 'G1', topic: 'Top and bottom rows', ready: false },
    { id: 'g2', name: 'Grade 2', short: 'G2', topic: 'All the letters and short words', ready: false },
    { id: 'g3', name: 'Grade 3', short: 'G3', topic: 'Words and capitals', ready: false },
    { id: 'g4', name: 'Grade 4', short: 'G4', topic: 'Sentences', ready: false },
    { id: 'g5', name: 'Grade 5', short: 'G5', topic: 'Numbers and punctuation', ready: false },
    { id: 'g6', name: 'Grade 6', short: 'G6', topic: 'Paragraphs and speed', ready: false }
  ],

  lessons: [
    {
      id: 'k-1', grade: 'k', title: 'F and J', keys: ['f', 'j'],
      intro: 'Put your pointer fingers on F and J. Can you feel the little bumps? They help your fingers find home without looking!',
      lines: [
        'fff jjj fff jjj',
        'f j f j f j',
        'ff jj ff jj',
        'fj fj jf jf',
        'jjf ffj jjf ffj',
        'fjf jfj fjf jfj',
        'f jj f jj ff j'
      ]
    },
    { id: 'k-2', grade: 'k', title: 'D and K', keys: ['d', 'k'] },
    { id: 'k-3', grade: 'k', title: 'S and L', keys: ['s', 'l'] },
    { id: 'k-4', grade: 'k', title: 'A and ;', keys: ['a', ';'] },
    { id: 'k-5', grade: 'k', title: 'Home row review', keys: [] }
  ],

  lesson: function (id) {
    for (var i = 0; i < this.lessons.length; i++) if (this.lessons[i].id === id) return this.lessons[i];
    return null;
  },
  grade: function (id) {
    for (var i = 0; i < this.grades.length; i++) if (this.grades[i].id === id) return this.grades[i];
    return null;
  },
  lessonsOf: function (gradeId) {
    return this.lessons.filter(function (l) { return l.grade === gradeId; });
  },
  /** The next lesson after this one in the same grade, or null. */
  next: function (id) {
    var l = this.lesson(id), list = this.lessonsOf(l.grade);
    var i = list.indexOf(l);
    return i >= 0 && i + 1 < list.length ? list[i + 1] : null;
  }
};
