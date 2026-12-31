(function () {
    var pitch = document.querySelector('[data-pitch]');
    if (!pitch) return;

    var root = document.documentElement;
    var slides = Array.prototype.slice.call(pitch.querySelectorAll('[data-slide]'));
    var videos = Array.prototype.slice.call(pitch.querySelectorAll('video'));
    var bar = pitch.querySelector('[data-pitch-bar]');
    var start = pitch.querySelector('[data-pitch-start]');
    var prev = pitch.querySelector('[data-pitch-prev]');
    var next = pitch.querySelector('[data-pitch-next]');
    var count = pitch.querySelector('[data-pitch-count]');
    var current = 0;
    var presenting = false;

    var pauseAll = function (except) {
        videos.forEach(function (video) { if (video !== except) video.pause(); });
    };
    videos.forEach(function (video) {
        video.addEventListener('play', function () { pauseAll(video); });
    });

    var show = function (index) {
        current = Math.max(0, Math.min(slides.length - 1, index));
        pauseAll();
        slides.forEach(function (slide, i) { slide.classList.toggle('is-current', i === current); });
        slides[current].classList.add('is-seen');
        slides[current].scrollTop = 0;
        count.textContent = (current + 1) + ' / ' + slides.length;
        prev.disabled = current === 0;
        next.disabled = current === slides.length - 1;
    };

    var leave = function () {
        if (!presenting) return;
        presenting = false;
        pauseAll();
        root.classList.remove('is-presenting');
        bar.hidden = true;
        if (document.fullscreenElement) document.exitFullscreen();
        slides[current].scrollIntoView();
        start.focus({preventScroll: true});
    };

    var enter = function () {
        presenting = true;
        root.classList.add('is-presenting');
        bar.hidden = false;
        show(0);
        next.focus();
        if (root.requestFullscreen) root.requestFullscreen().catch(function () { return; });
    };

    var toggleFilm = function () {
        var films = slides[current].querySelectorAll('video');
        if (!films.length) return false;
        var playing = Array.prototype.filter.call(films, function (film) { return !film.paused; })[0];
        if (playing) playing.pause(); else films[0].play();
        return true;
    };

    start.hidden = false;
    start.addEventListener('click', enter);
    prev.addEventListener('click', function () { show(current - 1); });
    next.addEventListener('click', function () { show(current + 1); });
    pitch.querySelector('[data-pitch-exit]').addEventListener('click', leave);
    document.addEventListener('fullscreenchange', function () { if (!document.fullscreenElement) leave(); });

    document.addEventListener('keydown', function (event) {
        if (!presenting || event.altKey || event.ctrlKey || event.metaKey) return;
        if (event.key === 'ArrowRight' || event.key === 'PageDown') show(current + 1);
        else if (event.key === 'ArrowLeft' || event.key === 'PageUp') show(current - 1);
        else if (event.key === 'Home') show(0);
        else if (event.key === 'End') show(slides.length - 1);
        else if (event.key === 'Escape') leave();
        else if (event.key === ' ' && !event.target.closest('button, a, video')) { if (!toggleFilm()) return; }
        else if (event.key === 'p' || event.key === 'P') toggleFilm();
        else return;
        event.preventDefault();
    }, true);

    if (!window.IntersectionObserver) {
        slides.forEach(function (slide) { slide.classList.add('is-seen'); });
        return;
    }
    var watcher = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (presenting) return;
            if (entry.isIntersecting) entry.target.classList.add('is-seen');
            else Array.prototype.forEach.call(entry.target.querySelectorAll('video'), function (video) { video.pause(); });
        });
    }, {rootMargin: '-15% 0px'});
    slides.forEach(function (slide) { watcher.observe(slide); });
}());
