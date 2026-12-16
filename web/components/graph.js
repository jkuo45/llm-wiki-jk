// Entry: defers the real graph module (and its three.js dependency) to a
// dynamic-import chunk so the HTML shell paints before the 985 kB bundle lands.

// three.js 0.160 tries webgl2 → webgl → experimental-webgl, so a WebGL 1-only
// browser still renders. When no context at all is available (hardware
// acceleration off, GPU blocklisted, sandboxed GPU) `new THREE.WebGLRenderer()`
// throws in core.js during module evaluation and the spinner never resolves —
// probe first so the reason is shown instead of a hang.
// ponytail: probe is webgl2||webgl, three >= r163 requires webgl2 — widen here
// if the dependency is bumped past 0.160 again.
function webglAvailable() {
  try {
    const canvas = document.createElement('canvas');
    return !!(canvas.getContext('webgl2') || canvas.getContext('webgl'));
  } catch {
    return false;
  }
}

function showFatal(title, detail) {
  const loading = document.getElementById('loading');
  if (!loading) return;
  loading.hidden = false;
  loading.innerHTML = '<h2></h2><p></p>';
  loading.querySelector('h2').textContent = title;
  loading.querySelector('p').textContent = detail;
}

if (!webglAvailable()) {
  showFatal(
    'WebGL unavailable / 無法使用 WebGL',
    'The graph needs WebGL. Enable hardware acceleration in your browser settings (chrome://gpu reports why it is disabled), update your graphics driver, or open this page in another browser. ' +
    '圖形需要 WebGL。請在瀏覽器設定中啟用硬體加速，或改用其他瀏覽器。'
  );
  console.warn('[graph] WebGL unavailable — graph not started.');
} else {
  import('./graph-main.js').catch((err) => {
    console.error('[graph] failed to start', err);
    showFatal(
      'Graph failed to start / 圖形啟動失敗',
      'WebGL context creation failed, or the graph bundle could not load. Reload the page; if it persists, enable hardware acceleration. ' +
      'WebGL 建立失敗或程式載入失敗。請重新載入頁面。'
    );
  });
}
