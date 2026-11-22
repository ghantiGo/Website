(function () {
    var root = document.querySelector('[data-explain]');
    if (!root || !window.gsap) return;

    var gsap = window.gsap;
    var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };
    var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var narrow = window.matchMedia('(max-width: 700px)');
    var params = new URLSearchParams(window.location.search);
    var ui = JSON.parse(root.querySelector('[data-explain-ui]').textContent);

    var picker = root.querySelector('[data-explain-lang]');
    var modes = root.querySelectorAll('[data-mode]');
    var frames = root.querySelectorAll('[data-frame]');

    var stored = function (key) { try { return window.localStorage.getItem(key); } catch (e) { return null; } };
    var store = function (key, value) { try { window.localStorage.setItem(key, value); } catch (e) { return; } };

    var lang = params.get('lang') || stored('gg-explain-lang') || 'en';
    if (!ui[lang]) lang = 'en';
    var mode = params.get('mode') === 'manual' || calm ? 'manual' : 'auto';
    var frame = (params.get('frame') || stored('gg-explain-frame')) === 'vertical' ? 'vertical' : 'horizontal';
    var loops = [];

    var word = function (key) { return ui[lang][key] || ui.en[key]; };

    var origin = function (el) { return el.getAttribute('data-pivot'); };
    var blink = function (tl, eyes, at) {
        tl.to(eyes, {scaleY: 0.1, duration: 0.08, svgOrigin: origin(eyes)}, at)
          .to(eyes, {scaleY: 1, duration: 0.12, svgOrigin: origin(eyes)}, at + 0.08);
    };
    var swing = function (tl, arm, from, to, at) {
        tl.fromTo(arm, {rotation: from, svgOrigin: origin(arm)}, {rotation: to, duration: 0.7, ease: 'back.out(1.6)', svgOrigin: origin(arm)}, at);
    };

    var crop = function () {
        each(document.querySelectorAll('[data-explain] .explain-svg, [data-explain-story] .explain-svg'), function (svg) {
            svg.setAttribute('viewBox', svg.getAttribute(narrow.matches || frame === 'vertical' ? 'data-narrow' : 'data-wide'));
        });
    };

    var reframe = function () {
        document.documentElement.classList.toggle('explain-vertical', frame === 'vertical');
        crop();
    };

    function paint() {
        each(modes, function (button) { button.setAttribute('aria-pressed', String(button.getAttribute('data-mode') === mode)); });
        each(frames, function (button) { button.setAttribute('aria-pressed', String(button.getAttribute('data-frame') === frame)); });
        each(root.querySelectorAll('[data-ui]'), function (el) { el.textContent = word(el.getAttribute('data-ui')); });
        each(root.querySelectorAll('[data-ui-label]'), function (el) { el.setAttribute('aria-label', word(el.getAttribute('data-ui-label'))); });
        each(document.querySelectorAll('[data-explain] [data-lang], [data-explain-story] [data-lang]'), function (el) { el.hidden = el.getAttribute('data-lang') !== lang; });
        loops.forEach(function (loop) {
            loop.button.textContent = word(loop.held ? 'play' : 'pause');
            loop.button.hidden = mode !== 'auto';
            loop.prev.hidden = mode !== 'manual';
            loop.next.hidden = mode !== 'manual';
            loop.prev.disabled = loop.beat === 0;
            loop.prev.setAttribute('aria-label', word('previous'));
            loop.next.setAttribute('aria-label', word('next'));
        });
        picker.value = lang;
    }

    each(modes, function (button) {
        button.addEventListener('click', function () {
            mode = button.getAttribute('data-mode');
            loops.forEach(function (loop) { loop.waiting = false; loop.run(); });
            paint();
        });
    });
    each(frames, function (button) {
        button.addEventListener('click', function () {
            frame = button.getAttribute('data-frame');
            store('gg-explain-frame', frame);
            reframe();
            paint();
        });
    });
    picker.addEventListener('change', function () {
        lang = ui[picker.value] ? picker.value : 'en';
        store('gg-explain-lang', lang);
        paint();
    });

    var BEATS = [0, 4.6, 8.6, 12.8];
    var END = 16.5;
    var LENGTH = 18;

    var pop = function (tl, el, centre, at) {
        tl.fromTo(el, {scale: 0, svgOrigin: centre}, {scale: 1, duration: 0.6, ease: 'back.out(2.2)', svgOrigin: centre}, at);
    };
    var burst = function (tl, rings, centre, at, gap) {
        each(rings, function (ring, i) {
            tl.to(ring, {keyframes: [
                {opacity: 0.75, scale: 1, svgOrigin: centre, duration: 0.01},
                {opacity: 0, scale: 2, svgOrigin: centre, duration: 0.9, ease: 'power1.out'}
            ]}, at + i * gap);
        });
    };
    var drop = function (tl, pin, at) {
        var y = gsap.getProperty(pin, 'y');
        tl.fromTo(pin, {y: y - 150, opacity: 0}, {y: y, opacity: 1, duration: 0.45, ease: 'power2.in'}, at);
        tl.fromTo(pin, {scaleX: 1, scaleY: 1, transformOrigin: '50% 100%'}, {scaleX: 1.25, scaleY: 0.72, duration: 0.08, ease: 'power1.out', transformOrigin: '50% 100%'}, at + 0.45)
          .to(pin, {scaleX: 1, scaleY: 1, duration: 0.5, ease: 'elastic.out(1, 0.35)', transformOrigin: '50% 100%'}, at + 0.53);
    };
    var discsOf = function (get) { return [get('disc-photo'), get('disc-voice'), get('disc-timetable')]; };
    var CENTRES = ['570 150', '690 150', '810 150'];

    var ready = function (tl, get, who) {
        tl.set(get(who + '-arm-r'), {rotation: 0, svgOrigin: origin(get(who + '-arm-r'))}, 0);
        tl.set(get('screen'), {fill: '#D3D3D3'}, 0);
        tl.set(get('card'), {opacity: 0}, 0);
        tl.set(get(who + '-eyes'), {x: 0, y: 0}, 0);
    };
    var showStock = function (tl, get, all, ripples) {
        var discs = discsOf(get);
        tl.set(discs, {opacity: 0}, 0);
        tl.set(discs[0], {opacity: 1}, 0.4);
        pop(tl, discs[0], CENTRES[0], 0.4);
        tl.to(discs[0], {scale: 0.88, duration: 0.06, yoyo: true, repeat: 1, svgOrigin: CENTRES[0]}, 1.2);
        tl.to(get('flash'), {keyframes: [{opacity: 0.95, duration: 0.05}, {opacity: 0, duration: 0.45, ease: 'power2.out'}]}, 1.26);
        burst(tl, [get('flash-ring')], CENTRES[0], 1.26, 0);
        tl.set(discs[1], {opacity: 1}, 2.3);
        pop(tl, discs[1], CENTRES[1], 2.3);
        tl.to(get('seller-mouth'), {scaleY: 1.35, duration: 0.14, yoyo: true, repeat: 7, ease: 'sine.inOut', svgOrigin: origin(get('seller-mouth'))}, 3);
        burst(tl, all(ripples), CENTRES[1], 3, 0.25);
        blink(tl, get('seller-eyes'), 4.3);
    };
    var payoff = function (tl, get, o) {
        var disc = discsOf(get)[2];
        var arm = get(o.who + '-arm-r');
        tl.set(get('street'), {opacity: 1}, 0);
        tl.set(get('home'), {opacity: 0}, 0);
        tl.set(disc, {opacity: 1}, 11.6);
        pop(tl, disc, CENTRES[2], 11.6);
        tl.to(disc, {scaleX: 0, duration: 0.16, ease: 'power2.in', svgOrigin: CENTRES[2]}, 12.2)
          .to(disc, {scaleX: 1, duration: 0.3, ease: 'power2.out', svgOrigin: CENTRES[2]}, 12.36);
        tl.to(get('street'), {opacity: 0, duration: 0.4, ease: 'power1.inOut'}, 12.8);
        tl.to(get('home'), {opacity: 1, duration: 0.4, ease: 'power1.inOut'}, 12.8);
        tl.to(arm, {rotation: -14, duration: 0.6, ease: 'back.out(1.6)', svgOrigin: origin(arm)}, 13.3);
        tl.set(get('screen'), {fill: '#FFDD19'}, 13.9);
        tl.set(get('card'), {opacity: 1}, 13.9);
        pop(tl, get('card'), o.card, 13.9);
        tl.to(get(o.who + '-eyes'), {x: o.look[0], y: o.look[1], duration: 0.3, ease: 'power2.out'}, 14.8);
    };

    var tellMetro = function (tl, get, all) {
        var route = get('route');
        var corners = route.points;
        var length = route.getTotalLength();
        var pins = [get('pin-1'), get('pin-2'), get('pin-3')];
        var dot = get('dot');
        var legs = [1, 2].map(function (k) {
            return {x: corners[k].x - corners[0].x, y: corners[k].y - corners[0].y,
                    length: Math.hypot(corners[k].x - corners[k - 1].x, corners[k].y - corners[k - 1].y)};
        });
        var travel = 2;
        var halt = 0.5;
        var stop = function (point, at) {
            var ring = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
            var o = point.x + ' ' + point.y;
            ring.setAttribute('cx', point.x);
            ring.setAttribute('cy', point.y);
            ring.setAttribute('r', 18);
            ring.setAttribute('fill', 'none');
            ring.setAttribute('stroke', '#333333');
            ring.setAttribute('stroke-width', 4);
            ring.setAttribute('opacity', 0);
            dot.parentNode.appendChild(ring);
            tl.fromTo(ring, {opacity: 0.8, scale: 1, svgOrigin: o}, {opacity: 0, scale: 2.4, duration: 0.8, ease: 'power1.out', svgOrigin: o}, at);
        };
        var firstLeg = travel * legs[0].length / (legs[0].length + legs[1].length);

        tl.set(pins, {opacity: 0}, 0);
        tl.set(route, {strokeDasharray: length, strokeDashoffset: length, opacity: 0}, 0);
        tl.set(dot, {x: 0, y: 0, opacity: 0}, 0);
        ready(tl, get, 'resident');
        showStock(tl, get, all, '.story-ripple');

        pins.forEach(function (pin, k) { drop(tl, pin, 4.9 + k * 0.6); });
        tl.set(route, {opacity: 1}, 7.1);
        tl.to(route, {strokeDashoffset: 0, duration: 1.1, ease: 'power1.inOut'}, 7.1);
        blink(tl, get('seller-eyes'), 8.3);

        tl.fromTo(dot, {scale: 0, opacity: 1, svgOrigin: '362 150'}, {scale: 1, duration: 0.4, ease: 'back.out(2.5)', svgOrigin: '362 150'}, 8.9);
        tl.to(dot, {x: legs[0].x, y: legs[0].y, duration: firstLeg, ease: 'sine.inOut'}, 9.4);
        tl.to(dot, {x: legs[1].x, y: legs[1].y, duration: travel - firstLeg, ease: 'sine.inOut'}, 9.4 + firstLeg + halt);
        stop(corners[0], 8.9);
        stop(corners[1], 9.4 + firstLeg);
        stop(corners[2], 9.4 + firstLeg + halt + travel - firstLeg);
        blink(tl, get('seller-eyes'), 12.5);

        payoff(tl, get, {who: 'resident', card: '1018 150', look: [-14, -6]});
    };

    var tellRural = function (tl, get, all) {
        var towns = [1, 2, 3, 4, 5, 6, 7].map(function (k) { return get('town-' + k); });
        var dot = get('dot');

        tl.set(towns, {opacity: 0}, 0);
        tl.set(dot, {x: 0, y: 0, opacity: 0}, 0);
        ready(tl, get, 'villager');
        showStock(tl, get, all, '.rural-ripple');

        towns.forEach(function (town, k) { drop(tl, town, 4.9 + k * 0.38); });
        blink(tl, get('seller-eyes'), 8.3);

        tl.fromTo(dot, {scale: 0, opacity: 1, svgOrigin: '360 123'}, {scale: 1, duration: 0.4, ease: 'back.out(2.5)', svgOrigin: '360 123'}, 8.9);
        tl.to(dot, {keyframes: [
            {x: 30, y: 20, duration: 0.35, ease: 'power1.out'},
            {x: 0, y: 40, duration: 0.35, ease: 'power1.in'}
        ]}, 9.9);
        tl.to(get('day-2'), {scale: 1.06, duration: 0.18, yoyo: true, repeat: 1, svgOrigin: '404 163'}, 10.6);
        blink(tl, get('seller-eyes'), 12.5);

        payoff(tl, get, {who: 'villager', card: '1090 150', look: [14, -8]});
    };

    var lift = function (tl, get, who, at) {
        swing(tl, get(who + '-arm-r'), 40, -10, at);
        tl.set(get(who + '-screen'), {fill: '#FFDD19'}, at + 0.6);
    };
    var lower = function (tl, get, who) {
        var arm = get(who + '-arm-r');
        tl.set(arm, {rotation: 40, svgOrigin: origin(arm)}, 0);
        tl.set(get(who + '-screen'), {fill: '#D3D3D3'}, 0);
        tl.set(get(who + '-eyes'), {x: 0, y: 0}, 0);
    };

    var tellCamps = function (tl, get) {
        var poster = get('disc-poster');
        var calendar = get('disc-calendar');
        var card = get('card');
        var reach = get('elder-arm-l');
        tl.set(get('street'), {opacity: 1}, 0);
        tl.set(get('home'), {opacity: 0}, 0);
        tl.set([poster, calendar, get('venue'), get('table'), get('mark'), get('item'), card], {opacity: 0}, 0);
        tl.set(get('cal-front'), {display: 'inline'}, 0);
        tl.set(get('cal-back'), {display: 'none'}, 0);
        tl.set(reach, {rotation: 0, svgOrigin: origin(reach)}, 0);
        lower(tl, get, 'organiser');
        lower(tl, get, 'elder');

        tl.set(poster, {opacity: 1}, 0.5);
        pop(tl, poster, '880 300', 0.5);
        lift(tl, get, 'organiser', 1.3);
        tl.to(poster, {scale: 0.9, duration: 0.12, yoyo: true, repeat: 1, svgOrigin: '880 300'}, 2.6);
        blink(tl, get('organiser-eyes'), 3.2);

        tl.set(calendar, {opacity: 1}, 4.3);
        pop(tl, calendar, '1140 300', 4.3);
        tl.to(calendar, {scaleX: 0, duration: 0.16, ease: 'power2.in', svgOrigin: '1140 300'}, 5.2);
        tl.set(get('cal-front'), {display: 'none'}, 5.36);
        tl.set(get('cal-back'), {display: 'inline'}, 5.36);
        tl.to(calendar, {scaleX: 1, duration: 0.3, ease: 'power2.out', svgOrigin: '1140 300'}, 5.36);
        tl.to(get('cal-day'), {scale: 1.3, duration: 0.2, yoyo: true, repeat: 1, svgOrigin: '1144 304'}, 5.9);
        tl.set(get('venue'), {opacity: 1}, 6.4);
        drop(tl, get('venue'), 6.4);
        tl.set(get('table'), {opacity: 1}, 7.2);
        pop(tl, get('table'), '1400 905', 7.2);
        var sun = get('sun');
        var shadow = get('shadow');
        tl.set([sun, shadow], {opacity: 0}, 0);
        tl.set(sun, {rotation: 0, opacity: 1, svgOrigin: '1400 905'}, 6.6);
        tl.to(sun, {rotation: 180, duration: 2, ease: 'none', svgOrigin: '1400 905'}, 6.6);
        tl.set(shadow, {opacity: 0.18, x: 90}, 6.6);
        tl.to(shadow, {x: -90, duration: 2, ease: 'none'}, 6.6);
        blink(tl, get('organiser-eyes'), 8);

        tl.to(get('street'), {opacity: 0, duration: 0.4, ease: 'power1.inOut'}, 8.5);
        tl.to(get('home'), {opacity: 1, duration: 0.4, ease: 'power1.inOut'}, 8.5);
        lift(tl, get, 'elder', 9.1);
        tl.set(card, {opacity: 1}, 9.8);
        pop(tl, card, '1005 539', 9.8);
        tl.to(get('elder-eyes'), {x: 14, y: -8, duration: 0.3, ease: 'power2.out'}, 10.6);
        blink(tl, get('elder-eyes'), 11.6);

        swing(tl, reach, 0, 115, 12.8);
        tl.set(get('mark'), {opacity: 1}, 13.5);
        pop(tl, get('mark'), '572 474', 13.5);
        tl.to(reach, {rotation: 0, duration: 0.6, ease: 'power2.inOut', svgOrigin: origin(reach)}, 14.2);
        tl.set(get('item'), {opacity: 1}, 14.8);
        drop(tl, get('item'), 14.8);
        blink(tl, get('elder-eyes'), 15.7);
    };

    var tellCustomers = function (tl, get, all) {
        var head = all('#customers-resident > .head')[0];
        var busyHead = get('busy-head');
        var busyHand = get('busy-hand');
        var eyes = get('resident-eyes');
        var arm = get('resident-arm-r');
        var sky = get('sky');
        var pane = get('panel-screen');
        var week = get('week');
        var last = get('last');
        var ask = get('ask');
        var ready = get('ready');
        var item = get('item-rise');
        var icons = [get('icon-0'), get('icon-1'), get('icon-2')];
        var days = [get('day-0'), get('day-1'), get('day-2')];
        var tilt = function (deg, at, dur) {
            tl.to([head, busyHead], {rotation: deg, duration: dur, ease: 'power2.inOut', svgOrigin: '0 96'}, at);
        };
        var look = function (x, at, dur) { tl.to(eyes, {x: x, duration: dur, ease: 'power2.out'}, at); };

        tl.set([head, busyHead], {rotation: 0, y: 0, svgOrigin: '0 96'}, 0);
        tl.set(eyes, {x: 0, y: 0}, 0);
        tl.set(sky, {fill: '#FFF8E7'}, 0);
        tl.set([busyHead, busyHand], {opacity: 0}, 0);
        tl.set(item, {y: 520}, 0);
        tl.set([week, last, ask, ready], {opacity: 0}, 0);
        tl.set(icons, {opacity: 0}, 0);
        tl.set(days, {fill: '#FFFFFF'}, 0);
        tl.set(pane, {fill: '#D3D3D3'}, 0);
        tl.set(get('count-3'), {y: 0}, 0);
        tl.set(get('count-4'), {y: 200}, 0);
        lower(tl, get, 'resident');

        lift(tl, get, 'resident', 0.6);
        tl.set(pane, {fill: '#FFDD19'}, 1.2);
        tl.set(week, {opacity: 1}, 1.2);
        icons.forEach(function (icon, k) {
            var at = 1.8 + k * 0.3;
            drop(tl, icon, at);
            tl.set(days[k], {fill: '#333333'}, at + 0.45);
        });

        tl.to(sky, {fill: '#FFDD19', duration: 0.6, ease: 'power1.inOut'}, 4.5);
        tl.to([busyHead, busyHand], {opacity: 1, duration: 0.5, ease: 'power1.out'}, 5.1);
        tl.set(week, {opacity: 0}, 5.6);
        tl.set(last, {opacity: 1}, 5.6);
        pop(tl, get('last-icon'), '240 235', 5.6);
        pop(tl, get('signpost'), '240 520', 5.8);
        pop(tl, get('clock'), '240 730', 6);

        tilt(-8, 6.2, 0.9);
        look(-14, 6.2, 0.9);
        tl.to([head, busyHead], {y: 8, duration: 0.2, yoyo: true, repeat: 1, ease: 'sine.inOut'}, 7.2);

        tl.set(last, {opacity: 0}, 8.5);
        tl.to(ask, {opacity: 1, duration: 0.6, ease: 'power1.inOut'}, 8.5);
        tl.to(arm, {rotation: -18, duration: 0.14, yoyo: true, repeat: 1, ease: 'power1.inOut', svgOrigin: origin(arm)}, 9.1);
        tl.to(get('count-3'), {y: -200, duration: 0.6, ease: 'power2.inOut'}, 9.1);
        tl.to(get('count-4'), {y: 0, duration: 0.6, ease: 'power2.inOut'}, 9.1);

        tl.to(arm, {rotation: 10, duration: 0.6, ease: 'power2.inOut', svgOrigin: origin(arm)}, 11);
        tl.to(sky, {fill: '#E9A23B', duration: 0.6, ease: 'power1.inOut'}, 12.5);
        tl.to([busyHead, busyHand], {opacity: 0, duration: 0.6, ease: 'power1.in'}, 13.1);
        tl.to(item, {y: 0, duration: 0.8, ease: 'power2.out'}, 13.7);

        tl.set(ask, {opacity: 0}, 14.5);
        tl.to(ready, {opacity: 1, duration: 0.6, ease: 'power1.inOut'}, 14.5);
        tilt(10, 15.1, 0.6);
        look(14, 15.1, 0.6);
    };

    var tellers = {
        story: {tell: tellMetro, kinds: ['fruit', 'cane', 'puja']},
        customers: {tell: tellCustomers, beats: [0, 4.5, 8.5, 12.5], kinds: ['l1', 'l2', 'l3']},
        camps: {tell: tellCamps, beats: [0, 4, 8.5, 12.5], kinds: ['clothes', 'eye', 'forms']},
        rural: {tell: tellRural}
    };

    var tellStory = function (section) {
        var key = section.getAttribute('data-explain-story');
        var teller = tellers[key];
        if (!teller) return;
        var beats = teller.beats || BEATS;
        var kinds = teller.kinds || [];
        var svg = section.querySelector('svg');
        var get = function (id) { return svg.querySelector('#' + key + '-' + id); };
        var all = function (selector) { return svg.querySelectorAll(selector); };
        var steps = section.querySelectorAll('[data-step]');
        var list = section.querySelector('.explain-steps');
        var count = section.querySelector('[data-story-count]');
        var turn = 0;
        var dotList = [];
        var holder = null;
        if (kinds.length) {
            holder = document.createElement('p');
            holder.className = 'explain-kinds';
            holder.setAttribute('aria-hidden', 'true');
            kinds.forEach(function () { var d = document.createElement('span'); holder.appendChild(d); dotList.push(d); });
        }
        var show = function () {
            kinds.forEach(function (kind, i) {
                each(svg.querySelectorAll('.' + key + '-k-' + kind), function (el) {
                    if (i === turn) el.removeAttribute('display'); else el.setAttribute('display', 'none');
                });
            });
            dotList.forEach(function (d, i) { d.classList.toggle('is-on', i === turn); });
        };
        var shift = function (step) {
            if (!kinds.length) return;
            turn = (turn + kinds.length + step) % kinds.length;
            show();
        };
        var loop = {button: section.querySelector('[data-story-play]'), prev: section.querySelector('[data-story-prev]'),
                    next: section.querySelector('[data-story-next]'), held: false, seen: false, waiting: false, beat: 0,
                    line: gsap.timeline({paused: true, repeat: -1, onRepeat: function () { shift(1); }})};
        loop.holder = holder;
        if (holder) { loop.button.parentNode.appendChild(holder); show(); }
        var rest = function (on) { list.classList.toggle('is-resting', on); };
        var mark = function (k) {
            loop.beat = k;
            each(steps, function (item, i) { item.classList.toggle('is-active', i === k); });
            count.textContent = (k + 1) + ' / ' + steps.length;
            paint();
        };
        var hold = function () {
            if (mode !== 'manual') return;
            loop.waiting = true;
            loop.line.pause();
        };
        loop.line.call(rest, [false], 0);
        beats.forEach(function (at, k) {
            loop.line.call(mark, [k], at);
            loop.line.call(hold, [], (beats[k + 1] || END) - 0.05);
        });
        loop.line.call(rest, [true], END);
        teller.tell(loop.line, get, all);
        loop.line.to({}, {duration: LENGTH - loop.line.duration()});
        list.classList.add('is-playing');
        count.hidden = false;
        mark(0);
        loop.run = function () {
            var still = !loop.seen || (mode === 'manual' ? loop.waiting : loop.held);
            if (still) loop.line.pause(); else loop.line.play();
            if (loop.holder) loop.holder.hidden = mode !== 'manual';
            paint();
        };
        var go = function (k) {
            loop.waiting = false;
            rest(false);
            loop.line.seek(beats[k]);
            mark(k);
            loop.run();
        };
        loop.button.addEventListener('click', function () { loop.held = !loop.held; loop.run(); });
        loop.prev.addEventListener('click', function () {
            if (loop.beat > 0 || !kinds.length) { go(Math.max(loop.beat - 1, 0)); return; }
            shift(-1);
            go(beats.length - 1);
        });
        loop.next.addEventListener('click', function () {
            if (loop.beat < beats.length - 1 || !kinds.length) { go((loop.beat + 1) % beats.length); return; }
            shift(1);
            go(0);
        });
        loops.push(loop);
        if (window.IntersectionObserver) {
            new window.IntersectionObserver(function (entries) {
                loop.seen = entries[0].isIntersecting;
                loop.run();
            }, {threshold: 0.35}).observe(section.querySelector('.explain-stage'));
        } else {
            loop.seen = true;
            loop.run();
        }
    };

    if (!calm) each(document.querySelectorAll('[data-explain-story]'), tellStory);

    document.addEventListener('keydown', function (event) {
        if (mode !== 'manual' || (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight')) return;
        var active = loops.filter(function (item) { return item.seen; })[0];
        if (!active) return;
        event.preventDefault();
        (event.key === 'ArrowLeft' ? active.prev : active.next).click();
    });

    narrow.addEventListener('change', crop);
    reframe();
    root.classList.add('explain-ready');
    each(root.querySelectorAll('[data-explain-controls]'), function (el) { el.hidden = false; });
    paint();
})();
