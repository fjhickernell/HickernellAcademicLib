document.addEventListener("DOMContentLoaded", () => {
  const checkboxes = [...document.querySelectorAll('input[type="checkbox"][data-filter]')];
  const questions = [...document.querySelectorAll(".stats-q[data-course]")];
  const sections = [...document.querySelectorAll("section.level2")]
    .filter(section => section.querySelector(".stats-q"));
  const note = document.querySelector("#filter-note");

  for (const question of questions) {
    const courses = document.createElement("span");
    courses.className = "stats-col-course";
    courses.textContent = question.dataset.course.split(" ").join(", ");
    question.prepend(courses);
  }

  function applyFilter() {
    const selected = checkboxes.filter(box => box.checked).map(box => box.dataset.filter);
    for (const question of questions) {
      question.hidden = !question.dataset.course.split(" ").some(course => selected.includes(course));
    }

    for (const section of sections) {
      section.hidden = !section.querySelector(".stats-q:not([hidden])");
      const link = document.getElementById(`toc-${section.id}`);
      if (link) link.closest("li").hidden = section.hidden;
    }

    note.textContent = selected.length
      ? `Showing questions for MATH ${selected.join(", ")}`
      : "Select a course to see its questions.";
  }

  for (const box of checkboxes) box.addEventListener("change", applyFilter);
  applyFilter();
});
