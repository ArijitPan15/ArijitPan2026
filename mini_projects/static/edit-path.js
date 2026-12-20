(() => {
  const section = document.getElementById("edit-walk");
  const range = section.querySelector("#edit-step");
  if (range.max === "0") return;
  const path = section.querySelectorAll("[data-step]");
  const moves = section.querySelectorAll(".edit-moves li");
  function update() {
    const step = Number(range.value);
    path.forEach((cell) => {
      const position = Number(cell.dataset.step);
      cell.classList.toggle("walked", position <= step);
      cell.classList.toggle("current", position === step);
    });
    // Scroll only the grid. Keep the slider and surrounding page in place.
    const grid = section.querySelector(".scroll");
    const cell = section.querySelector(".current").getBoundingClientRect();
    const viewport = grid.getBoundingClientRect();
    const fixed = grid.querySelector("th").getBoundingClientRect().width;
    if (cell.right > viewport.right) grid.scrollLeft += cell.right - viewport.right + 4;
    if (cell.left < viewport.left + fixed) grid.scrollLeft -= viewport.left + fixed - cell.left + 4;
    moves.forEach((move, i) => { move.hidden = i !== step; });
    moves[step].value = step;
    range.setAttribute("aria-valuetext", step + " / " + range.max + " · " + moves[step].textContent);
  }
  range.addEventListener("input", update);
  section.querySelector(".walk-control").hidden = false;
  update();
})();
