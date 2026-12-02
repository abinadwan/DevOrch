// Local selection styling only. No network, recording, storage or transmission.
(function () {
  if (typeof document === 'undefined') return;
  document.addEventListener('click', event => {
    const item = event.target.closest('[data-choice]');
    if (!item) return;
    const group = item.closest('.options, .cards');
    if (group && !group.hasAttribute('data-multiselect')) {
      for (const other of group.querySelectorAll('[data-choice]')) other.classList.remove('selected');
    }
    item.classList.toggle('selected');
  });
})();
