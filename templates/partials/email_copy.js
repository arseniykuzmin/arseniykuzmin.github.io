(function () {
    var copyButtons = document.querySelectorAll('button[data-copy-text]');
    copyButtons.forEach(function (button) {
        button.addEventListener('click', function () {
            var text = button.getAttribute('data-copy-text') || '';
            if (!text) return;
            // A button that shows no text copies the whole address and says so
            // in a note: the address is put together only here, on a click.
            var domain = button.getAttribute('data-copy-domain');
            if (domain) text = text + '@' + domain;
            var note = document.getElementById(button.getAttribute('data-copy-note') || '');

            function markCopied() {
                if (note) note.textContent = ((window.UI_TEXT && window.UI_TEXT.copied) || 'Copied: {text}').replace('{text}', text);
                button.dataset.copied = 'true';
                window.setTimeout(function () {
                    delete button.dataset.copied;
                }, 1200);
            }

            function selectButtonText() {
                if (note) note.textContent = text;
                if (!window.getSelection || !document.createRange) return;
                var range = document.createRange();
                range.selectNodeContents(note || button);
                var selection = window.getSelection();
                selection.removeAllRanges();
                selection.addRange(range);
            }

            function fallbackCopy() {
                var textarea = document.createElement('textarea');
                textarea.value = text;
                textarea.setAttribute('readonly', '');
                textarea.style.position = 'fixed';
                textarea.style.left = '-9999px';
                document.body.appendChild(textarea);
                textarea.select();
                var copied = false;
                try {
                    copied = document.execCommand('copy');
                } catch (e) {
                    copied = false;
                }
                document.body.removeChild(textarea);
                if (copied) {
                    markCopied();
                } else {
                    selectButtonText();
                }
            }

            if (navigator.clipboard && navigator.clipboard.writeText) {
                navigator.clipboard.writeText(text).then(markCopied, fallbackCopy);
            } else {
                fallbackCopy();
            }
        });
    });
})();
