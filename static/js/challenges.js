// challenges.js — Core runner logic for interactive coding challenges
// No imports, no frameworks. All functions are global for inline onclick use.

// Map of challenge id → Ace Editor instance
var editors = {};

// ---------------------------------------------------------------------------
// initChallenge(id)
// Loads saved code from localStorage (or falls back to the seed textarea),
// creates an Ace Editor, and auto-saves on every change.
// ---------------------------------------------------------------------------
function initChallenge(id) {
    var seedEl = document.getElementById('seed-' + id);
    if (!seedEl) return;
    var seed  = seedEl.value;
    var saved = null;
    try { saved = localStorage.getItem('challenge-code-' + id); } catch (e) {}

    var editor = ace.edit('editor-' + id);
    editor.setTheme('ace/theme/monokai');
    editor.session.setMode('ace/mode/javascript');
    editor.setFontSize(13);
    editor.setShowPrintMargin(false);
    editor.setValue(saved !== null ? saved : seed, -1); // -1 = move cursor to start
    editors[id] = editor;

    editor.session.on('change', function () {
        try { localStorage.setItem('challenge-code-' + id, editor.getValue()); } catch (e) {}
    });
}

// ---------------------------------------------------------------------------
// runChallenge(id, html, css)
// Builds a complete HTML document from the scaffold + user code and loads it
// into the sandboxed output iframe. Errors posted from the iframe via
// postMessage are displayed in the .challenge-error div.
// ---------------------------------------------------------------------------
function runChallenge(id, html, css) {
    var editor = editors[id];
    if (!editor) return;
    var userCode = editor.getValue();

    var errorEl = document.getElementById('error-' + id);
    errorEl.textContent = '';
    errorEl.classList.remove('has-error');

    // Build srcdoc. '</scr' + 'ipt>' split prevents the outer HTML parser
    // from terminating the script block prematurely.
    var srcdoc =
        '<!DOCTYPE html><html><head><style>' + css + '<\/style><\/head><body>' +
        html +
        '<script>' +
        'window.onerror = function(msg, src, line) {' +
        '  parent.postMessage({ challengeId: "' + id + '", error: msg + " (line " + line + ")" }, "*");' +
        '  return true;' +
        '};' +
        'try {' + userCode + '} catch(e) {' +
        '  parent.postMessage({ challengeId: "' + id + '", error: e.message }, "*");' +
        '}' +
        '<\/script>' +
        '<\/body><\/html>';

    var iframe = document.getElementById('output-' + id);
    iframe.srcdoc = srcdoc;
}

// Receive error messages posted from inside sandboxed iframes
window.addEventListener('message', function (e) {
    var data = e.data;
    if (data && data.challengeId && data.error) {
        var errorEl = document.getElementById('error-' + data.challengeId);
        if (errorEl) {
            errorEl.textContent = 'Error: ' + data.error;
            errorEl.classList.add('has-error');
        }
    }
});

// ---------------------------------------------------------------------------
// showSolution(id)
// Toggles the solution panel and updates the button label.
// ---------------------------------------------------------------------------
function showSolution(id) {
    var panel = document.getElementById('solution-' + id);
    var btn   = document.getElementById('solution-btn-' + id);
    if (!panel) return;
    var hidden = panel.style.display === 'none' || panel.style.display === '';
    panel.style.display = hidden ? 'block' : 'none';
    if (btn) btn.textContent = hidden ? 'Hide Solution' : 'Show Solution';
}

// ---------------------------------------------------------------------------
// resetChallenge(id)
// Restores the seed starter code, clears localStorage, blanks the iframe.
// ---------------------------------------------------------------------------
function resetChallenge(id) {
    var seedEl = document.getElementById('seed-' + id);
    if (!seedEl) return;
    var seed   = seedEl.value;
    var editor = editors[id];
    if (editor) editor.setValue(seed, -1);
    try { localStorage.removeItem('challenge-code-' + id); } catch (e) {}

    var iframe  = document.getElementById('output-' + id);
    if (iframe) iframe.srcdoc = '';

    var errorEl = document.getElementById('error-' + id);
    if (errorEl) {
        errorEl.textContent = '';
        errorEl.classList.remove('has-error');
    }
}

// ---------------------------------------------------------------------------
// checkJinjaAnswer(id, patterns)
// String-match check for the Jinja challenge (no code execution).
// patterns  — array of strings that must appear in the textarea value.
// ---------------------------------------------------------------------------
function checkJinjaAnswer(id, patterns) {
    var textarea   = document.getElementById('jinja-answer-' + id);
    var resultsEl  = document.getElementById('jinja-results-' + id);
    if (!textarea || !resultsEl) return;

    var answer = textarea.value;
    var html   = '';

    patterns.forEach(function (pattern) {
        var found = answer.indexOf(pattern) !== -1;
        html +=
            '<div class="jinja-check ' + (found ? 'check-pass' : 'check-fail') + '">' +
            (found ? '&#10003;' : '&#10007;') +
            ' <code>' + escapeHtml(pattern) + '</code>' +
            '</div>';
    });

    resultsEl.innerHTML = html;
}

function escapeHtml(str) {
    return str
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}
