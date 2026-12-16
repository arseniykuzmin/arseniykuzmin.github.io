// The year bar: a map of the cards on the page, beside them on wide screens and
// in the sheet below 1120px. It never moves or folds; scrolling only lights the
// years on screen. A card says its years in data-years: "2018" or "2019 2026".
// Call YearBar.draw() whenever other cards are shown.
var YearBar = (function () {
    var bars = document.querySelectorAll('[data-year-bar]');
    var header = document.querySelector('.site-header');
    var cards = [];
    var waiting = false;
    var markTimer;

    function unmark() {
        clearTimeout(markTimer);
        cards.forEach(function (card) {
            card.element.classList.remove('is-year-target');
        });
    }

    // The first card of a section brings the section's heading with it.
    function landing(element) {
        var section = element.closest('[data-year-section]');
        if (!section) return element;
        var first = cards.filter(function (card) { return section.contains(card.element); })[0].element;
        return first.offsetTop === element.offsetTop ? section : element;
    }

    function goTo(year) {
        var ofYear = cards.filter(function (card) { return card.from <= year && year <= card.to; });
        var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        unmark();
        ofYear.forEach(function (card) {
            card.element.classList.add('is-year-target');
        });
        markTimer = setTimeout(unmark, 3500);
        landing(ofYear[0].element).scrollIntoView({ block: 'start', behavior: still ? 'auto' : 'smooth' });
    }

    function light() {
        var top = header.getBoundingClientRect().bottom;
        waiting = false;
        var seen = cards.filter(function (card) {
            var box = card.element.getBoundingClientRect();
            return box.bottom - 60 > top && box.top + 60 < window.innerHeight;
        });
        bars.forEach(function (bar) {
            bar.querySelectorAll('button').forEach(function (button) {
                var year = Number(button.textContent);
                button.toggleAttribute('data-on-screen', seen.some(function (card) {
                    return card.from <= year && year <= card.to;
                }));
            });
        });
    }

    function lightSoon() {
        if (waiting) return;
        waiting = true;
        requestAnimationFrame(light);
    }

    bars.forEach(function (bar) {
        bar.addEventListener('click', function (event) {
            var button = event.target.closest('button');
            if (!button) return;
            PageRail.close();
            goTo(Number(button.textContent));
        });
    });
    window.addEventListener('scroll', lightSoon, { passive: true });
    window.addEventListener('resize', lightSoon);

    return {
        draw: function () {
            var years = [];
            unmark();
            cards = [];
            document.querySelectorAll('.rail-main [data-years]').forEach(function (element) {
                if (!element.getClientRects().length) return;
                var span = element.getAttribute('data-years').split(' ').map(Number);
                var card = { element: element, from: span[0], to: span[span.length - 1] };
                cards.push(card);
                for (var year = card.from; year <= card.to; year++) {
                    if (years.indexOf(year) === -1) years.push(year);
                }
            });
            years.sort(function (a, b) { return b - a; });
            bars.forEach(function (bar) {
                bar.textContent = '';
                bar.style.setProperty('--years', years.length);
                bar.closest('nav').classList.toggle('is-idle', years.length < 2);
                years.forEach(function (year) {
                    var button = document.createElement('button');
                    button.type = 'button';
                    button.textContent = year;
                    bar.appendChild(button);
                });
            });
            light();
        }
    };
})();
