// Find on the Projects page, and the mark on the place being read.
(function () {
    var input = document.getElementById('projectFilter');
    var groups = Array.prototype.map.call(document.querySelectorAll('.project-group'), function (section) {
        var title = section.querySelector('.project-group-title');
        return {
            section: section,
            title: title,
            place: title.textContent.toLowerCase(),
            link: document.querySelector('.rail-places a[href$="#' + title.id + '"]'),
            cards: Array.prototype.slice.call(section.querySelectorAll('.grid-item'))
        };
    });
    var total = document.querySelectorAll('.grid-item').length;
    // Find on a project page opens this page with its words.
    var asked = new URLSearchParams(window.location.search).get('q');
    if (asked) input.value = asked;

    function words(card) {
        var body = card.querySelector('.project-card-body').textContent;
        return (body + ' ' + card.querySelector('img').alt).toLowerCase();
    }

    function filter() {
        var text = input.value.trim().toLowerCase();
        var shown = 0;
        groups.forEach(function (group) {
            var all = group.place.indexOf(text) !== -1;
            var here = 0;
            group.cards.forEach(function (card) {
                card.hidden = !(all || words(card).indexOf(text) !== -1);
                if (!card.hidden) here += 1;
            });
            group.section.hidden = here === 0;
            group.link.parentNode.hidden = here === 0;
            shown += here;
        });
        PageRail.status(shown, total, text !== '');
        YearBar.draw();
        markPlace();
    }

    function markPlace() {
        var open = groups.filter(function (group) { return !group.section.hidden; });
        var line = parseFloat(getComputedStyle(groups[0].title).scrollMarginTop) + 12;
        var current = open[0];
        open.forEach(function (group) {
            if (group.title.getBoundingClientRect().top <= line) current = group;
        });
        // At the very end the last place is being read, however short it is.
        if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
            current = open[open.length - 1];
        }
        groups.forEach(function (group) {
            if (group === current) group.link.setAttribute('aria-current', 'true');
            else group.link.removeAttribute('aria-current');
        });
    }

    input.addEventListener('input', function () {
        filter();
        PageRail.toTop();
    });
    PageRail.onClear(function () {
        input.value = '';
        if (window.location.search) window.history.replaceState(null, '', window.location.pathname);
        filter();
        PageRail.toTop();
    });
    window.addEventListener('scroll', markPlace, { passive: true });
    window.addEventListener('resize', markPlace);
    window.addEventListener('hashchange', markPlace);
    filter();
})();
