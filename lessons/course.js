/* Typing Park Lessons - easy access to the course (the course itself is lessons-data.js, made by src/make_course.py). */
(function () {
  var D = window.TPCourseData;
  function find(list, id) { for (var i = 0; i < list.length; i++) if (list[i].id === id) return list[i]; return null; }
  window.TPCourse = {
    grades: D.grades,
    units: D.units,
    lessons: D.lessons,
    grade: function (id) { return find(D.grades, id); },
    unit: function (id) { return find(D.units, id); },
    lesson: function (id) { return find(D.lessons, id); },
    unitsOf: function (gradeId) { return D.units.filter(function (u) { return u.grade === gradeId; }); },
    lessonsOf: function (unitOrGradeId) {
      return D.lessons.filter(function (l) { return l.unit === unitOrGradeId || l.grade === unitOrGradeId; });
    },
    /** The next lesson in the whole course (Grade 1 lesson 1 ... Grade 5 lesson 50), or null at the end. */
    next: function (id) {
      var i = D.lessons.indexOf(find(D.lessons, id));
      return i >= 0 && i + 1 < D.lessons.length ? D.lessons[i + 1] : null;
    }
  };
})();
