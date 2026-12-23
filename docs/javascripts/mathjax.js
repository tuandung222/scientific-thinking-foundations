// Tắt lượt dựng tự động của MathJax để mỗi công thức chỉ được dựng một lần.
window.MathJax = {
  tex: { inlineMath: [["\\(", "\\)"]], displayMath: [["\\[", "\\]"]], processEscapes: true, processEnvironments: true },
  options: { ignoreHtmlClass: ".*|", processHtmlClass: "arithmatex" },
  startup: { typeset: false }
};
document$.subscribe(function render() {
  const started = window.MathJax.startup.promise;
  if (started) { started.then(() => MathJax.typesetPromise()); } else { setTimeout(render, 50); }
});
