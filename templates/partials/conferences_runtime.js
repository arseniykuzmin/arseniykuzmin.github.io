// Find on the Conferences page: the cards are in the page, newest first.
(function () {
    var input = document.getElementById('conferenceFilter');
    var cards = Array.prototype.map.call(document.querySelectorAll('.conference-card'), function (element) {
        return { element: element, words: element.textContent.replace(/\s+/g, ' ').toLowerCase() };
    });

    function filter() {
        var text = input.value.trim().toLowerCase();
        var shown = cards.filter(function (card) {
            card.element.hidden = card.words.indexOf(text) === -1;
            return !card.element.hidden;
        }).length;
        PageRail.status(shown, cards.length, text !== '');
        YearBar.draw();
    }

    input.addEventListener('input', function () {
        filter();
        PageRail.toTop();
    });
    PageRail.onClear(function () {
        input.value = '';
        filter();
        PageRail.toTop();
    });
    filter();
})();
