#!/usr/bin/env python3
"""Writes index.html, 404.html, robots.txt, sitemap.xml and CNAME. Text: his own, from anarchygames.org/delirium-trigger
(2026-12-30). Nothing here says "wishlist on Steam" until the store page is public.   python3 build.py"""
import html
e = lambda s: html.escape(s, quote=True)
URL = "https://deliriumtrigger.com/"
OLD = "https://anarchygames.org"
DESC = "Delirium Trigger: A Gun Game. 2v2, one life a round, for the entertainment of rich people on flying yachts. In development for PC."
SHOTS = ["First-person view in a sky garden: a horned insect fighter in blue and gold armour has just been shot, with the word Wow over his head.",
 "First-person view in a night market: the player fires at a fighter in a pink jacket outside a hotel.",
 "First-person view on a concrete stairwell: Akane, horned and in red, fights beside the player against a spiked blue brute.",
 "First-person view in a red-lit engine corridor: a fighter in a long white coat has just been shot.",
 "First-person view under an overgrown overpass: tracers cross the screen as a red-lit fighter shoots back.",
 "First-person view on a wet market street under paper lanterns: a fighter in a wide hat drops to one knee.",
 "First-person view in a green lounge with a stained glass ceiling and a chandelier."]
POSTERS = ["A hooded figure in a gas mask holds a finger to the mask, seen through a gap in a door under a security camera.",
 "A figure with a television for a head sits on a radio tower above a city in the clouds, a ringed planet behind.",
 "A red-haired woman in a peaked cap and spiked armour drives a huge gauntlet into wet pavement.",
 "A woman with moth wings lounges on a throne under an eclipse, an arena behind her.",
 "A horned woman in a black and gold robe strides down a rain-soaked walkway with a fan, a camera breaking apart overhead.",
 "A diver in a brass helmet wades through a flooded broadcast station, lamp blazing.",
 "A wolf in goggles leans a motorcycle through an arena turn, sparks flying."]
TRICKS = [("Transporter Drop", "They step on it, and now they're somewhere else on the map."), ("Transporter A+B", "Two pads. Go in one, come out the other. Works for the people chasing you, too."),
 ("Tether Mine", "Ties them to the floor with a springy line. They can run. They'll be back."), ("Zero-Point", "Freezes them where they are. You can't hurt them either, so use the time to get behind them."),
 ("Laser Mine", "Walk through the beam and you can't see."), ("EMP Trap", "Their guns and grenades quit working."),
 ("Beeper", "Beeps in your ear when somebody's close. Beeps faster when they're closer."), ("Proximity Mine", "It's a mine.")]
FIGHTERS = [("Hauler", "Came here to build a city. Didn't have his ID on him, so now he fights in it."), ("Brine", "Worked in the mailroom. Turned down an executive. Now she's a gladiator with a penthouse and a lot of fans."),
 ("D-C", "A war pilot who got blown up and was fine with it. His people put him in a robot anyway."), ("Botenks", "Grew up on a planet called Poison. Thinks this place is an upgrade."),
 ("Stanley", "An emperor's son who went out to find his fortune. Slavers found him first."), ("Brother Tane", "A monk who always tells the truth, even when his team would really rather he didn't."),
 ("Grubb", "Fighting off his bar tab and his gambling debts."), ("Idol-7", "They promised she'd be a star. She did end up on TV.")]
IN_IT = ["2v2 rounds, one life each, first team to six", "5v5 team deathmatch, first to 100, if 2v2 is too quiet for you", "Gold Rush: fill your mine cart before they fill theirs. Shooting their miners helps",
 "Ranked mode, so you can see how you stack up", "Host your own matches, locally or online", "Bots that climb, miss their shots and forget where you went", "43 guns and 59 gun skins",
 "Six arenas: Ammertad Commons, Proctaevan Sky Garden, Slovvtown, Pilgrim 3, Zergumott Cruises and Meteor Core", "A full soundtrack, Chrome Addled Brain by Minerva"]
# His roadmap (2026-12-30: "Kill streaks, career mode with videos"). Add a line to PLANNED for each new thing.
PLANNED = ["Kill streaks", "Career mode, with videos", "Character facial expressions"]
# From his Kickstarter page (story + rewards). No prices, dates or merch here until it is launched.
FUNDED = ["Cutscenes that tell the story", "Characters redone by artists", "New art", "New sound effects", "1 of 1 gun skins for backers", "Backers in the credits"]
MILESTONES = ["Steam page", "Kickstarter", "Release in 2027"]
LOGS = [("2026-12-27", "Delirium Trigger Devlog 13: Four Cuts of a Teaser", "2026/12/delirium-trigger-devlog-13-four-cuts-of-a-teaser"), ("2026-12-27", "Delirium Trigger Devlog 12: Light Through the Hole in the Roof", "2026/12/delirium-trigger-devlog-12-light-through-the-hole-in-the-roof"),
 ("2026-12-27", "Delirium Trigger Devlog 11: Walk Every Map and Tell Me What's Wrong", "2026/12/delirium-trigger-devlog-11-walk-every-map-and-tell-me-whats-wrong"), ("2026-11-13", "Gunkhana Devlog 10: The Game Is a Tape", "2026/11/gunkhana-devlog-10-the-game-is-a-tape"),
 ("2026-11-06", "Gunkhana Devlog 09: Something's Off and I Can't Name It", "2026/11/gunkhana-devlog-09-somethings-off-and-i-cant-name-it")]
dl = lambda L: '<dl class="list">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in L) + "</dl>"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Delirium Trigger: A Gun Game</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#04282e">
<link rel="canonical" href="{URL}">
<link rel="icon" href="/img/icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="Delirium Trigger: A Gun Game">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/saira-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
</head>
'''
body = f'''<body>
<header><div class="wrap">
<a href="#top"><img src="/img/logo-line.webp" alt="Delirium Trigger" width="640" height="74"></a>
<nav><a href="#trailer">Trailer</a><a href="#game">The game</a><a href="#world">The world</a><a href="#fighters">Fighters</a><a href="#roadmap">Roadmap</a><a href="#soundtrack">Soundtrack</a><a href="#devlogs">Devlogs</a></nav>
<a class="btn" href="#updates"><span>Sign up</span></a>
</div></header>
<main id="top">
<section class="hero">
<picture><source media="(max-width:760px)" srcset="/img/key-m.webp"><img src="/img/key.webp" alt="The fighters of Delirium Trigger over a packed arena at dusk, a ringed planet behind them." width="2172" height="724" fetchpriority="high"></picture>
<div class="on">
<h1><img src="/img/logo.webp" alt="Delirium Trigger" width="900" height="288"></h1>
<p class="tag">A Gun Game</p>
<p class="state">In development for PC</p>
<div class="acts"><a class="btn" href="#updates"><span>Tell me when it's out</span></a><a class="btn quiet" href="#trailer"><span>Watch the trailer</span></a></div>
</div>
</section>
<section class="pitch" id="trailer"><div class="wrap">
<div>
<p class="big">It's you and a teammate against two other people, for the entertainment of rich people on flying yachts. One life a round. Your health doesn't come back.</p>
<dl class="facts"><div><dt>Release</dt><dd>2027</dd></div><div><dt>Platform</dt><dd>PC</dd></div><div><dt>Players</dt><dd>2v2, 5v5, offline with bots</dd></div><div><dt>Audience</dt><dd>18 and up</dd></div></dl>
</div>
<button class="film" type="button" id="film" aria-label="Play the teaser trailer"><img src="/img/trailer.webp" alt="" width="1280" height="720"><b></b></button>
</div></section>
<div class="stripes"></div>
<section class="play" id="game"><div class="wrap">
<div class="two">
<div class="text"><h2>About this game</h2>
<p>You get one life a round and a minute to use it. If both teams are still standing after that, a flag shows up in the middle and somebody has to go get it. First team to six wins.</p>
<p>Standing still gets you shot, so don't. Slide, climb up the walls, run along them, jump off them. If you can get up there, you can fight up there.</p>
<p>My brothers and I used to play a 2v2 mode in another shooter, until it got pulled. One of them asked if we could just make our own. So here we are.</p></div>
<div class="text"><h2>Dance on them</h2>
<p>Play long enough and you unlock stunts. Kill somebody and you can dance on them. Their screen cuts to you doing it, with your name on it.</p>
<p>The catch is you can't stop once you start, and your gun's put away. If their teammate walks in halfway through, that's on you.</p></div>
</div>
<div class="shots">{"".join(f'<a href="/img/shot-{i}.webp"><img src="/img/shot-{i}{"" if i < 3 else "-s"}.webp" alt="{e(a)}" width="1920" height="1080" loading="lazy"></a>' for i, a in enumerate(SHOTS, 1))}</div>
</div></section>
<section class="tricks"><div class="wrap"><h2>Dirty tricks</h2>
<p style="margin-top:18px">Everybody gets a grenade, a flashbang and one gadget. There are eight of those.</p>
{dl(TRICKS)}</div></section>
<section class="world" id="world"><div class="wrap">
<img src="/img/poster-2.webp" alt="{e(POSTERS[1])}" width="800" height="1000" loading="lazy">
<div class="text"><h2>The world</h2>
<p>There's a planet with hundreds of cities on it. Every city is run by a corporation, and every city is built around a coliseum. The rich live on islands up in the sky. The other 99 percent are slaves down on the ground, and they're made to fight because the people upstairs like to watch. It's all broadcast across the galaxy.</p>
<p>Every fighter gets a gravity device put in their back. That's how you can run on walls. It's not a gift, it just makes for a better show.</p>
<p>Win and you get paid in credits, which are good for food, clothes and armor and nothing else. There are two ways out. Win enough to buy your freedom, or die.</p>
<p>It's about corruption, revolt and freedom.</p></div>
</div></section>
<section id="fighters"><div class="wrap"><h2>The fighters</h2>
<p style="margin-top:18px">There are 25 of them. Some were born into it. Some got bought, conned or captured. A few you'll meet:</p>
{dl(FIGHTERS)}
<div class="posters">{"".join(f'<a href="/img/poster-{i}.webp"><img src="/img/poster-{i}.webp" alt="{e(a)}" width="800" height="1000" loading="lazy"></a>' for i, a in enumerate(POSTERS, 1))}</div>
</div></section>
<div class="stripes"></div>
<section class="box"><div class="wrap"><h2>What's in it</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in IN_IT)}</ul></div></section>
<section class="road" id="roadmap"><div class="wrap"><h2>Roadmap</h2>
<div class="lanes"><div><h3>Going into the game</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in PLANNED)}</ul></div>
<div><h3>What the Kickstarter pays for</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in FUNDED)}</ul></div>
<div><h3>On the way to release</h3><ol>{"".join(f"<li>{e(x)}</li>" for x in MILESTONES)}</ol></div></div>
</div></section>
<section class="album" id="soundtrack">
<picture><source media="(max-width:760px)" srcset="/img/album-m.webp"><img src="/img/album.webp" alt="Introducing Minerva: Chrome Addled Brain. The official Delirium Trigger soundtrack." width="1800" height="600" loading="lazy"></picture>
<div class="wrap"><div><h2>Chrome Addled Brain by Minerva</h2><p>The official soundtrack, out now. 9 tracks, 41 minutes, metal.</p></div>
<div class="acts"><a class="btn" href="https://open.spotify.com/album/61Uh0ITrOEzrrtku9i1Iei"><span>Spotify</span></a><a class="btn" href="https://music.apple.com/us/album/chrome-addled-brain/6851985606"><span>Apple Music</span></a><a class="btn quiet" href="{OLD}/music/chrome-addled-brain/"><span>Track list</span></a></div></div>
</section>
<section class="sign" id="updates"><div class="wrap">
<div><h2>Know when it drops</h2><p>Leave your email and I'll tell you when the Steam page goes up, when the Kickstarter opens, and when you can play it.</p></div>
<div class="form"><div class="ml-embedded" data-form="JdNOqc"></div><p id="plain">Form not showing? <a href="https://preview.mailerlite.io/forms/2043859/208118282963649742/share">Sign up here</a>.</p></div>
</div></section>
<section class="logs" id="devlogs"><div class="wrap"><h2>Devlogs</h2>
<p>The early ones were written while the game was still under its code name, Gunkhana.</p>
<ul>{"".join(f'<li><time datetime="{d}">{d.replace("-", ".")}</time><a href="{OLD}/blog/{u}/">{e(t)}</a></li>' for d, t, u in LOGS)}</ul>
<p class="all"><a href="{OLD}/delirium-trigger/">All 13 devlogs</a></p></div></section>
</main>
<footer><div class="wrap"><img src="/img/logo-line.webp" alt="" width="640" height="74" loading="lazy"><a href="#updates">Sign up</a><a href="https://www.youtube.com/watch?v=VQAHS6dLmoc">Trailer on YouTube</a><a href="{OLD}/">AnarchyGames</a><span>&copy; 2026 AnarchyGames</span></div></footer>
<script>
{{
const film = document.getElementById('film');
film.addEventListener('click', () => {{
  const box = document.createElement('div'), f = document.createElement('iframe');
  box.className = 'film';
  f.src = 'https://www.youtube-nocookie.com/embed/VQAHS6dLmoc?rel=0&autoplay=1';
  f.title = 'Delirium Trigger, official teaser trailer';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.referrerPolicy = 'strict-origin-when-cross-origin';
  f.allowFullscreen = true;
  box.append(f);
  film.replaceWith(box);
  f.focus();
}});
const form = document.querySelector('.ml-embedded');
new MutationObserver(() => {{ if (form.querySelector('input')) document.getElementById('plain').hidden = true; }}).observe(form, {{childList: true, subtree: true}});
}}
(function(w,d,e,u,f,l,n){{w[f]=w[f]||function(){{(w[f].q=w[f].q||[]).push(arguments)}},l=d.createElement(e),l.async=1,l.src=u,n=d.getElementsByTagName(e)[0],n.parentNode.insertBefore(l,n)}})(window,document,'script','https://assets.mailerlite.com/js/universal.js','ml');
ml('account','2043859');
</script>
</body>
</html>
'''
open("index.html", "w").write(head + body)
open("404.html", "w").write(head.replace("<title>Delirium Trigger: A Gun Game", "<title>Not here: Delirium Trigger") + '<body><section><div class="wrap"><h2>Nothing here</h2><p style="margin:18px 0 28px">That page is gone, or never was.</p><a class="btn" href="/"><span>Back to the game</span></a></div></section></body></html>\n')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n")
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc></url></urlset>\n')
open("CNAME", "w").write("deliriumtrigger.com\n")
open(".nojekyll", "w").write("")
