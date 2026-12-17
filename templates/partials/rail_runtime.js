// The rail of the list pages: its sheet on narrow screens, the count and Clear.
// Each page tells it what is shown with PageRail.status(shown, total, active).
var PageRail = (function () {
    var root = document.documentElement;
    var rail = document.getElementById('page-rail');
    var pill = document.getElementById('railPill');
    var scrim = document.getElementById('railScrim');
    var pillText = pill.querySelector('[data-pill-text]');
    var count = rail.querySelector('[data-rail-count]');
    var clear = rail.querySelector('[data-rail-clear]');
    var empty = document.querySelector('[data-rail-empty]');
    // The page writes its counts out in its own language: "{shown} of 16 projects", "16 projects".
    var ofText = rail.getAttribute('data-of');
    var ofShort = rail.getAttribute('data-of-short');
    var allText = rail.getAttribute('data-all');
    var rest = rail.getAttribute('data-rest');
    var restText = pillText.textContent;
    var label = restText;
    var open = false;

    function paint() {
        pillText.textContent = open ? (window.UI_TEXT && window.UI_TEXT.done) || 'Done' : label;
        pill.setAttribute('aria-expanded', open ? 'true' : 'false');
        root.classList.toggle('rail-open', open);
    }

    function setOpen(next) {
        open = next;
        paint();
    }

    pill.addEventListener('click', function () {
        setOpen(!open);
    });
    scrim.addEventListener('click', function () {
        setOpen(false);
    });
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && open) {
            setOpen(false);
            pill.focus();
        }
    });
    // The main menu and the sheet are never open together.
    document.querySelector('.nav-toggle').addEventListener('click', function () {
        setOpen(false);
    });
    rail.addEventListener('click', function (event) {
        if (event.target.closest('a')) setOpen(false);
    });
    rail.querySelectorAll('input[type="search"]').forEach(function (input) {
        input.addEventListener('keydown', function (event) {
            if (event.key === 'Enter') {
                input.blur();
                setOpen(false);
            }
        });
    });
    paint();

    return {
        // What is on the page now; `active` is true while a filter narrows it.
        status: function (shown, total, active) {
            count.textContent = active ? ofText.replace('{shown}', shown) : rest || allText;
            count.classList.toggle('is-rest', !active && Boolean(rest));
            clear.classList.toggle('is-idle', !active);
            if (empty) empty.hidden = shown > 0;
            label = active ? ofShort.replace('{shown}', shown) : restText;
            paint();
        },
        close: function () {
            setOpen(false);
        },
        markSet: function (set) {
            rail.querySelectorAll('[data-set]').forEach(function (link) {
                if (link.getAttribute('data-set') === set) link.setAttribute('aria-current', 'true');
                else link.removeAttribute('aria-current');
            });
        },
        onClear: function (reset) {
            clear.addEventListener('click', reset);
        },
        // A changed list starts at its top, not at the old scroll depth.
        toTop: function () {
            if (window.scrollY > 0) window.scrollTo(0, 0);
        }
    };
})();
