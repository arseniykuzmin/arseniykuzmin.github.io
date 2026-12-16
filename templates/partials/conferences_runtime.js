// Find and the sets on the Conferences page: the cards are in the page, newest
// first. A search looks through all of them, whichever set it starts from.
(function () {
    var input = document.getElementById('conferenceFilter');
    var cards = Array.prototype.map.call(document.querySelectorAll('.conference-card'), function (element) {
        return {
            element: element,
            scope: element.getAttribute('data-scope'),
            words: element.textContent.replace(/\s+/g, ' ').toLowerCase()
        };
    });
    var currentSet;

    function setInAddress() {
        var view = new URLSearchParams(window.location.search).get('view');
        return view === 'international' || view === 'domestic' ? view : 'all';
    }

    function refresh() {
        var text = input.value.trim().toLowerCase();
        var set = text ? 'all' : currentSet;
        var shown = cards.filter(function (card) {
            card.element.hidden = card.words.indexOf(text) === -1 || (set !== 'all' && card.scope !== set);
            return !card.element.hidden;
        }).length;
        PageRail.markSet(set);
        PageRail.status(shown, cards.length, text !== '');
        YearBar.draw();
    }

    // Choosing a set ends a search.
    function showSet(set) {
        currentSet = set;
        input.value = '';
        refresh();
    }

    input.addEventListener('input', function () {
        refresh();
        PageRail.toTop();
    });
    PageRail.onClear(function () {
        showSet(currentSet);
        PageRail.toTop();
    });
    document.addEventListener('click', function (event) {
        var link = event.target.closest('a[data-set]');
        if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        var set = link.getAttribute('data-set');
        event.preventDefault();
        if (setInAddress() !== set) {
            window.history.pushState(null, '', window.location.pathname + (set === 'all' ? '' : '?view=' + set));
        }
        showSet(set);
        PageRail.toTop();
    });
    window.addEventListener('popstate', function () {
        showSet(setInAddress());
    });
    showSet(setInAddress());
})();
