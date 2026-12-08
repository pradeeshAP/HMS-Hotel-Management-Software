/* FD-38: search and status filter for the Conversations list (small helper script; no data leaves the page). */
(function () {
  var box = document.querySelector('.gc-inbox');
  if (!box) return;
  var input = box.querySelector('.gc-search__in');
  var chips = box.querySelectorAll('.gc-chips button');
  var items = box.querySelectorAll('.gc-item');
  var empty = box.querySelector('.gc-empty');
  var status = 'all';
  function apply() {
    var q = (input.value || '').trim().toLowerCase(), shown = 0;
    items.forEach(function (li) {
      var ok = (status === 'all' || li.getAttribute('data-s') === status) && (!q || li.textContent.toLowerCase().indexOf(q) > -1);
      li.hidden = !ok;
      if (ok) shown++;
    });
    empty.hidden = shown > 0;
  }
  input.addEventListener('input', apply);
  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      chips.forEach(function (c) { c.classList.remove('is-on'); c.setAttribute('aria-pressed', 'false'); });
      b.classList.add('is-on'); b.setAttribute('aria-pressed', 'true');
      status = b.getAttribute('data-f');
      apply();
    });
  });
})();
