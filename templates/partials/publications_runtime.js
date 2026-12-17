var publicationsData = [];
var filterInput;
var currentSet;
var takeaways = {};
var filterText = '';
var linkedPaperHighlightTimer;

// A word in the page's language, from window.UI_TEXT (base_build.html), or the English one.
function uiWord(key, english) {
    return (window.UI_TEXT && window.UI_TEXT[key]) || english;
}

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
        publication.doi,
        publication.arxiv ? 'arXiv ' + publication.arxiv : '',
        takeaways[publicationAnchorId(publication)]
    ].join(' ').toLowerCase();
    return hay.indexOf(text) !== -1;
}

// Which papers the address asks for. The landing page is the Highlights.
function setInAddress() {
    var view = new URLSearchParams(window.location.search).get('view');
    if (isPaperLink()) return 'all';
    if (view === 'all' || view === 'corresponding') return view;
    return document.getElementById('highlights') ? 'highlights' : 'all';
}

function isPaperLink() {
    return /^#paper-/.test(window.location.hash);
}

function setAddress(set) {
    return window.location.pathname + (set === 'highlights' ? '' : '?view=' + set);
}

// A search always looks through every paper, whichever set it starts from.
function shownSet() {
    return filterText.trim() ? 'all' : currentSet;
}

function currentPublications() {
    var text = filterText.trim().toLowerCase();
    var corresponding = shownSet() === 'corresponding';
    return publicationsData.filter(function (publication) {
        return publicationMatches(publication, text) && (!corresponding || publication.is_corresponding);
    }).sort(function (a, b) {
        return parseInt(b.year, 10) - parseInt(a.year, 10);
    });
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

var figureOverlay;
var figureTrigger;

function openFigure(link) {
    if (!figureOverlay) {
        figureOverlay = document.createElement('div');
        figureOverlay.className = 'figure-lightbox';
        figureOverlay.setAttribute('role', 'dialog');
        figureOverlay.setAttribute('aria-modal', 'true');
        figureOverlay.setAttribute('aria-label', uiWord('pubs_enlarged_figure', 'Enlarged figure'));
        figureOverlay.innerHTML = '<img alt=""><button class="figure-lightbox-close" type="button" aria-label="' + escapeHTML(uiWord('close', 'Close')) + '">&times;</button>';
        figureOverlay.addEventListener('click', closeFigure);
        // One button in it: the Tab key has nowhere else to go while the page is covered.
        figureOverlay.addEventListener('keydown', function (e) {
            if (e.key === 'Tab') e.preventDefault();
        });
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

function goToLinkedPaper() {
    var target = document.getElementById(window.location.hash.slice(1));
    if (!target) return;

    clearLinkedPaperHighlight();
    target.classList.add('is-linked-target');
    target.scrollIntoView({ block: 'start' });
    window.history.replaceState(null, '', setAddress('all'));
    linkedPaperHighlightTimer = setTimeout(clearLinkedPaperHighlight, 9000);
}

function refresh() {
    var set = shownSet();
    document.documentElement.setAttribute('data-papers', set === 'highlights' ? 'highlights' : 'list');
    PageRail.markSet(set);
    renderPublications();
    PageRail.status(currentPublications().length, publicationsData.length, Boolean(filterText.trim()));
    YearBar.draw();
}

// Choosing a set ends a search.
function showSet(set) {
    currentSet = set;
    filterInput.value = filterText = '';
    refresh();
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
        card.setAttribute('data-years', publication.year);
        card.style.setProperty('--badge-hue', publication.badge_hue || badgeHue(code));

        var top = document.createElement('div');
        top.className = 'paper-card-top';
        var badgeHTML = '<div class="paper-card-badges"><span class="venue-badge">' + escapeHTML(code) + '</span>';
        if (publication.is_corresponding) {
            badgeHTML += '<span class="paper-role-pill">' + escapeHTML(uiWord('pubs_corresponding', 'Corresponding')) + '</span>';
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
            if (publication.doi && !publication.doi_down) {
                var doi = document.createElement('a');
                doi.className = 'paper-link';
                doi.href = 'https://doi.org/' + publication.doi;
                doi.target = '_blank';
                doi.rel = 'noopener noreferrer';
                doi.textContent = uiWord('pubs_open_doi', 'open DOI');
                actions.appendChild(doi);
            }
            if (patentUrl) {
                var patent = document.createElement('a');
                patent.className = 'paper-link';
                patent.href = patentUrl;
                patent.target = '_blank';
                patent.rel = 'noopener noreferrer';
                patent.textContent = uiWord('pubs_patent', 'patent');
                actions.appendChild(patent);
            }
            if (publication.arxiv) {
                var arxiv = document.createElement('a');
                arxiv.className = 'paper-link';
                arxiv.href = 'https://arxiv.org/abs/' + publication.arxiv;
                arxiv.target = '_blank';
                arxiv.rel = 'noopener noreferrer';
                arxiv.textContent = 'arXiv';
                actions.appendChild(arxiv);
            }
            if (publication.html_url) {
                var html = document.createElement('a');
                html.className = 'paper-link';
                html.href = publication.html_url;
                html.target = '_blank';
                html.rel = 'noopener noreferrer';
                html.textContent = uiWord('pubs_read_online', 'read online');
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
                correction.textContent = uiWord('pubs_corrigendum', 'corrigendum');
                actions.appendChild(correction);
            }
            card.appendChild(actions);
        }

        citations.appendChild(card);
    }
}

publicationsData = window.__PUBLICATIONS_DATA__ || [];
filterInput = document.getElementById('publicationFilter');
document.querySelectorAll('.highlight-card').forEach(function (card) {
    takeaways[card.getAttribute('data-paper')] = card.querySelector('.highlight-takeaway').textContent;
});

filterInput.addEventListener('input', function () {
    filterText = filterInput.value;
    refresh();
    PageRail.toTop();
});

PageRail.onClear(function () {
    showSet(currentSet);
    PageRail.toTop();
});

document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
        clearLinkedPaperHighlight();
        closeFigure();
    }
});

document.addEventListener('click', function (event) {
    var link = event.target.closest('a[data-figure], a[data-set]');
    if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (link.hasAttribute('data-figure')) {
        openFigure(link);
        return;
    }
    var set = link.getAttribute('data-set');
    if (setInAddress() !== set) window.history.pushState(null, '', setAddress(set));
    showSet(set);
    PageRail.toTop();
    // The links among the cards disappear with them: hand the focus on.
    if (!link.closest('.page-rail')) document.getElementById('citations').focus({ preventScroll: true });
});

// Back and Forward move between the sets; the browser restores the scroll.
window.addEventListener('popstate', function () {
    if (!isPaperLink()) showSet(setInAddress());
});

// "in the list" must find its paper even while a search hides it.
window.addEventListener('hashchange', function () {
    if (!isPaperLink()) return;
    showSet('all');
    goToLinkedPaper();
});

showSet(setInAddress());
if (isPaperLink()) goToLinkedPaper();
