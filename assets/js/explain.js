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

    var stored = function (key) { try { return window.localStorage.getItem(key); } catch (e) { return null; } };
    var store = function (key, value) { try { window.localStorage.setItem(key, value); } catch (e) { return; } };

    var lang = params.get('lang') || stored('gg-explain-lang') || 'en';
    if (!ui[lang]) lang = 'en';
    var mode = !calm && params.get('mode') === 'auto' ? 'auto' : 'manual';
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
            if (svg.closest('[data-orientation="vertical"]')) return;
            svg.setAttribute('viewBox', svg.getAttribute(narrow.matches ? 'data-narrow' : 'data-wide'));
        });
    };

    function paint() {
        each(modes, function (button) { button.setAttribute('aria-pressed', String(button.getAttribute('data-mode') === mode)); });
        each(root.querySelectorAll('[data-ui]'), function (el) { el.textContent = word(el.getAttribute('data-ui')); });
        each(root.querySelectorAll('[data-ui-label]'), function (el) { el.setAttribute('aria-label', word(el.getAttribute('data-ui-label'))); });
        each(document.querySelectorAll('[data-explain] [data-lang], [data-explain-story] [data-lang]'), function (el) { el.toggleAttribute('hidden', el.getAttribute('data-lang') !== lang); });
        loops.forEach(function (loop) {
            loop.button.textContent = word(loop.stepping() ? (loop.isStepping() ? 'pause' : 'play') : (loop.held ? 'play' : 'pause'));
            loop.button.hidden = loop.manualOnly;
            loop.prev.disabled = loop.beat === 0;
            loop.prev.setAttribute('aria-label', word('previous'));
            loop.next.setAttribute('aria-label', word('next'));
        });
        picker.value = lang;
    }

    each(modes, function (button) {
        button.addEventListener('click', function () {
            mode = button.getAttribute('data-mode');
            loops.forEach(function (loop) { loop.stop(); loop.waiting = true; loop.run(); });
            paint();
        });
    });
    picker.addEventListener('change', function () {
        lang = ui[picker.value] ? picker.value : 'en';
        store('gg-explain-lang', lang);
        paint();
    });

    var STEP_SECONDS = 3;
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

    var ruralSeller = function (day) {
        return function (tl, get) {
            var prov = get('prov');
            var vill = get('vill');
            var card = get('card');
            var sign = get('sign');
            var dot = get('dot-' + day);

            tl.set(get('still'), {opacity: 0}, 0);
            tl.set(prov, {opacity: 1}, 0);
            tl.set(vill, {opacity: 0}, 0);
            tl.set(card, {opacity: 0}, 0);
            blink(tl, get('seller-eyes'), 1.4);

            tl.set(prov, {opacity: 0}, 2.7);
            tl.set(card, {opacity: 1}, 2.7);
            pop(tl, card, '540 735', 2.7);
            drop(tl, sign, 3.2);
            tl.set(dot, {fill: '#FFFFFF'}, 0);
            tl.set(dot, {fill: '#FFDD19'}, 3.6);

            tl.set(card, {opacity: 0}, 5.4);
            tl.set(vill, {opacity: 1}, 5.4);
            blink(tl, get('villager-eyes'), 7.2);
        };
    };

    var ruralWeek = function (tl, get) {
        var icons = [0, 1, 2].map(function (k) { return get('icon-' + k); });
        var mark = get('mark');

        tl.set(icons, {opacity: 0}, 0);
        tl.set(mark, {opacity: 0}, 0);
        icons.forEach(function (icon, k) { drop(tl, icon, 1.0 + k * 0.3); });
        tl.to(mark, {opacity: 1, duration: 0.6, ease: 'power1.out'}, 4.8);
    };

    var RURAL_SLIDE = 3.5, RURAL_DIM = 0.3, RURAL_STOP = 0.05;
    var RURAL_TAP = {dropY: -235, joinY: 0};
    var RURAL_SCENES = [
        {active: 'top', dusk: true},
        {active: 'bot', dusk: true, farmer: true},
        {active: 'top', dusk: true, farmer: true, topCard: true, topCount: 5},
        {active: 'top', dusk: true, farmer: true, topCard: true, topDay: true, topCount: 5},
        {active: 'bot', farmer: true, topCard: true, topDay: true, topCount: 5, botCard: true, list: true},
        {active: 'bot', farmer: true, topCard: true, topDay: true, topCount: 5, botCard: true, list: true, rowHi: true, tap: 'drop'},
        {active: 'bot', farmer: true, topCard: true, topDay: true, topCount: 5, botCard: true, detail: true, botCount: 5},
        {active: 'bot', farmer: true, topCard: true, topDay: true, topCount: 5, botCard: true, detail: true, botCount: 5, btnHi: true, tap: 'join'},
        {active: 'top', farmer: true, topCard: true, topDay: true, topCount: 6, botCard: true, detail: true, botCount: 6, marker: true},
        {active: 'none', topCard: true, topDay: true, topCount: 6, map: true, marks: true},
        {active: 'none', topCard: true, topDay: true, topCount: 6, map: true, logo: true}
    ];
    var RURAL_BEATS = RURAL_SCENES.map(function (s, k) { return k * RURAL_SLIDE; });
    var RURAL_STOPS = RURAL_BEATS.map(function (at) { return at + RURAL_STOP; });
    var RURAL_LENGTH = RURAL_SCENES.length * RURAL_SLIDE;

    var ruralSplit = function (tl, get) {
        var put = function (target, vars, at) { tl.set(target, Object.assign({immediateRender: false}, vars), at); };
        var split = get('split'), close = get('close'), farmerRoot = get('bot-farmer'), logo = get('logo');
        var story = split.closest('[data-explain-story]');
        var steps = story.querySelector('.explain-steps');
        var dusk = get('top-dusk'), topDim = get('top-dim'), botDim = get('bot-dim');
        var topCard = get('top-card'), topDay = get('top-day');
        var topCounts = [0, 1, 2, 3, 4, 5, 6, 7].map(function (n) { return get('top-count' + n); });
        var botCard = get('bot-card'), botList = get('bot-list'), botRowHi = get('bot-rowhi'), botDay = get('bot-day'), botSign = get('bot-sign'), botFields = get('bot-fields'), botBtn = get('bot-btn'), botBtnHi = get('bot-btnhi');
        var botCounts = [0, 1, 2, 3, 4, 5, 6, 7].map(function (n) { return get('bot-count' + n); });
        var botTap = get('bot-tap'), marker = get('bot-marker'), map = get('map');
        var marks = [0, 1, 2, 3, 4, 5].map(function (k) { return get('full-mark-' + k); });
        var on = function (flag) { return flag ? 1 : 0; };

        put(split, {opacity: 1}, 0);
        put(steps, {opacity: 1}, 0);

        RURAL_SCENES.forEach(function (s, k) {
            var t = RURAL_BEATS[k];
            var dimOf = function (side) { return s.active === 'none' || s.active === side ? 0 : RURAL_DIM; };

            put(dusk, {opacity: on(s.dusk)}, t);
            put(topDim, {opacity: dimOf('top')}, t);
            put(botDim, {opacity: dimOf('bot')}, t);

            put(farmerRoot, {opacity: on(s.farmer)}, t);
            put(topCard, {opacity: on(s.topCard)}, t);
            put(topDay, {opacity: on(s.topDay)}, t);
            topCounts.forEach(function (el, n) { put(el, {opacity: on(s.topCount === n)}, t); });

            put(botCard, {opacity: on(s.botCard)}, t);
            put(botList, {opacity: on(s.list)}, t);
            put(botRowHi, {opacity: on(s.rowHi)}, t);
            put([botDay, botSign, botFields, botBtn], {opacity: on(s.detail)}, t);
            botCounts.forEach(function (el, n) { put(el, {opacity: on(s.botCount === n)}, t); });
            put(botBtnHi, {opacity: on(s.btnHi)}, t);
            put(botTap, {opacity: on(s.tap), x: 0, y: s.tap === 'drop' ? RURAL_TAP.dropY : RURAL_TAP.joinY}, t);
            put(marker, {opacity: on(s.marker)}, t);

            put(close, {opacity: on(s.map)}, t);
            put(map, {opacity: on(s.map)}, t);
            marks.forEach(function (el) { put(el, {opacity: on(s.marks)}, t); });
            put(logo, {opacity: on(s.logo)}, t);
        });
        tl.render(0, true, true);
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

    var ROW_CENTRES = ['540 525', '540 725', '540 925'];
    var HAND = {x: 543.4, y: 568.2, scale: 0.16};
    var resetHer = function (tl, get) {
        tl.set(get('resident').querySelector('.head'), {rotation: 0, y: 0, svgOrigin: '0 96'}, 0);
        tl.set(get('resident-eyes'), {x: 0, y: 0}, 0);
    };
    var phoneState = function (tl, get) {
        var v = {x: HAND.x, y: HAND.y, s: HAND.scale};
        var place = function () { get('phone').setAttribute('transform', 'translate(' + v.x + ' ' + v.y + ') scale(' + v.s + ')'); };
        tl.call(function () { v.x = HAND.x; v.y = HAND.y; v.s = HAND.scale; place(); }, null, 0);
        return {v: v, place: place};
    };
    var pushPhone = function (tl, get, ph, at) {
        tl.to(ph.v, {x: 0, y: 0, s: 1, duration: 0.5, ease: 'power2.inOut', onUpdate: ph.place}, at);
        tl.to(get('her'), {opacity: 0, duration: 0.3, ease: 'power1.in'}, at);
    };
    var pullPhone = function (tl, get, ph, at) {
        tl.to(ph.v, {x: HAND.x, y: HAND.y, s: HAND.scale, duration: 0.5, ease: 'power2.inOut', onUpdate: ph.place}, at);
        tl.to(get('her'), {opacity: 1, duration: 0.3, ease: 'power1.out'}, at + 0.2);
    };
    var lookAt = function (tl, get, eyeX, deg, at, dur) {
        tl.to(get('resident-eyes'), {x: eyeX, duration: dur, ease: 'power2.out'}, at);
        tl.to(get('resident').querySelector('.head'), {rotation: deg, duration: dur, ease: 'power2.inOut', svgOrigin: '0 96'}, at);
    };
    var nod = function (tl, get, at) {
        tl.to(get('resident').querySelector('.head'), {y: 8, duration: 0.2, yoyo: true, repeat: 1, ease: 'sine.inOut'}, at);
    };

    var tellWeek = function (tl, get) {
        var rows = [get('row-0'), get('row-1'), get('row-2')];
        var ring = get('ring');
        resetHer(tl, get);
        var ph = phoneState(tl, get);
        tl.set(get('her'), {opacity: 1}, 0);
        tl.set(rows, {scale: 0}, 0);
        tl.set(ring, {opacity: 0, scale: 1.2, svgOrigin: '540 525'}, 0);
        lookAt(tl, get, -10, -6, 0.4, 0.6);
        blink(tl, get('resident-eyes'), 1.6);
        pushPhone(tl, get, ph, 2.7);
        rows.forEach(function (row, k) { pop(tl, row, ROW_CENTRES[k], 3.2 + k * 0.4); });
        tl.to(ring, {opacity: 1, scale: 1, duration: 0.5, ease: 'power2.out', svgOrigin: '540 525'}, 5.4);
    };

    var tellLast = function (tl, get) {
        var first = get('first');
        var seen = get('seen');
        resetHer(tl, get);
        var ph = phoneState(tl, get);
        tl.set(get('her'), {opacity: 1}, 0);
        tl.set([first, seen], {scale: 0}, 0);
        blink(tl, get('resident-eyes'), 1.2);
        pushPhone(tl, get, ph, 2.7);
        pop(tl, first, '540 720', 3.1);
        pop(tl, seen, '540 850', 4.0);
        pullPhone(tl, get, ph, 5.4);
        lookAt(tl, get, -14, -6, 5.9, 0.5);
        nod(tl, get, 6.8);
    };

    var tellAsk = function (tl, get) {
        var ask = get('ask');
        var count = get('count');
        var thumb = get('thumb');
        var btnAsk = get('btn-ask');
        var btnDone = get('btn-done');
        resetHer(tl, get);
        var ph = phoneState(tl, get);
        tl.set(get('her'), {opacity: 1}, 0);
        tl.set(ask, {scale: 0}, 0);
        tl.set(count, {y: 0}, 0);
        tl.set(thumb, {opacity: 0, x: 0, y: 0}, 0);
        tl.set(btnAsk, {opacity: 1}, 0);
        tl.set(btnDone, {opacity: 0}, 0);
        lookAt(tl, get, 0, 8, 0.4, 0.8);
        pushPhone(tl, get, ph, 2.7);
        pop(tl, ask, '540 720', 3.0);
        tl.set(thumb, {opacity: 1}, 3.4);
        tl.fromTo(thumb, {x: 0, y: 0}, {x: -160, y: -170, duration: 0.5, ease: 'power2.inOut'}, 3.4);
        tl.to(thumb, {scale: 0.85, duration: 0.12, yoyo: true, repeat: 1, ease: 'power1.inOut', svgOrigin: '700 1010'}, 4.0);
        tl.set(thumb, {opacity: 0}, 4.6);
        tl.to(count, {y: -200, duration: 0.6, ease: 'power2.inOut'}, 5.4);
        tl.set(btnAsk, {opacity: 0}, 5.4);
        tl.set(btnDone, {opacity: 1}, 5.4);
    };

    var tellReady = function (tl, get) {
        var win = get('win');
        var arcs = get('arcs');
        var bag = get('bag');
        var walker = get('walker');
        resetHer(tl, get);
        tl.set(get('her'), {opacity: 1}, 0);
        tl.set(win, {opacity: 0}, 0);
        tl.set(arcs, {opacity: 0, x: 0}, 0);
        tl.set(bag, {y: 0}, 0);
        tl.set(walker, {x: 0, opacity: 1}, 0);
        lookAt(tl, get, -14, -4, 0.6, 0.6);
        lookAt(tl, get, 0, 0, 2.2, 0.4);
        tl.set(get('her'), {opacity: 0}, 2.7);
        tl.set(win, {opacity: 1}, 2.7);
        tl.fromTo(arcs, {x: -90, opacity: 0}, {x: 0, opacity: 1, duration: 2.2, ease: 'power1.out'}, 2.7);
        tl.to(arcs, {opacity: 0, duration: 0.4}, 4.9);
        tl.set(win, {opacity: 0}, 5.4);
        tl.set(get('her'), {opacity: 1}, 5.4);
        tl.to(bag, {y: -150, duration: 0.6, ease: 'power2.out'}, 5.4);
        tl.to(walker, {x: 620, duration: 2.6, ease: 'power1.in'}, 5.8);
        tl.to(walker, {opacity: 0, duration: 0.5, ease: 'power1.in'}, 8.2);
    };

    var tellers = {
        story: {tell: tellMetro, kinds: ['fruit', 'cane', 'puja']},
        customers_week: {tell: tellWeek, beats: [0, 2.7, 5.4], length: 9, end: 9},
        customers_last: {tell: tellLast, beats: [0, 2.7, 5.4], length: 9, end: 9},
        customers_ask: {tell: tellAsk, beats: [0, 2.7, 5.4], length: 9, end: 9},
        customers_ready: {tell: tellReady, beats: [0, 2.7, 5.4], length: 9, end: 9},
        camps: {tell: tellCamps, beats: [0, 4, 8.5, 12.5], kinds: ['clothes', 'eye', 'forms']},
        rural_drone: {tell: ruralSplit, beats: RURAL_BEATS, holds: RURAL_STOPS, manualOnly: true, length: RURAL_LENGTH, end: RURAL_LENGTH},
        rural_harvest: {tell: ruralSeller(1), beats: [0], length: 9, end: 9},
        rural_vet: {tell: ruralSeller(2), beats: [0], length: 9, end: 9},
        rural_week: {tell: ruralWeek, beats: [0], length: 6, end: 6}
    };

    var tellStory = function (section) {
        var key = section.getAttribute('data-explain-story');
        var teller = tellers[key];
        if (!teller) return;
        var beats = teller.beats || BEATS;
        var end = teller.end || END;
        var length = teller.length || LENGTH;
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
                    next: section.querySelector('[data-story-next]'), held: false, seen: false, waiting: true, beat: 0, manualOnly: !!teller.manualOnly,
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
        loop.stepping = function () { return loop.manualOnly || mode === 'manual'; };
        var hold = function () {
            if (!loop.stepping()) return;
            loop.waiting = true;
            loop.line.pause();
        };
        loop.line.call(rest, [false], 0);
        beats.forEach(function (at, k) {
            loop.line.call(mark, [k], at);
            loop.line.call(hold, [], teller.holds && teller.holds[k] !== undefined ? teller.holds[k] : (beats[k + 1] || end) - 0.05);
        });
        loop.line.call(rest, [true], end);
        teller.tell(loop.line, get, all);
        loop.line.to({}, {duration: length - loop.line.duration()});
        list.classList.add('is-playing');
        count.hidden = false;
        mark(0);
        loop.run = function () {
            var still = !loop.seen || (loop.stepping() ? loop.waiting : loop.held);
            if (still) loop.line.pause(); else loop.line.play();
            if (loop.holder) loop.holder.hidden = !loop.stepping();
            paint();
        };
        var go = function (k) {
            loop.waiting = false;
            rest(false);
            loop.line.seek(beats[k]);
            mark(k);
            loop.run();
        };
        var stepper = null;
        loop.isStepping = function () { return stepper !== null; };
        loop.stop = function () {
            if (stepper !== null) window.clearInterval(stepper);
            stepper = null;
            paint();
        };
        loop.start = function () {
            if (loop.beat === beats.length - 1) go(0);
            stepper = window.setInterval(function () {
                go(loop.beat + 1);
                if (loop.beat === beats.length - 1) loop.stop();
                paint();
            }, STEP_SECONDS * 1000);
            paint();
        };
        loop.button.addEventListener('click', function () {
            if (!loop.stepping()) { loop.held = !loop.held; loop.run(); return; }
            if (loop.isStepping()) loop.stop(); else loop.start();
        });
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
                if (!loop.seen) loop.stop();
                loop.run();
            }, {threshold: 0.35}).observe(section.querySelector('.explain-stage'));
        } else {
            loop.seen = true;
            loop.run();
        }
    };

    if (!calm) each(document.querySelectorAll('[data-explain-story]'), tellStory);

    document.addEventListener('keydown', function (event) {
        if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
        var active = loops.filter(function (item) { return item.seen; })[0];
        if (!active) return;
        event.preventDefault();
        (event.key === 'ArrowLeft' ? active.prev : active.next).click();
    });

    narrow.addEventListener('change', crop);
    crop();
    root.classList.add('explain-ready');
    each(root.querySelectorAll('[data-explain-controls]'), function (el) { el.hidden = false; });
    paint();
})();
