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
  if (typeof WebGLRenderingContext === 'undefined' && typeof WebGL2RenderingContext === 'undefined') return false;
  // Probe each context type on its own canvas: a throw or rejection for one
  // type must not skip the others, and failIfMajorPerformanceCaveat:false keeps
  // software/SwiftShader contexts in play (three r160 supports WebGL 1 too).
  for (const type of ['webgl2', 'webgl', 'experimental-webgl']) {
    try {
      const canvas = document.createElement('canvas');
      const gl = canvas.getContext(type, { failIfMajorPerformanceCaveat: false });
      if (gl) {
        const lose = gl.getExtension('WEBGL_lose_context');
        if (lose) lose.loseContext();
        return true;
      }
    } catch (err) {
      console.warn('[graph] WebGL probe failed for ' + type, err);
    }
  }
  return false;
}

function showFatal(title, detail) {
  const loading = document.getElementById('loading');
  if (!loading) return;
  loading.hidden = false;
  loading.innerHTML = '<h2></h2><p></p>';
  loading.querySelector('h2').textContent = title;
  loading.querySelector('p').textContent = detail;
}

// The probe only picks the message. Always attempt the bundle: a false
// negative (transient GPU process startup, context-slot pressure, a browser
// that only grants a context with three's own attributes) should not block the
// graph when three r160 might still create a context successfully.
const hasWebGL = webglAvailable();
if (!hasWebGL) console.warn('[graph] WebGL probe negative — still attempting to start (three r160 tries webgl2 → webgl).');

import('./graph-main.js').catch((err) => {
  console.error('[graph] failed to start', err);
  if (!hasWebGL) {
    showFatal(
      'WebGL unavailable / 無法使用 WebGL',
      'The graph needs WebGL. Enable hardware acceleration in your browser settings (chrome://gpu reports why it is disabled), update your graphics driver, or open this page in another browser. ' +
      '圖形需要 WebGL。請在瀏覽器設定中啟用硬體加速，或改用其他瀏覽器。'
    );
  } else {
    showFatal(
      'Graph failed to start / 圖形啟動失敗',
      'WebGL context creation failed, or the graph bundle could not load. Reload the page; if it persists, enable hardware acceleration. ' +
      'WebGL 建立失敗或程式載入失敗。請重新載入頁面。'
    );
  }
});
