// The year bar: a map of the cards on the page, beside them on wide screens and
// in the sheet below 1120px. It never moves or folds; scrolling only lights the
// years on screen. Call YearBar.draw() whenever other cards are shown.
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

    function goTo(year) {
        var ofYear = cards.filter(function (card) { return card.year === year; });
        var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        unmark();
        ofYear.forEach(function (card) {
            card.element.classList.add('is-year-target');
        });
        markTimer = setTimeout(unmark, 3500);
        ofYear[0].element.scrollIntoView({ block: 'start', behavior: still ? 'auto' : 'smooth' });
    }

    function light() {
        var top = header.getBoundingClientRect().bottom;
        var seen = {};
        waiting = false;
        cards.forEach(function (card) {
            var box = card.element.getBoundingClientRect();
            if (box.bottom - 60 > top && box.top + 60 < window.innerHeight) seen[card.year] = true;
        });
        bars.forEach(function (bar) {
            bar.querySelectorAll('button').forEach(function (button) {
                button.toggleAttribute('data-on-screen', Boolean(seen[button.textContent]));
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
            goTo(button.textContent);
        });
    });
    window.addEventListener('scroll', lightSoon, { passive: true });
    window.addEventListener('resize', lightSoon);

    return {
        draw: function () {
            var years = [];
            unmark();
            cards = [];
            document.querySelectorAll('.rail-main .paper-card').forEach(function (element) {
                var year = element.querySelector('.paper-year');
                if (!year || !element.getClientRects().length) return;
                cards.push({ element: element, year: year.textContent.trim() });
                if (years.indexOf(cards[cards.length - 1].year) === -1) years.push(cards[cards.length - 1].year);
            });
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
