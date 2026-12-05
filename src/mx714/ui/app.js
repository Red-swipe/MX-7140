// Mentis MX-714 | frontend shell only.
// The LCD is intentionally blank. Every keypress is forwarded to Python
// (pywebview js_api) so the engine can be wired in later without touching the UI.

(function () {
  const state = { shift: false, alpha: false };

  function sendToPython(payload) {
    // pywebview injects window.pywebview.api once the bridge is ready.
    if (window.pywebview && window.pywebview.api && window.pywebview.api.press) {
      window.pywebview.api.press(payload);
    }
  }

  function handlePress(btn) {
    const key = btn.dataset.key;
    if (!key) return;

    // Which legend is this press meant to trigger?
    const payload = {
      key: key,
      shift: state.shift ? (btn.dataset.shift || null) : null,
      alpha: state.alpha ? (btn.dataset.alpha || null) : null,
      shiftActive: state.shift,
      alphaActive: state.alpha,
    };

    if (key === 'shift') {
      state.shift = !state.shift;
      document.body.classList.toggle('shift-on', state.shift);
    } else if (key === 'alpha') {
      state.alpha = !state.alpha;
      document.body.classList.toggle('alpha-on', state.alpha);
    } else {
      // Any other key consumes the modifiers, like the real calculator.
      state.shift = false;
      state.alpha = false;
      document.body.classList.remove('shift-on', 'alpha-on');
    }

    sendToPython(payload);
  }

  document.addEventListener('click', function (e) {
    const btn = e.target.closest('button[data-key]');
    if (btn) handlePress(btn);
  });

  // Block the browser context menu and text selection so it feels like an app.
  document.addEventListener('contextmenu', function (e) { e.preventDefault(); });
})();
