(function () {
    var PASS = 'ADMIN';
    var KEY = 'ggAssetMedia';
    var params = new URLSearchParams(location.search);
    var body = document.body;
    var gate = document.getElementById('gate');

    if (params.get('guides') === '1') {
        body.classList.add('show-guides');
    }

    var only = params.get('only');
    if (only) {
        body.classList.add('is-only');
        document.querySelectorAll('.board').forEach(function (b) {
            if (b.getAttribute('data-board') !== only) {
                b.hidden = true;
            }
        });
    }

    function unlock() {
        try {
            sessionStorage.setItem(KEY, '1');
        } catch (e) {}
        body.removeAttribute('data-locked');
        gate.hidden = true;
    }

    var remembered = false;
    try {
        remembered = sessionStorage.getItem(KEY) === '1';
    } catch (e) {}

    if (remembered || (params.get('pass') || '').trim().toUpperCase() === PASS) {
        unlock();
    }

    document.getElementById('gate-form').addEventListener('submit', function (ev) {
        ev.preventDefault();
        var value = document.getElementById('pw').value.trim().toUpperCase();
        if (value === PASS) {
            unlock();
        } else {
            document.getElementById('gate-msg').hidden = false;
        }
    });
})();
