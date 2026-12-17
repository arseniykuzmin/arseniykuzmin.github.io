(function () {
    var copyButtons = document.querySelectorAll('.email-user-copy[data-copy-text]');
    copyButtons.forEach(function (button) {
        button.addEventListener('click', function () {
            var text = button.getAttribute('data-copy-text') || '';
            if (!text) return;

            function markCopied() {
                button.dataset.copied = 'true';
                window.setTimeout(function () {
                    delete button.dataset.copied;
                }, 1200);
            }

            function selectButtonText() {
                if (!window.getSelection || !document.createRange) return;
                var range = document.createRange();
                range.selectNodeContents(button);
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
