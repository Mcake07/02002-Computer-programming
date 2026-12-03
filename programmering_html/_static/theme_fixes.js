/* external links should open in new tabs */
document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll('a.external').forEach(function (link) {
        link.setAttribute('target', '_blank');
    });
});

/* make top level TOC items unclickable */
document.addEventListener("DOMContentLoaded", function () {
    var elements = document.querySelectorAll('.toctree-l1');
    elements.forEach(function(el) {
        var toggle = el.querySelector('.toctree-toggle');
        if (toggle) {
            var anchor = el.querySelector('a');
            anchor.removeAttribute('href');
            anchor.addEventListener('click', function(e) {
                    el.querySelector('.toctree-toggle').click()
            });
        }
    });
});

/* Fix multiple TOC toggle buttons bug */
/* https://github.com/pydata/pydata-sphinx-theme/issues/2451 */
document.addEventListener("DOMContentLoaded", () => {
  const toggles = document.querySelectorAll(".primary-toggle");

  if (toggles.length >= 2) {
    toggles[1].addEventListener("click", (e) => {
      e.preventDefault();

      // Remove hover/focus state from the broken button
      toggles[1].blur();

      toggles[0].click();
    });
  }
});
