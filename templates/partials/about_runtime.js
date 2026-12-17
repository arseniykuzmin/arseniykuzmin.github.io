(function () {
    var educationItems = Array.prototype.slice.call(document.querySelectorAll('.education-item'));
    if (educationItems.length < 2 || !window.matchMedia) return;

    var desktopQuery = window.matchMedia('(min-width: 761px)');
    var syncing = false;

    function setSyncing(value) {
        syncing = value;
    }

    function syncEducation(open) {
        setSyncing(true);
        educationItems.forEach(function (item) {
            item.open = open;
        });
        window.requestAnimationFrame(function () {
            setSyncing(false);
        });
    }

    function normalizeDesktopState() {
        if (!desktopQuery.matches) return;
        var anyOpen = educationItems.some(function (item) {
            return item.open;
        });
        syncEducation(anyOpen);
    }

    educationItems.forEach(function (item) {
        item.addEventListener('toggle', function () {
            if (syncing || !desktopQuery.matches) return;
            syncEducation(item.open);
        });
    });

    if (desktopQuery.addEventListener) {
        desktopQuery.addEventListener('change', normalizeDesktopState);
    } else if (desktopQuery.addListener) {
        desktopQuery.addListener(normalizeDesktopState);
    }

    normalizeDesktopState();
})();

(function () {
    var reduceMotion = false;
    if (window.matchMedia) {
        reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    }

    if (reduceMotion || !('IntersectionObserver' in window)) return;

    var items = document.querySelectorAll('.reveal-item');
    if (!items.length) return;

    document.documentElement.classList.add('about-reveal-ready');

    var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
        });
    }, {
        rootMargin: '0px 0px -8% 0px',
        threshold: 0.08
    });

    items.forEach(function (item) {
        observer.observe(item);
    });
})();
