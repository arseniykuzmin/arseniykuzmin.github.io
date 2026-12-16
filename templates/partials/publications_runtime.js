var publicationsData = [];
var filterButton;
var correspondingButton;
var filterInput;
var sortAscending = false;
var filterFeatured = false;
var filterCorresponding = false;
var filterText = '';
var linkedPaperHighlightTimer;

function escapeHTML(value) {
    return String(value || '').replace(/[&<>"']/g, function (ch) {
        return {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#39;'
        }[ch];
    });
}

function venueCode(publication) {
    if (publication.venue_abbr) return publication.venue_abbr;
    if (!publication.venue) return 'Work';
    var words = publication.venue.match(/[A-Za-z0-9]+/g) || [];
    var code = words.map(function (word) { return word.charAt(0).toUpperCase(); }).join('');
    return code.length > 1 && code.length <= 10 ? code : words.slice(0, 2).join('').slice(0, 10);
}

function badgeHue(text) {
    var total = 0;
    var s = String(text || 'Work');
    for (var i = 0; i < s.length; i++) {
        total += s.charCodeAt(i);
    }
    return 20 + (total % 300);
}

function publicationAnchorId(publication) {
    if (publication.anchor_id) return publication.anchor_id;
    var key = publication.doi || publication.title || 'publication';
    var token = String(key).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
    return 'paper-' + (token || 'publication');
}

function authorNameSpan(name, isMe) {
    var safeName = escapeHTML(String(name || '').trim());
    if (isMe) {
        safeName = '<b><u>' + safeName + '</u></b>';
    }
    return '<span class="author-name">' + safeName + '</span>';
}

function cleanPublicationTitle(title) {
    return String(title || '')
        .replaceAll('$\\beta$p', 'βₚ')
        .replaceAll('$\\beta_p$', 'βₚ')
        .replaceAll('\\beta', 'β')
        .replaceAll('$', '')
        .replace(/\bH2\b/g, 'H₂')
        .replace(/\bD2\b/g, 'D₂')
        .replaceAll('Q-shu university experiment', 'Q-shu University Experiment')
        .replaceAll('B-N-O', 'B-\u2060N-\u2060O');
}

function normalizeAuthorText(author) {
    return String(author || '').trim().replace(/,(?=\S)/g, ', ').replace(/\s+/g, ' ');
}

function initialsName(nameParts) {
    nameParts = nameParts.map(function (part) {
        return part.trim();
    }).filter(Boolean);
    if (nameParts.length === 2) {
        var initials = nameParts[1].split(' ').map(function (initial) {
            return initial.charAt(0) + '.';
        }).join(' ');
        return (initials + ' ' + nameParts[0]).trim();
    }
    if (nameParts.length <= 1) {
        return nameParts[0] || '';
    }
    var initials = nameParts.slice(0, -1).map(function (initial) {
        return initial.charAt(0) + '.';
    }).join(' ');
    return (initials + ' ' + nameParts[nameParts.length - 1]).trim();
}

function transformAuthors(authors) {
    if (!authors) {
        return '';
    }

    if (authors.indexOf(' and ') === -1) {
        var nameParts = normalizeAuthorText(authors).split(', ');
        return authorNameSpan(initialsName(nameParts), authors.toLowerCase().includes('kuzmin'));
    } else {
        var authorList = authors.split(' and ');
        var transformedAuthors = authorList.map(function (author) {
            var nameParts = normalizeAuthorText(author).split(', ');
            return authorNameSpan(initialsName(nameParts), author.toLowerCase().includes('kuzmin'));
        });
        return transformedAuthors.join(', ');
    }
}

function publicationMatches(publication, text) {
    if (!text) return true;
    var hay = [
        publication.title,
        publication.translated_title,
        publication.authors,
        publication.venue,
        publication.venue_abbr,
        publication.year,
        publication.doi
    ].join(' ').toLowerCase();
    return hay.indexOf(text) !== -1;
}

function isFeatured(publication) {
    return Boolean(publication.aknotes && publication.aknotes.indexOf('featured') !== -1);
}

function isCorresponding(publication) {
    var markers = [publication.aknotes, publication.keywords].join(' ').toLowerCase();
    return markers.indexOf('corresponding') !== -1 || Boolean(publication.is_corresponding);
}

function filtersActive() {
    return Boolean(filterText.trim() || filterFeatured || filterCorresponding);
}

function currentPublications() {
    var text = filterText.trim().toLowerCase();
    var list = publicationsData.filter(function (publication) {
        return (
            publicationMatches(publication, text) &&
            (!filterFeatured || isFeatured(publication)) &&
            (!filterCorresponding || isCorresponding(publication))
        );
    });

    list.sort(function (a, b) {
        var ya = parseInt(a.year, 10);
        var yb = parseInt(b.year, 10);
        return sortAscending ? ya - yb : yb - ya;
    });
    return list;
}

function clearLinkedPaperHighlight() {
    var highlighted = document.querySelector('.paper-card.is-linked-target');
    if (highlighted) {
        highlighted.classList.remove('is-linked-target');
    }
    if (linkedPaperHighlightTimer) {
        clearTimeout(linkedPaperHighlightTimer);
        linkedPaperHighlightTimer = null;
    }
}

var currentView = 'list';
var figureOverlay;
var figureTrigger;

function setView(view, updateUrl) {
    if (view !== 'highlights' || !document.getElementById('highlights')) {
        view = 'list';
    }
    currentView = view;
    document.querySelectorAll('[data-view-panel]').forEach(function (panel) {
        panel.hidden = panel.getAttribute('data-view-panel') !== view;
    });
    document.querySelectorAll('button[data-view]').forEach(function (button) {
        PageRail.press(button, button.getAttribute('data-view') === view);
    });
    updateStatus();
    if (updateUrl && window.history && window.history.replaceState) {
        window.history.replaceState(null, '', window.location.pathname + (view === 'highlights' ? '?view=highlights' : ''));
    }
}

function openFigure(link) {
    if (!figureOverlay) {
        figureOverlay = document.createElement('div');
        figureOverlay.className = 'figure-lightbox';
        figureOverlay.setAttribute('role', 'dialog');
        figureOverlay.setAttribute('aria-modal', 'true');
        figureOverlay.setAttribute('aria-label', 'Enlarged figure');
        figureOverlay.innerHTML = '<img alt=""><button class="figure-lightbox-close" type="button" aria-label="Close">&times;</button>';
        figureOverlay.addEventListener('click', closeFigure);
        document.body.appendChild(figureOverlay);
    }
    var thumb = link.querySelector('img');
    var image = figureOverlay.querySelector('img');
    var theme = document.documentElement.classList.contains('dark-mode') && link.hasAttribute('data-figure-dark') ? '-dark' : '';
    var tall = link.getAttribute('data-figure' + theme + '-tall');
    var wide = theme ? link.getAttribute('data-figure-dark') : link.href;
    image.src = tall && window.matchMedia('(max-width: 680px)').matches ? tall : wide;
    image.alt = thumb ? thumb.alt : '';
    figureTrigger = link;
    figureOverlay.classList.add('show');
    figureOverlay.querySelector('button').focus();
}

function closeFigure() {
    if (!figureOverlay || !figureOverlay.classList.contains('show')) return;
    figureOverlay.classList.remove('show');
    if (figureTrigger) figureTrigger.focus();
}

function applyLinkedPaperHighlight() {
    if (!window.location.hash) return;

    requestAnimationFrame(function () {
        var target = document.getElementById(window.location.hash.slice(1));
        if (!target) return;

        if (currentView !== 'list' && target.closest('[data-view-panel="list"]')) {
            setView('list', false);
        }
        clearLinkedPaperHighlight();
        target.classList.add('is-linked-target');
        target.scrollIntoView({ block: 'start' });

        if (window.history && window.history.replaceState) {
            window.history.replaceState(null, '', window.location.pathname + (currentView === 'highlights' ? '?view=highlights' : ''));
        }

        linkedPaperHighlightTimer = setTimeout(clearLinkedPaperHighlight, 9000);
    });
}

// The Highlights follow the same search, filters and order as the list.
function updateHighlights() {
    var grid = document.getElementById('highlights');
    if (!grid) return;
    var place = {};
    var text = filterText.trim().toLowerCase();
    publicationsData.forEach(function (publication) {
        place[publicationAnchorId(publication)] = publication;
    });
    Array.prototype.slice.call(highlightCards).sort(function (a, b) {
        return (sortAscending ? -1 : 1) * (highlightCards.indexOf(a) - highlightCards.indexOf(b));
    }).forEach(function (card) {
        var publication = place[card.getAttribute('data-paper')];
        var takeaway = card.querySelector('.highlight-takeaway').textContent.toLowerCase();
        card.hidden = !(
            (publicationMatches(publication, text) || takeaway.indexOf(text) !== -1) &&
            (!filterFeatured || isFeatured(publication)) &&
            (!filterCorresponding || isCorresponding(publication))
        );
        grid.appendChild(card);
    });
}

function updateStatus() {
    var inView = currentView === 'highlights' ? publicationsData.filter(function (publication) {
        return highlightCards.some(function (card) {
            return card.getAttribute('data-paper') === publicationAnchorId(publication);
        });
    }) : publicationsData;
    filterButton.querySelector('[data-count]').textContent = inView.filter(isFeatured).length;
    correspondingButton.querySelector('[data-count]').textContent = inView.filter(isCorresponding).length;
    if (currentView === 'highlights') {
        var shown = highlightCards.filter(function (card) { return !card.hidden; }).length;
        PageRail.status(shown, highlightCards.length, filtersActive());
    } else {
        PageRail.status(currentPublications().length, publicationsData.length, filtersActive());
    }
}

function refresh() {
    renderPublications();
    updateHighlights();
    updateStatus();
    PageRail.toTop();
}

function renderPublications() {
    var list = currentPublications();
    var citations = document.getElementById('citations');
    citations.innerHTML = '';

    for (var i = 0; i < list.length; i++) {
        var publication = list[i];
        var code = venueCode(publication);
        var card = document.createElement('article');
        card.className = 'paper-card publication-card';
        card.id = publicationAnchorId(publication);
        card.style.setProperty('--badge-hue', publication.badge_hue || badgeHue(code));

        var top = document.createElement('div');
        top.className = 'paper-card-top';
        var badgeHTML = '<div class="paper-card-badges"><span class="venue-badge">' + escapeHTML(code) + '</span>';
        if (isCorresponding(publication)) {
            badgeHTML += '<span class="paper-role-pill">Corresponding</span>';
        }
        badgeHTML += '</div>';
        top.innerHTML = badgeHTML + '<span class="paper-year">' + escapeHTML(publication.year) + '</span>';
        card.appendChild(top);

        var title = document.createElement('h2');
        title.className = 'paper-title';
        title.textContent = cleanPublicationTitle(publication.title);
        card.appendChild(title);

        if (publication.translated_title) {
            var subtitle = document.createElement('p');
            subtitle.className = 'paper-subtitle';
            subtitle.textContent = '(' + cleanPublicationTitle(publication.translated_title) + ')';
            card.appendChild(subtitle);
        }

        var authors = document.createElement('div');
        authors.className = 'authors';
        authors.innerHTML = transformAuthors(publication.authors);
        card.appendChild(authors);

        var meta = document.createElement('div');
        meta.className = 'paper-meta';
        var venueLine = String(publication.venue || '');
        if (publication.year) venueLine += ' ' + publication.year;
        if (publication.volume) venueLine += ', ' + publication.volume;
        if (publication.pages) venueLine += ', ' + publication.pages;
        meta.innerHTML = '<span class="paper-venue">' + escapeHTML(venueLine) + '</span>';
        card.appendChild(meta);

        var patentUrl = publication.patent_url || (publication.venue === 'Russian Patent' ? publication.url : '');
        if (publication.doi || publication.corrigendum_doi || patentUrl || publication.pdf_url || publication.html_url) {
            var actions = document.createElement('div');
            actions.className = 'paper-actions';
            if (publication.doi) {
                var doi = document.createElement('a');
                doi.className = 'paper-link';
                doi.href = 'https://doi.org/' + publication.doi;
                doi.target = '_blank';
                doi.rel = 'noopener noreferrer';
                doi.textContent = 'open DOI';
                actions.appendChild(doi);
            }
            if (patentUrl) {
                var patent = document.createElement('a');
                patent.className = 'paper-link';
                patent.href = patentUrl;
                patent.target = '_blank';
                patent.rel = 'noopener noreferrer';
                patent.textContent = 'patent';
                actions.appendChild(patent);
            }
            if (publication.html_url) {
                var html = document.createElement('a');
                html.className = 'paper-link';
                html.href = publication.html_url;
                html.target = '_blank';
                html.rel = 'noopener noreferrer';
                html.textContent = 'read online';
                actions.appendChild(html);
            }
            if (publication.pdf_url) {
                var pdf = document.createElement('a');
                pdf.className = 'paper-link';
                pdf.href = publication.pdf_url;
                pdf.target = '_blank';
                pdf.rel = 'noopener noreferrer';
                pdf.textContent = 'PDF';
                actions.appendChild(pdf);
            }
            if (publication.corrigendum_doi) {
                var correction = document.createElement('a');
                correction.className = 'paper-link';
                correction.href = 'https://doi.org/' + publication.corrigendum_doi;
                correction.target = '_blank';
                correction.rel = 'noopener noreferrer';
                correction.textContent = 'corrigendum';
                actions.appendChild(correction);
            }
            card.appendChild(actions);
        }

        citations.appendChild(card);
    }

    applyLinkedPaperHighlight();
}

publicationsData = window.__PUBLICATIONS_DATA__ || [];
var highlightCards = Array.prototype.slice.call(document.querySelectorAll('.highlight-card'));
filterButton = document.getElementById('filterButton');
correspondingButton = document.getElementById('correspondingButton');
filterInput = document.getElementById('publicationFilter');

document.querySelectorAll('button[data-order]').forEach(function (button) {
    button.addEventListener('click', function () {
        sortAscending = button.getAttribute('data-order') === 'oldest';
        document.querySelectorAll('button[data-order]').forEach(function (other) {
            PageRail.press(other, other === button);
        });
        refresh();
    });
});

filterButton.addEventListener('click', function () {
    filterFeatured = !filterFeatured;
    PageRail.press(filterButton, filterFeatured);
    refresh();
});

correspondingButton.addEventListener('click', function () {
    filterCorresponding = !filterCorresponding;
    PageRail.press(correspondingButton, filterCorresponding);
    refresh();
});

filterInput.addEventListener('input', function () {
    filterText = filterInput.value;
    refresh();
});

function clearFilters() {
    filterInput.value = filterText = '';
    filterFeatured = filterCorresponding = false;
    PageRail.press(filterButton, false);
    PageRail.press(correspondingButton, false);
    refresh();
}

PageRail.onClear(clearFilters);

document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
        clearLinkedPaperHighlight();
        closeFigure();
    }
});

document.querySelectorAll('button[data-view]').forEach(function (button) {
    button.addEventListener('click', function () {
        setView(button.getAttribute('data-view'), true);
        PageRail.close();
        PageRail.toTop();
    });
});

document.addEventListener('click', function (event) {
    var link = event.target.closest('a[data-figure]');
    if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    openFigure(link);
});

// "in the list" must find its paper even while a filter hides it.
window.addEventListener('hashchange', function () {
    if (window.location.hash && filtersActive()) clearFilters();
    else applyLinkedPaperHighlight();
});

setView(
    new URLSearchParams(window.location.search).get('view') === 'highlights' && !window.location.hash ? 'highlights' : 'list',
    false
);
renderPublications();
