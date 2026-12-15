<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CinéVault · Bibliothèque</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
/* ══════════════════════════════════════════════════
   1. VARIABLES & RESET — OBSIDIAN CINEMA THEME
   ══════════════════════════════════════════════════ */
:root {
  --bg: #07080b;
  --bg-elevated: #0d0f14;
  --s1: #11131a;
  --s2: #161923;
  --s3: #1d212e;
  --s4: #252a3a;
  --border: rgba(255, 255, 255, 0.065);
  --border2: rgba(255, 255, 255, 0.13);
  --border3: rgba(255, 255, 255, 0.22);
  --text: #f3f4f8;
  --text-soft: #b8bdd0;
  --muted: #4b5168;
  --muted2: #7a819c;

  /* Brand & Cinephile Accents */
  --emerald: #00d246;
  --emerald-soft: rgba(0, 210, 70, 0.12);
  --emerald-border: rgba(0, 210, 70, 0.3);
  --gold: #f59e0b;
  --gold-soft: rgba(245, 158, 11, 0.12);
  --accent: #7c6af5;
  --accent2: #a78bfa;
  --accent-soft: rgba(124, 106, 245, 0.12);
  --accent-border: rgba(124, 106, 245, 0.32);

  /* Quality Tiers */
  --c4kr: #c084fc; --c4kr-bg: rgba(192, 132, 252, 0.12); --c4kr-glow: rgba(192, 132, 252, 0.25);
  --c4kl: #34d399; --c4kl-bg: rgba(52, 211, 153, 0.12);  --c4kl-glow: rgba(52, 211, 153, 0.22);
  --c1r: #38bdf8;  --c1r-bg: rgba(56, 189, 248, 0.12);   --c1r-glow: rgba(56, 189, 248, 0.22);
  --c1l: #fb923c;  --c1l-bg: rgba(251, 146, 60, 0.12);   --c1l-glow: rgba(251, 146, 60, 0.22);

  --bg-glow: radial-gradient(ellipse 80% 45% at 50% -10%, rgba(124, 106, 245, 0.08) 0%, transparent 70%);
  --card-w: clamp(150px, 9vw, 230px);
  --radius: 12px;
  --hdr-h: 58px;
  --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-serif: 'DM Serif Display', Georgia, serif;
  --font-mono: 'JetBrains Mono', monospace;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; color-scheme: dark; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow-x: hidden;
}

/* Ambient Cinema Glow synced with quality filter */
body::before {
  content: '';
  position: fixed;
  top: 0; left: 0; right: 0;
  height: 460px;
  background: var(--bg-glow);
  pointer-events: none;
  z-index: 0;
  transition: background 0.5s ease;
}

a { text-decoration: none; color: inherit; }
button, input, select { font-family: var(--font-sans); }

/* Custom Sleek Scrollbars */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.12); border-radius: 99px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255, 255, 255, 0.24); }

/* ══════════════════════════════════════════════════
   2. LOADING SCREEN & GLASSMORPHIC HEADER
   ══════════════════════════════════════════════════ */
.loading-screen {
  position: fixed; inset: 0;
  background: radial-gradient(circle at center, #11131d 0%, var(--bg) 75%);
  display: flex; align-items: center; justify-content: center;
  flex-direction: column; gap: 22px; z-index: 9999;
}
.loading-logo {
  font-family: var(--font-serif);
  font-size: 34px; letter-spacing: -0.5px;
  text-shadow: 0 8px 30px rgba(0, 0, 0, 0.7);
}
.loading-logo em { color: var(--gold); font-style: italic; }
.loading-bar { width: 150px; height: 3px; background: var(--s3); border-radius: 99px; overflow: hidden; }
.loading-bar-inner {
  height: 100%;
  background: linear-gradient(90deg, var(--emerald), var(--gold), var(--accent2));
  animation: lbar 1.3s cubic-bezier(0.4, 0, 0.2, 1) infinite;
}
@keyframes lbar {
  0% { width: 0; margin-left: 0; }
  50% { width: 60%; margin-left: 20%; }
  100% { width: 0; margin-left: 100%; }
}

header {
  padding: 0 1.75rem;
  height: var(--hdr-h);
  display: flex; align-items: center; gap: 8px;
  background: rgba(11, 13, 18, 0.82);
  backdrop-filter: blur(22px) saturate(160%);
  -webkit-backdrop-filter: blur(22px) saturate(160%);
  border-bottom: 1px solid var(--border);
  position: sticky; top: 0; z-index: 60;
}

.logo {
  display: flex; align-items: center; flex-shrink: 0;
  padding-right: 18px; cursor: pointer;
}
.logo-name {
  font-family: var(--font-serif);
  font-size: 24px; letter-spacing: -0.4px; color: #fff;
  display: flex; align-items: center; gap: 2px;
  transition: opacity 0.2s;
}
.logo:hover .logo-name { opacity: 0.9; }
.logo-name em { color: var(--gold); font-style: italic; }

/* Navigation */
.lbd-nav { display: flex; align-items: center; gap: 4px; height: 100%; }
.lbd-nav-link {
  padding: 0 13px; height: 100%;
  display: flex; align-items: center;
  font-size: 11.5px; font-weight: 700;
  color: var(--muted2);
  cursor: pointer; border: none; background: none;
  transition: all 0.18s ease;
  white-space: nowrap;
  border-bottom: 2px solid transparent;
  letter-spacing: 0.75px; text-transform: uppercase;
  position: relative;
}
.lbd-nav-link:hover { color: #fff; }
.lbd-nav-link.active {
  color: #fff;
  border-bottom-color: var(--emerald);
  text-shadow: 0 0 18px rgba(0, 210, 70, 0.35);
}

/* Search Bar */
.search-wrap {
  flex: 1; max-width: 520px;
  position: relative; margin: 0 auto;
}
/* Grand écran : barre parfaitement centrée dans le header */
@media (min-width: 1400px) {
  .search-wrap { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: min(560px, 32vw); max-width: none; margin: 0; }
  .hdr-right { margin-left: auto; }
}
.search-input {
  width: 100%;
  height: 38px;
  padding: 0 40px 0 38px;
  background: rgba(255, 255, 255, 0.055);
  border: 1px solid var(--border2);
  border-radius: 99px; color: #fff;
  font-size: 13.5px; font-weight: 500;
  outline: none; transition: all 0.2s ease;
}
.search-input::placeholder { color: var(--muted2); }
.search-input:hover { border-color: var(--border2); background: rgba(255, 255, 255, 0.075); }
.search-input:focus {
  border-color: var(--accent-border);
  background: var(--s2);
  box-shadow: 0 0 0 3px rgba(124, 106, 245, 0.14);
}
.search-icon {
  position: absolute; left: 14px; top: 50%; transform: translateY(-50%);
  color: var(--muted2); font-size: 12px; pointer-events: none;
}
.search-wrap::after {
  content: '/';
  position: absolute; right: 12px; top: 50%; transform: translateY(-50%);
  font-family: var(--font-mono); font-size: 10px; font-weight: 700;
  color: var(--muted2); background: rgba(255, 255, 255, 0.06);
  border: 1px solid var(--border); border-radius: 4px;
  padding: 1px 5px; pointer-events: none;
}
.search-wrap:focus-within::after { opacity: 0; }

/* Genre Dropdown in Search */
.genre-dropdown {
  position: absolute; top: calc(100% + 8px); left: 0; right: 0;
  background: rgba(18, 21, 30, 0.96);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border2);
  border-radius: 12px; padding: 12px 14px;
  box-shadow: 0 24px 50px rgba(0, 0, 0, 0.85);
  z-index: 200;
}
.genre-dropdown-title {
  font-size: 9.5px; font-weight: 800; color: var(--muted2);
  text-transform: uppercase; letter-spacing: 1.8px; margin-bottom: 9px;
}
.genre-dropdown-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.genre-dropdown-chip {
  padding: 4px 10px; border-radius: 99px;
  border: 1px solid var(--border); background: rgba(255, 255, 255, 0.03);
  color: var(--text-soft); font-size: 11px; font-weight: 600;
  cursor: pointer; transition: all 0.15s; white-space: nowrap;
}
.genre-dropdown-chip:hover { border-color: var(--border3); color: #fff; background: rgba(255, 255, 255, 0.08); }
.genre-dropdown-chip.inc { background: var(--accent-soft); border-color: var(--accent-border); color: var(--accent2); }
.genre-dropdown-chip.exc { background: rgba(239, 68, 68, 0.1); border-color: rgba(239, 68, 68, 0.3); color: #f87171; text-decoration: line-through; }

.genre-active-bar {
  display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
  padding: 8px 1.75rem 0;
}
.genre-active-bar:empty { display: none; }
.genre-active-chip {
  padding: 3px 10px; border-radius: 99px;
  border: 1px solid; font-size: 10.5px; font-weight: 700;
  cursor: pointer; transition: all 0.15s;
}
.genre-active-chip.inc { background: var(--accent-soft); border-color: var(--accent-border); color: var(--accent2); }
.genre-active-chip.exc { background: rgba(239, 68, 68, 0.1); border-color: rgba(239, 68, 68, 0.28); color: #f87171; text-decoration: line-through; }
.genre-clear-all {
  font-size: 10.5px; font-weight: 700; color: var(--muted2); cursor: pointer;
  padding: 3px 9px; border-radius: 99px;
  border: 1px solid var(--border); background: transparent; transition: all 0.15s;
}
.genre-clear-all:hover { color: #fff; border-color: var(--border2); }

/* Header Right Controls */
.hdr-right { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
.sync-badge {
  display: flex; align-items: center; gap: 6px;
  font-size: 11px; color: var(--muted2); font-weight: 600;
  padding: 4px 9px; border-radius: 99px;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--border);
}
.sync-dot { width: 6px; height: 6px; border-radius: 50%; background: #555; flex-shrink: 0; }
.sync-dot.ok { background: #4ade80; box-shadow: 0 0 8px rgba(74, 222, 128, 0.7); }
.sync-dot.loading { background: #fbbf24; animation: blink 0.8s infinite; }
.sync-dot.error { background: #f87171; }
@keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.2; } }

.count-badge {
  font-family: var(--font-mono);
  font-size: 11px; font-weight: 700; color: var(--text-soft);
  background: rgba(255, 255, 255, 0.05);
  padding: 4px 10px; border-radius: 8px;
  border: 1px solid var(--border);
}
.btn-ghost, .btn-random {
  width: 32px; height: 32px;
  display: inline-flex; align-items: center; justify-content: center;
  background: rgba(255, 255, 255, 0.035);
  border: 1px solid var(--border);
  border-radius: 8px;
  color: var(--text-soft); font-size: 14px;
  cursor: pointer; transition: all 0.16s ease;
}
.btn-ghost:hover, .btn-random:hover {
  color: #fff; background: rgba(255, 255, 255, 0.09);
  border-color: var(--border2); transform: translateY(-1px);
}
.btn-add {
  padding: 7px 15px;
  background: linear-gradient(135deg, #00c840, #00a835);
  border: 1px solid rgba(255, 255, 255, 0.15); border-radius: 8px;
  color: #fff; font-size: 12px; font-weight: 800; cursor: pointer;
  transition: all 0.18s ease; letter-spacing: 0.3px;
  display: flex; align-items: center; gap: 5px;
  box-shadow: 0 4px 14px rgba(0, 200, 64, 0.28);
}
.btn-add:hover {
  background: linear-gradient(135deg, #00dc46, #00b83a);
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(0, 200, 64, 0.4);
}
.mobile-menu-btn { display: none; }
.mobile-nav-drawer { display: none; }

/* ══════════════════════════════════════════════════
   3. BROWSE BY FILTER BAR & DROPDOWNS
   ══════════════════════════════════════════════════ */
.filter-bar {
  padding: 0 1.75rem; height: 44px;
  display: flex; align-items: center; gap: 4px;
  border-bottom: 1px solid var(--border);
  background: rgba(13, 15, 20, 0.85);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  overflow: visible;
  position: sticky; top: var(--hdr-h); z-index: 50;
}
.filter-bar::-webkit-scrollbar { display: none; }
.filter-bar::before {
  content: 'FILTRER';
  font-size: 9px; font-weight: 800; letter-spacing: 2px;
  color: var(--muted); margin-right: 10px; flex-shrink: 0;
  white-space: nowrap;
}
.chip {
  display: flex; align-items: center; gap: 5px;
  padding: 5px 11px; height: 28px;
  border: 1px solid transparent;
  border-radius: 7px;
  background: transparent;
  color: var(--muted2); font-size: 11px; font-weight: 700;
  cursor: pointer; transition: all 0.16s ease;
  white-space: nowrap; flex-shrink: 0;
  letter-spacing: 0.3px; text-transform: uppercase;
}
.chip:hover { color: #fff; background: rgba(255, 255, 255, 0.05); }
.chip.active {
  color: #fff;
  background: rgba(255, 255, 255, 0.08);
  border-color: var(--border2);
}
.chip.active[data-q="4kr"] { color: var(--c4kr); background: var(--c4kr-bg); border-color: rgba(192, 132, 252, 0.35); }
.chip.active[data-q="4kl"] { color: var(--c4kl); background: var(--c4kl-bg); border-color: rgba(52, 211, 153, 0.35); }
.chip.active[data-q="1r"]  { color: var(--c1r);  background: var(--c1r-bg);  border-color: rgba(56, 189, 248, 0.35); }
.chip.active[data-q="1l"]  { color: var(--c1l);  background: var(--c1l-bg);  border-color: rgba(251, 146, 60, 0.35); }
.chip-count {
  font-family: var(--font-mono);
  font-size: 9.5px; font-weight: 700; opacity: 0.6;
}
.bar-sep { width: 1px; height: 18px; background: var(--border); margin: 0 5px; flex-shrink: 0; }

.bar-select {
  padding: 4px 10px; height: 28px; border-radius: 7px;
  border: 1px solid var(--border); background: rgba(255, 255, 255, 0.04);
  color: var(--text-soft); font-size: 10.5px; font-weight: 700;
  cursor: pointer; outline: none; transition: all 0.16s; flex-shrink: 0;
  margin-left: auto; letter-spacing: 0.3px; text-transform: uppercase;
}
.bar-select:hover { border-color: var(--border2); color: #fff; }
.bar-select:focus { border-color: var(--accent-border); color: #fff; }
.bar-select option { background: var(--s1); color: #fff; }

/* Dropdowns */
.dd-wrap { position: relative; flex-shrink: 0; }
.dd-btn {
  display: flex; align-items: center; gap: 5px;
  padding: 5px 10px; height: 28px;
  border: 1px solid transparent; border-radius: 7px;
  background: transparent; color: var(--muted2);
  font-size: 11px; font-weight: 700;
  cursor: pointer; transition: all 0.16s; white-space: nowrap;
  letter-spacing: 0.4px; text-transform: uppercase;
}
.dd-btn:hover { color: #fff; background: rgba(255, 255, 255, 0.05); }
.dd-btn.open { color: #fff; background: rgba(255, 255, 255, 0.08); border-color: var(--border2); }
.dd-btn.active-filter {
  color: var(--emerald);
  background: var(--emerald-soft);
  border-color: var(--emerald-border);
}
.dd-btn svg { transition: transform 0.18s ease; }
.dd-btn.open svg { transform: rotate(180deg); }
.dd-menu {
  display: none; position: absolute; top: calc(100% + 6px); left: 0;
  background: rgba(19, 22, 31, 0.97);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border2);
  border-radius: 12px; padding: 6px; min-width: 170px; z-index: 300;
  box-shadow: 0 18px 44px rgba(0, 0, 0, 0.82);
  animation: dd-fade 0.15s ease;
}
@keyframes dd-fade { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: none; } }
.dd-menu.open { display: block; }
.dd-menu a {
  display: flex; align-items: center; justify-content: space-between;
  padding: 7px 11px;
  color: var(--text-soft); font-size: 12px; font-weight: 600;
  border-radius: 7px; cursor: pointer; transition: all 0.12s;
}
.dd-menu a:hover { color: #fff; background: rgba(255, 255, 255, 0.07); }
.dd-menu a.active { color: var(--emerald); background: var(--emerald-soft); }
.dd-divider { height: 1px; background: var(--border); margin: 5px 6px; }
.dd-section-label {
  font-size: 9px; font-weight: 800; letter-spacing: 1.6px;
  text-transform: uppercase; color: var(--muted2);
  padding: 6px 11px 3px;
}
.dd-sub { font-size: 10px; color: var(--muted2); font-weight: 500; }

/* ══════════════════════════════════════════════════
   4. POPULAR SHOWCASE (HOME VIEW)
   ══════════════════════════════════════════════════ */
#home-view {
  position: relative;
  z-index: 1;
  flex: 1;
  display: flex;
  flex-direction: column;
}
.popular-section {
  /* Largeur d'une carte : 2 rangées tiennent dans la hauteur de l'écran */
  --pc-w: clamp(190px, calc((100vh - 220px) / 2 * 0.6667), 400px);
  --pc-side: clamp(280px, 18vw, 340px);
  width: 100%;
  max-width: calc(var(--pc-w) * 5 + 56px + 26px + var(--pc-side) + 4rem);
  margin: 0 auto;
  padding: 1.25rem 2rem 2rem;
  display: grid;
  grid-template-columns: minmax(0, 1fr) var(--pc-side);
  gap: 26px;
  align-items: start;
}
.popular-left {
  min-width: 0;
  display: flex;
  flex-direction: column;
}
.showcase-block { min-width: 0; }
.popular-header {
  display: flex; align-items: center; justify-content: space-between;
  margin-bottom: 14px; padding-bottom: 9px;
  border-bottom: 1px solid var(--border);
}
.popular-title {
  font-size: 11px; font-weight: 800; letter-spacing: 1.8px;
  text-transform: uppercase; color: var(--text-soft);
  display: flex; align-items: center; gap: 9px;
}
.popular-title::before {
  content: ''; width: 6px; height: 6px; border-radius: 50%;
  background: var(--emerald); box-shadow: 0 0 10px var(--emerald);
  flex-shrink: 0;
}
.popular-more {
  font-size: 10.5px; color: var(--muted2); font-weight: 700;
  letter-spacing: 0.8px; text-transform: uppercase;
  cursor: pointer; transition: all 0.15s; border: 1px solid transparent;
  background: none; padding: 4px 10px; border-radius: 6px;
}
.popular-more:hover {
  color: #fff;
  background: rgba(255, 255, 255, 0.06);
  border-color: var(--border);
}

.popular-grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 14px;
}
.popular-card {
  position: relative; border-radius: 10px; overflow: hidden;
  cursor: pointer; background: var(--s2);
  transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease, border-color 0.25s ease;
  aspect-ratio: 2 / 3;
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.48);
}
.popular-card:hover {
  transform: translateY(-4px) scale(1.03);
  box-shadow: 0 18px 38px rgba(0, 0, 0, 0.85), 0 0 0 1px rgba(255, 255, 255, 0.24);
  z-index: 3;
}
.popular-card img {
  position: absolute; inset: 0; width: 100%; height: 100%;
  object-fit: cover; object-position: center top; display: block;
  transition: transform 0.4s ease;
}
.popular-card:hover img { transform: scale(1.04); }
.popular-card-no-poster {
  position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
  font-size: 28px; background: var(--s2); color: var(--muted);
}
.popular-card::after {
  content: ''; position: absolute; bottom: 0; left: 0; right: 0;
  height: 64%; pointer-events: none; z-index: 1;
  background: linear-gradient(to top, rgba(7, 8, 11, 0.96) 0%, rgba(7, 8, 11, 0.52) 55%, transparent 100%);
}
.popular-card-info {
  position: absolute; bottom: 0; left: 0; right: 0;
  padding: 10px 10px 9px; z-index: 2;
}
.popular-card-title {
  font-size: 11.5px; font-weight: 700; color: #fff;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  line-height: 1.25;
}
.popular-card-meta {
  display: flex; align-items: center; justify-content: space-between; gap: 6px;
  font-family: var(--font-mono);
  font-size: 10px; color: var(--text-soft); opacity: 0.78;
  font-weight: 500; margin-top: 3px;
}
.popular-card-qbadge {
  position: absolute; top: 7px; right: 7px; z-index: 3;
  font-size: 10px; line-height: 1;
  padding: 4px 6px; border-radius: 6px;
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.14);
}
.popular-card-qbadge.q4kr { background: rgba(192, 132, 252, 0.25); color: #e9d5ff; }
.popular-card-qbadge.q4kl { background: rgba(52, 211, 153, 0.25); color: #a7f3d0; }
.popular-card-qbadge.q1r  { background: rgba(56, 189, 248, 0.25);  color: #bae6fd; }
.popular-card-qbadge.q1l  { background: rgba(15, 17, 24, 0.65);    color: var(--text-soft); }

/* Right Leaderboard Panel */
.popular-right {
  position: sticky;
  top: calc(var(--hdr-h) + 58px);
  display: flex; flex-direction: column;
  background: rgba(17, 19, 26, 0.78);
  backdrop-filter: blur(16px);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 16px;
  box-shadow: 0 12px 36px rgba(0, 0, 0, 0.45);
}
.popular-right-header {
  display: flex; align-items: center; justify-content: space-between;
  margin-bottom: 12px; padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}
.popular-right-title {
  font-size: 10.5px; font-weight: 800; letter-spacing: 1.6px;
  text-transform: uppercase; color: var(--text-soft);
}
.btn-voir-tous {
  padding: 4px 10px;
  background: var(--emerald-soft);
  border: 1px solid var(--emerald-border);
  border-radius: 6px;
  color: var(--emerald); font-size: 10px; font-weight: 800; cursor: pointer;
  letter-spacing: 0.4px; text-transform: uppercase; transition: all 0.16s; white-space: nowrap;
}
.btn-voir-tous:hover {
  background: rgba(0, 210, 70, 0.22);
  transform: translateX(1px);
}

.top-list { display: flex; flex-direction: column; gap: 6px; }
.top-item {
  display: flex; align-items: center; gap: 11px;
  padding: 6px 8px; border-radius: 9px;
  cursor: pointer; transition: all 0.15s ease;
  border: 1px solid transparent;
}
.top-item:hover {
  background: rgba(255, 255, 255, 0.055);
  border-color: var(--border);
  transform: translateX(2px);
}
.top-rank {
  font-family: var(--font-mono);
  font-size: 12px; font-weight: 700;
  color: var(--muted2);
  min-width: 18px; text-align: center; flex-shrink: 0;
}
.top-item:nth-child(1) .top-rank { color: #fbbf24; font-size: 13px; }
.top-item:nth-child(2) .top-rank { color: #cbd5e1; }
.top-item:nth-child(3) .top-rank { color: #d97706; }
.top-thumb {
  width: 36px; height: 54px; border-radius: 5px;
  object-fit: cover; background: var(--s3); flex-shrink: 0;
  border: 1px solid rgba(255, 255, 255, 0.08);
}
.top-thumb-placeholder {
  width: 36px; height: 54px; border-radius: 5px;
  background: var(--s3); display: flex; align-items: center; justify-content: center;
  font-size: 14px; flex-shrink: 0;
}
.top-info { flex: 1; min-width: 0; }
.top-title {
  font-size: 12px; font-weight: 700; color: #f3f4f8;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.top-meta {
  font-family: var(--font-mono);
  font-size: 10px; color: var(--muted2); margin-top: 3px;
}

/* ══════════════════════════════════════════════════
   5. LIBRARY VIEW & CARDS
   ══════════════════════════════════════════════════ */
#library-view { position: relative; z-index: 1; }
#back-bar {
  display: none; align-items: center; gap: 14px;
  padding: 10px 1.75rem;
  background: rgba(13, 15, 20, 0.9);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border);
  position: sticky; top: calc(var(--hdr-h) + 44px); z-index: 45;
}
#back-bar.visible { display: flex; }
.back-btn {
  display: inline-flex; align-items: center; gap: 6px;
  background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border2);
  border-radius: 8px; color: var(--text);
  font-size: 11.5px; font-weight: 700; padding: 6px 13px;
  cursor: pointer; transition: all 0.16s; letter-spacing: 0.3px;
}
.back-btn:hover { background: rgba(255, 255, 255, 0.1); border-color: var(--border3); transform: translateX(-2px); }
.back-bar-title {
  font-size: 12px; font-weight: 800; color: var(--muted2);
  letter-spacing: 1.5px; text-transform: uppercase;
}
.rt-badge { font-size: 9.5px; font-weight: 700; color: #ff6b4a; margin-left: 3px; }



.ver-tag { text-align: center; font-size: 10px; letter-spacing: .08em; color: rgba(255,255,255,0.22); padding: 10px 0 14px; }
/* Watchlist Letterboxd */
.wl-stats { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 4px; }
.wl-stat { background: rgba(255,255,255,0.04); border: 1px solid var(--border2); border-radius: 10px; padding: 10px 14px; font-size: 12px; color: var(--muted2); }
.wl-stat b { display: block; font-size: 20px; color: #fff; font-family: var(--font-serif); }
.wl-sec { font-size: 11px; letter-spacing: .12em; text-transform: uppercase; color: var(--muted2); margin: 10px 0 2px; }
.wl-row { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 8px 12px; background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 9px; font-size: 13px; }
.wl-row a { color: #00e0a6; text-decoration: none; font-size: 12px; white-space: nowrap; }
.wl-row small { color: var(--muted2); margin-left: 6px; }
.wl-empty { color: var(--muted2); font-size: 13px; line-height: 1.6; }

/* Horizontal Letterboxd List Banner */
.lbd-list-banner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin: 0.95rem 1.75rem 0;
  padding: 12px 18px;
  border-radius: 12px;
  background: linear-gradient(90deg, rgba(0, 210, 70, 0.12) 0%, rgba(0, 224, 166, 0.05) 55%, rgba(17, 19, 26, 0.85) 100%);
  border: 1px solid rgba(0, 210, 70, 0.28);
  box-shadow: 0 8px 26px rgba(0, 0, 0, 0.38), inset 0 1px 0 rgba(0, 224, 166, 0.12);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  transition: transform 0.2s ease, border-color 0.2s ease, background 0.2s ease, box-shadow 0.2s ease;
  cursor: pointer;
}
.lbd-list-banner:hover {
  transform: translateY(-1px);
  border-color: rgba(0, 210, 70, 0.5);
  background: linear-gradient(90deg, rgba(0, 210, 70, 0.18) 0%, rgba(0, 224, 166, 0.08) 55%, rgba(22, 25, 35, 0.92) 100%);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.5), 0 0 22px rgba(0, 210, 70, 0.14);
}
.lbd-banner-left {
  display: flex;
  align-items: center;
  gap: 13px;
  min-width: 0;
}
.lbd-banner-dots {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 7px 10px;
  border-radius: 9px;
  background: rgba(7, 8, 11, 0.65);
  border: 1px solid rgba(0, 210, 70, 0.22);
  flex-shrink: 0;
}
.lbd-banner-dots span {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: block;
}
.lbd-banner-dots span:nth-child(1) { background: #ff8000; }
.lbd-banner-dots span:nth-child(2) { background: #00e054; box-shadow: 0 0 8px rgba(0, 224, 84, 0.6); }
.lbd-banner-dots span:nth-child(3) { background: #40bcf4; }
.lbd-banner-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}
.lbd-banner-title {
  font-size: 13px;
  font-weight: 800;
  color: #f3f4f8;
  letter-spacing: 0.15px;
  display: flex;
  align-items: center;
  gap: 7px;
}
.lbd-banner-title span {
  color: #4ade80;
}
.lbd-banner-sub {
  font-size: 11.5px;
  color: var(--text-soft);
  opacity: 0.78;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.lbd-banner-cta {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 14px;
  border-radius: 8px;
  background: rgba(0, 210, 70, 0.16);
  border: 1px solid rgba(0, 210, 70, 0.38);
  color: #4ade80;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  white-space: nowrap;
  flex-shrink: 0;
  transition: all 0.18s ease;
}
.lbd-list-banner:hover .lbd-banner-cta {
  background: rgba(0, 210, 70, 0.26);
  border-color: rgba(74, 222, 128, 0.6);
  color: #fff;
}

.results-bar {
  padding: 0.9rem 1.75rem 0;
  display: flex; align-items: center; justify-content: space-between;
}
.results-label {
  font-size: 11px; color: var(--muted2); font-weight: 600;
  letter-spacing: 0.6px; text-transform: uppercase;
}
.results-label strong { color: #fff; font-weight: 800; }

.content { padding: 0.9rem 1.75rem 4.5rem; }
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(var(--card-w), 1fr));
  gap: 12px;
}

.card {
  position: relative; border-radius: 9px; overflow: hidden;
  background: var(--s2);
  border: 1px solid rgba(255, 255, 255, 0.07);
  cursor: pointer; display: block;
  transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.24s ease, border-color 0.24s ease;
  will-change: transform; aspect-ratio: 2/3;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.45);
}
.card.q4kr { border-color: rgba(192, 132, 252, 0.22); }
.card.q4kl { border-color: rgba(52, 211, 153, 0.22); }
.card.q1r  { border-color: rgba(56, 189, 248, 0.20); }

.card:hover {
  transform: translateY(-4px) scale(1.035);
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.85);
  border-color: rgba(255, 255, 255, 0.28);
  z-index: 4;
}
.card.q4kr:hover { border-color: var(--c4kr); box-shadow: 0 16px 36px rgba(0,0,0,0.85), 0 0 20px var(--c4kr-glow); }
.card.q4kl:hover { border-color: var(--c4kl); box-shadow: 0 16px 36px rgba(0,0,0,0.85), 0 0 20px var(--c4kl-glow); }
.card.q1r:hover  { border-color: var(--c1r);  box-shadow: 0 16px 36px rgba(0,0,0,0.85), 0 0 20px var(--c1r-glow); }
.card.q1l:hover  { border-color: var(--c1l);  box-shadow: 0 16px 36px rgba(0,0,0,0.85), 0 0 20px var(--c1l-glow); }

.card:hover .card-overlay { opacity: 1; }
.card:hover .detail-btn { opacity: 1; transform: scale(1); }

.poster-wrap { overflow: hidden; position: relative; width: 100%; height: 100%; }
.cposter { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.35s ease; }
.card:hover .cposter { transform: scale(1.03); }
.no-poster {
  width: 100%; height: 100%; display: flex; align-items: center; justify-content: center;
  font-size: 30px; color: var(--muted); background: var(--s2);
}
.c-rating {
  position: absolute; top: 7px; left: 7px; z-index: 2;
  background: rgba(10, 12, 18, 0.78); color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 9.5px; font-weight: 700; padding: 3px 6px; border-radius: 5px;
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.card-qbadge-corner {
  position: absolute; top: 7px; right: 7px; z-index: 3;
  font-size: 10px; line-height: 1; padding: 4px 6px; border-radius: 5px; font-weight: 800;
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.12);
}
.card-qbadge-corner.q4kr { background: rgba(192, 132, 252, 0.28); color: #e9d5ff; }
.card-qbadge-corner.q4kl { background: rgba(52, 211, 153, 0.28); color: #a7f3d0; }
.card-qbadge-corner.q1r  { background: rgba(56, 189, 248, 0.25);  color: #bae6fd; }
.card-qbadge-corner.q1l  { background: rgba(15, 17, 24, 0.7);     color: var(--text-soft); }
.card-multi-badges { position: absolute; top: 7px; right: 7px; z-index: 3; display: flex; flex-direction: column; gap: 3px; align-items: flex-end; }
.card-multi-badges .card-qbadge-corner { position: static; }

.card-overlay {
  position: absolute; inset: 0; opacity: 0; transition: opacity 0.2s ease;
  background: linear-gradient(to top, rgba(7, 8, 11, 0.96) 0%, rgba(7, 8, 11, 0.45) 50%, transparent 100%);
  display: flex; flex-direction: column; justify-content: flex-end;
  padding: 10px; z-index: 1;
}
.cov-title { font-size: 12px; font-weight: 700; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; line-height: 1.3; }
.cov-year  { font-family: var(--font-mono); font-size: 10px; color: var(--text-soft); font-weight: 500; margin-top: 2px; }
.detail-btn {
  position: absolute; bottom: 8px; right: 8px; z-index: 3;
  width: 24px; height: 24px; border-radius: 6px;
  background: rgba(15, 17, 24, 0.85); border: 1px solid var(--border2);
  color: #fff; font-size: 13px; cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  opacity: 0; transform: scale(0.85); transition: all 0.16s;
}
.detail-btn:hover { background: var(--accent); border-color: var(--accent2); }

/* Collection & Saga portraits */
.col-portrait-wrap { overflow: hidden; position: relative; width: 100%; height: 100%; }
.col-portrait-wrap::after {
  content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 60%;
  background: linear-gradient(to top, rgba(7, 8, 11, 0.96), transparent); pointer-events: none;
}
.col-portrait { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
.col-name-overlay { position: absolute; bottom: 9px; left: 9px; right: 9px; z-index: 2; }
.col-name-overlay .col-role { font-size: 8.5px; color: var(--emerald); font-weight: 800; letter-spacing: 1.3px; text-transform: uppercase; margin-bottom: 2px; }
.col-name-overlay .col-title { font-size: 12px; font-weight: 700; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.no-portrait {
  width: 100%; height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 8px; background: var(--s2); color: var(--muted); font-size: 32px;
}

.empty { padding: 6rem 1rem; text-align: center; }
.empty-icon { font-size: 52px; opacity: 0.18; margin-bottom: 16px; }
.empty-title { font-family: var(--font-serif); font-size: 24px; margin-bottom: 8px; }
.empty-sub { font-size: 13.5px; color: var(--muted2); }

/* ══════════════════════════════════════════════════
   6. MODALS (ADD/EDIT, FILMO, DETAIL, RANDOM)
   ══════════════════════════════════════════════════ */
.mbg {
  display: none; position: fixed; inset: 0;
  background: rgba(4, 5, 8, 0.82); z-index: 200;
  align-items: center; justify-content: center;
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  padding: 16px;
}
.mbg.open { display: flex; }
.modal {
  background: linear-gradient(180deg, var(--s2) 0%, var(--s1) 100%);
  border: 1px solid var(--border2);
  border-radius: 18px; padding: 1.75rem;
  width: 540px; max-width: 95vw; max-height: 90vh;
  overflow-y: auto;
  animation: modal-up 0.25s cubic-bezier(0.22, 1, 0.36, 1);
  box-shadow: 0 40px 90px rgba(0, 0, 0, 0.88), inset 0 1px 0 rgba(255, 255, 255, 0.08);
}
@keyframes modal-up { from { opacity: 0; transform: translateY(18px) scale(0.97); } to { opacity: 1; transform: none; } }
.modal-title {
  font-family: var(--font-serif);
  font-size: 22px; color: #fff; margin-bottom: 1.4rem;
  letter-spacing: -0.2px;
}
.field { margin-bottom: 1.1rem; }
.field label {
  display: block; font-size: 10px; color: var(--muted2);
  text-transform: uppercase; letter-spacing: 1.6px; font-weight: 800; margin-bottom: 7px;
}
.field input, .field select {
  width: 100%; padding: 10px 13px;
  background: rgba(7, 8, 11, 0.65); border: 1px solid var(--border);
  border-radius: 9px; color: var(--text);
  font-size: 13px; font-weight: 500;
  outline: none; transition: all 0.2s;
}
.field input::placeholder { color: var(--muted2); }
.field input:focus, .field select:focus {
  border-color: var(--accent-border);
  background: var(--s1);
  box-shadow: 0 0 0 3px rgba(124, 106, 245, 0.12);
}
.field select option { background: var(--s1); color: var(--text); }
.field-row { display: flex; gap: 8px; }
.field-row input { flex: 1; }
.sbtn {
  padding: 10px 15px; background: var(--s3); border: 1px solid var(--border2); border-radius: 9px;
  color: #fff; font-size: 12px; font-weight: 700; cursor: pointer; white-space: nowrap; transition: all 0.16s;
}
.sbtn:hover { border-color: var(--border3); background: var(--s4); }
.status-msg { font-size: 11.5px; color: var(--muted2); margin-top: 6px; min-height: 16px; font-weight: 500; }
.posters-row { display: flex; gap: 8px; flex-wrap: wrap; margin-top: 10px; }
.poster-opt {
  width: 64px; height: 96px; object-fit: cover; border-radius: 7px;
  border: 2px solid transparent; cursor: pointer; transition: all 0.18s; opacity: 0.6;
}
.poster-opt:hover { opacity: 1; transform: scale(1.06); }
.poster-opt.sel { border-color: var(--accent2); opacity: 1; box-shadow: 0 0 16px rgba(167, 139, 250, 0.4); }
.genre-preview { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }
.gpill {
  font-size: 10.5px; padding: 3px 9px; border-radius: 99px;
  background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border);
  color: var(--text-soft); font-weight: 600;
}
.type-btn {
  flex: 1; padding: 9px 10px; border-radius: 9px;
  border: 1px solid var(--border); background: rgba(7, 8, 11, 0.5);
  color: var(--muted2); font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.16s;
}
.type-btn:hover { border-color: var(--border2); color: #fff; }
.type-btn.active { background: var(--accent-soft); border-color: var(--accent-border); color: var(--accent2); }
.modal-actions { display: flex; gap: 8px; align-items: center; margin-top: 1.5rem; padding-top: 1rem; border-top: 1px solid var(--border); }
.modal-actions-right { display: flex; gap: 8px; margin-left: auto; }
.btn-cancel {
  padding: 9px 16px; background: transparent; border: 1px solid var(--border2); border-radius: 9px;
  color: var(--text-soft); font-size: 12.5px; font-weight: 600; cursor: pointer; transition: all 0.16s;
}
.btn-cancel:hover { border-color: var(--border3); color: #fff; background: rgba(255, 255, 255, 0.04); }
.btn-save {
  padding: 9px 22px; background: linear-gradient(135deg, #5b46e8, var(--accent));
  border: 1px solid rgba(255, 255, 255, 0.15); border-radius: 9px;
  color: #fff; font-size: 12.5px; font-weight: 800; cursor: pointer; transition: all 0.16s;
}
.btn-save:hover { box-shadow: 0 6px 20px rgba(91, 70, 232, 0.45); transform: translateY(-1px); }
.btn-delete {
  padding: 9px 13px; background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.25); border-radius: 9px;
  color: #f87171; font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.16s;
}
.btn-delete:hover { background: rgba(239, 68, 68, 0.16); border-color: rgba(239, 68, 68, 0.45); }
.btn-delete-confirm { padding: 9px 16px; background: #dc2626; border: none; border-radius: 9px; color: #fff; font-size: 12.5px; font-weight: 700; cursor: pointer; }

/* Poster & links in Add/Edit */
.current-poster-wrap { display: none; margin-top: 10px; }
.current-poster-label { font-size: 9.5px; color: var(--muted2); text-transform: uppercase; letter-spacing: 1.6px; font-weight: 700; margin-bottom: 6px; }
.current-poster-inner { display: flex; align-items: flex-start; gap: 10px; }
.current-poster-img { width: 56px; border-radius: 7px; border: 2px solid var(--accent2); box-shadow: 0 0 14px rgba(167, 139, 250, 0.35); }
.current-poster-actions { display: flex; flex-direction: column; gap: 6px; padding-top: 3px; }
.current-poster-hint { font-size: 11px; color: var(--muted2); }
.btn-remove-poster {
  padding: 4px 10px; background: transparent; border: 1px solid rgba(239, 68, 68, 0.25); border-radius: 6px;
  color: #f87171; font-size: 10.5px; font-weight: 700; cursor: pointer; width: fit-content;
}
.poster-url-row { display: flex; gap: 6px; margin-top: 8px; }
.poster-url-row input {
  flex: 1; padding: 8px 12px; background: rgba(7, 8, 11, 0.65); border: 1px solid var(--border);
  border-radius: 9px; color: var(--text); font-size: 12px; outline: none; transition: all 0.2s;
}
.poster-url-row input:focus { border-color: var(--accent-border); background: var(--s1); }

.link-row { display: flex; gap: 6px; margin-bottom: 6px; align-items: center; }
.link-row input {
  padding: 9px 12px; background: rgba(7, 8, 11, 0.65); border: 1px solid var(--border);
  border-radius: 9px; color: var(--text); font-size: 12.5px; outline: none; transition: all 0.2s;
}
.link-row input:focus { border-color: var(--accent-border); background: var(--s1); }
.link-row input.link-name { flex: 1.2; }
.link-row input.link-url  { flex: 2; }
.link-row .btn-rm-link {
  padding: 0 10px; background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.22); border-radius: 8px;
  color: #f87171; cursor: pointer; font-size: 13px; flex-shrink: 0; height: 38px;
}
.btn-add-link {
  margin-top: 4px; padding: 7px 12px; background: transparent; border: 1px dashed var(--border2);
  border-radius: 8px; color: var(--muted2); font-size: 11.5px; font-weight: 700; cursor: pointer; width: 100%; transition: all 0.15s;
}
.btn-add-link:hover { border-color: var(--border3); color: #fff; background: rgba(255, 255, 255, 0.03); }

/* Saga & Collection inline filmography */
.saga-posters-grid { display: flex; flex-wrap: wrap; gap: 8px; max-height: 160px; overflow-y: auto; padding: 4px; }
.saga-poster-item { cursor: pointer; text-align: center; width: 74px; }
.saga-poster-item img { width: 100%; border-radius: 6px; border: 2px solid transparent; transition: border-color 0.15s; }
.saga-poster-item img.selected { border-color: var(--accent2); }
.saga-poster-item .saga-poster-label { font-size: 9.5px; color: var(--muted2); margin-top: 3px; }

.filmography-list { height: 360px; overflow-y: auto; border: 1px solid var(--border); border-radius: 10px; padding: 6px; background: rgba(7, 8, 11, 0.55); }
.filmo-item { display: flex; align-items: center; gap: 10px; padding: 8px 10px; border-bottom: 1px solid var(--border); border-radius: 8px; cursor: pointer; transition: background 0.15s; }
.filmo-item:last-child { border-bottom: none; }
.filmo-item:hover { background: rgba(255, 255, 255, 0.04); }
.filmo-item.selected { background: rgba(124, 106, 245, 0.12); }
.filmo-item input[type="checkbox"] { width: 16px; height: 16px; cursor: pointer; flex-shrink: 0; accent-color: var(--accent2); }
.filmo-item img { width: 40px; border-radius: 5px; flex-shrink: 0; }
.filmo-item-info { flex: 1; min-width: 0; }
.filmo-item-title { font-size: 12.5px; font-weight: 700; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.filmo-item-year { font-family: var(--font-mono); font-size: 10.5px; color: var(--muted2); margin-top: 2px; }
.filmo-item-quality select { background: var(--s3); border: 1px solid var(--border2); border-radius: 6px; padding: 4px 7px; font-size: 11px; color: var(--text); outline: none; cursor: pointer; }
.collection-import-hint {
  font-size: 11.5px; color: #fbbf24; padding: 8px 12px;
  background: rgba(251, 191, 36, 0.08); border: 1px solid rgba(251, 191, 36, 0.22);
  border-radius: 8px; margin-bottom: 10px;
}
.btn-import-selected {
  margin-top: 10px; width: 100%; padding: 11px;
  background: linear-gradient(135deg, #5b46e8, var(--accent));
  border: none; border-radius: 9px; color: #fff; font-size: 13px; font-weight: 800; cursor: pointer; transition: all 0.16s;
}
.btn-import-selected:hover { box-shadow: 0 6px 20px rgba(91, 70, 232, 0.45); }

.link-picker-wrap { background: rgba(7, 8, 11, 0.55); border: 1px solid var(--border); border-radius: 9px; padding: 10px 12px; margin-bottom: 8px; }
.link-picker-label { font-size: 9.5px; color: var(--muted2); font-weight: 800; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 6px; }
.link-picker-option { display: flex; align-items: center; gap: 8px; padding: 5px 0; cursor: pointer; }
.link-picker-option input[type=radio] { accent-color: var(--accent); }
.link-picker-option-text { font-size: 12px; font-weight: 600; color: var(--text); }
.link-picker-option-url { font-size: 10.5px; color: var(--muted2); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 260px; }
.link-picker-none { font-size: 12px; color: var(--muted2); font-style: italic; }

/* Standalone Filmographie Modal */
.fmod { width: 700px; }
.fmod-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(92px, 1fr)); gap: 9px; margin-top: 1rem; max-height: 400px; overflow-y: auto; padding-right: 4px; }
.fcard { border-radius: 8px; overflow: hidden; border: 2px solid transparent; cursor: pointer; background: var(--s2); transition: all 0.16s; position: relative; }
.fcard:hover { border-color: var(--border3); transform: translateY(-2px); }
.fcard.sel { border-color: var(--accent2); box-shadow: 0 0 14px rgba(167, 139, 250, 0.32); }
.fcard img { width: 100%; aspect-ratio: 2/3; object-fit: cover; display: block; }
.fcard-no-poster { width: 100%; aspect-ratio: 2/3; background: var(--s3); display: flex; align-items: center; justify-content: center; font-size: 20px; }
.fcard-title { font-size: 10px; font-weight: 700; color: var(--text-soft); padding: 4px 6px 1px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.fcard-year { font-family: var(--font-mono); font-size: 9px; color: var(--muted2); padding: 0 6px 4px; }
.fcard .fcheck {
  position: absolute; top: 5px; right: 5px; width: 18px; height: 18px; border-radius: 50%;
  background: var(--accent2); display: none; align-items: center; justify-content: center;
  font-size: 10px; color: #fff; font-weight: 800;
}
.fcard.sel .fcheck { display: flex; }
.fmod-bar { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; flex-wrap: wrap; }
.fmod-count { font-size: 12px; color: var(--muted2); font-weight: 600; }
.fmod-count strong { color: var(--accent2); }
.fmod-btn { padding: 5px 10px; background: transparent; border: 1px solid var(--border2); border-radius: 7px; color: var(--text-soft); font-size: 10.5px; font-weight: 700; cursor: pointer; transition: all 0.15s; }
.fmod-btn:hover { border-color: var(--border3); color: #fff; }

/* Detail Modal — Cinematic Card */
.dmod { width: 590px; }
.detail-body { display: flex; gap: 1.5rem; align-items: flex-start; }
.detail-poster-wrap { position: relative; flex-shrink: 0; }
.detail-poster-wrap img {
  width: 150px; border-radius: 11px;
  box-shadow: 0 22px 50px rgba(0, 0, 0, 0.85), 0 0 0 1px rgba(255, 255, 255, 0.12);
  flex-shrink: 0;
}
.detail-no-poster {
  width: 150px; height: 225px; background: var(--s3); border-radius: 11px;
  display: flex; align-items: center; justify-content: center; font-size: 38px; color: var(--muted); flex-shrink: 0;
}
.detail-info { flex: 1; min-width: 0; }
.detail-title {
  font-family: var(--font-serif);
  font-size: 24px; color: #fff; line-height: 1.18; margin-bottom: 4px;
}
.detail-year {
  font-family: var(--font-mono);
  font-size: 11px; color: var(--muted2); font-weight: 700;
  letter-spacing: 1.2px; text-transform: uppercase; margin-bottom: 10px;
}
.detail-qbadge {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 10.5px; font-weight: 800; padding: 3px 10px; border-radius: 6px;
  margin-bottom: 11px; letter-spacing: 0.7px; text-transform: uppercase;
}
.detail-qbadge.q4kr { background: var(--c4kr-bg); color: var(--c4kr); border: 1px solid rgba(192, 132, 252, 0.28); }
.detail-qbadge.q4kl { background: var(--c4kl-bg); color: var(--c4kl); border: 1px solid rgba(52, 211, 153, 0.28); }
.detail-qbadge.q1r  { background: var(--c1r-bg);  color: var(--c1r);  border: 1px solid rgba(56, 189, 248, 0.28); }
.detail-qbadge.q1l  { background: var(--c1l-bg);  color: var(--c1l);  border: 1px solid rgba(251, 146, 60, 0.28); }
.detail-badges { display: flex; gap: 7px; flex-wrap: wrap; margin-bottom: 11px; }
.detail-badge { font-family: var(--font-mono); font-size: 11px; padding: 3px 9px; border-radius: 6px; font-weight: 700; }
.detail-badge.r { background: rgba(251, 191, 36, 0.1); color: #fcd34d; border: 1px solid rgba(251, 191, 36, 0.22); }
.detail-badge.d { background: rgba(96, 165, 250, 0.1); color: #93c5fd; border: 1px solid rgba(96, 165, 250, 0.22); }
.detail-tags { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 15px; }
.detail-btns { display: flex; gap: 7px; flex-wrap: wrap; }
.dbtn {
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
  padding: 8px 13px; border-radius: 8px;
  font-size: 11.5px; font-weight: 800; transition: all 0.16s; white-space: nowrap;
}
.dbtn.lb { background: rgba(0, 224, 166, 0.1); color: #00e0a6; border: 1px solid rgba(0, 224, 166, 0.25); }
.dbtn.lb:hover { background: rgba(0, 224, 166, 0.18); transform: translateY(-1px); }
.dbtn.alloc { background: rgba(245, 158, 11, 0.1); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.25); }
.dbtn.alloc:hover { background: rgba(245, 158, 11, 0.18); transform: translateY(-1px); }
.dbtn.sub { background: rgba(34, 197, 94, 0.1); color: #4ade80; border: 1px solid rgba(34, 197, 94, 0.22); }
.dbtn.sub:hover { background: rgba(34, 197, 94, 0.18); transform: translateY(-1px); }
.dbtn.watch {
  background: linear-gradient(135deg, #5b46e8, var(--accent));
  color: #fff; border: 1px solid rgba(255, 255, 255, 0.16);
  box-shadow: 0 4px 14px rgba(91, 70, 232, 0.35);
}
/* Liens fusionnés : badge de qualité sur chaque bouton */
.dbtn.dlink { display: flex; align-items: center; gap: 9px; justify-content: flex-start; }
.dlink-q {
  flex-shrink: 0; font-size: 10px; font-weight: 800; letter-spacing: 0.4px; text-transform: uppercase;
  padding: 2px 7px; border-radius: 99px; background: rgba(0, 0, 0, 0.28); border: 1px solid rgba(255, 255, 255, 0.18);
}
.dlink-q.q-4kr { color: #e9d5ff; border-color: rgba(192, 132, 252, 0.5); }
.dlink-q.q-4kl { color: #a7f3d0; border-color: rgba(52, 211, 153, 0.5); }
.dlink-q.q-1r  { color: #bae6fd; border-color: rgba(56, 189, 248, 0.5); }
.dlink-q.q-1l  { color: #e5e7eb; }
.dlink-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.sc-detail-card { position: relative; }
.sc-q-badges { position: absolute; top: 6px; right: 6px; display: flex; gap: 3px; z-index: 2; }
.q-pill { font-size: 10px; line-height: 1; padding: 3px 4px; border-radius: 6px; background: rgba(10, 12, 16, 0.78); border: 1px solid rgba(255, 255, 255, 0.15); backdrop-filter: blur(4px); }

.dbtn.watch:hover { box-shadow: 0 6px 22px rgba(91, 70, 232, 0.55); transform: translateY(-1px); }
.no-link { font-size: 12px; color: var(--muted2); font-style: italic; display: inline-block; margin-top: 8px; }

/* Random Modal */
.rmod { text-align: center; width: 440px; }
.random-label { font-size: 10px; font-weight: 800; letter-spacing: 2.5px; color: var(--accent2); margin-bottom: 1.1rem; text-transform: uppercase; }
.random-title { font-family: var(--font-serif); font-size: 24px; margin-bottom: 4px; color: #fff; }
.random-meta { font-family: var(--font-mono); font-size: 11px; color: var(--muted2); font-weight: 600; margin-bottom: 1rem; }
.btn-reroll {
  padding: 8px 15px; background: var(--s3); border: 1px solid var(--border2); border-radius: 8px;
  color: #fff; font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.15s;
}
.btn-reroll:hover { border-color: var(--border3); background: var(--s4); }

/* ══════════════════════════════════════════════════
   7. SMART COLLECTIONS & SAGAS PAGES
   ══════════════════════════════════════════════════ */
.sc-page { display: none; position: fixed; top: var(--hdr-h); left: 0; right: 0; bottom: 0; background: var(--bg); z-index: 55; overflow-y: auto; flex-direction: column; }
.sc-detail-page { display: none; position: fixed; top: var(--hdr-h); left: 0; right: 0; bottom: 0; background: var(--bg); z-index: 56; overflow-y: auto; flex-direction: column; width: 100%; }

.sc-header {
  position: sticky; top: 0; z-index: 10;
  background: rgba(11, 13, 18, 0.9); backdrop-filter: blur(22px);
  border-bottom: 1px solid var(--border);
  padding: 0 2rem; height: 58px;
  display: flex; align-items: center; gap: 14px;
}
.sc-back-btn {
  padding: 6px 13px; background: rgba(255, 255, 255, 0.04); border: 1px solid var(--border2);
  border-radius: 8px; color: var(--text-soft); font-size: 12px; font-weight: 700;
  cursor: pointer; transition: all 0.15s; white-space: nowrap; flex-shrink: 0;
}
.sc-back-btn:hover { color: #fff; border-color: var(--border3); background: rgba(255, 255, 255, 0.08); }
#sc-page .sc-title { display: none; }
.sc-title { font-family: var(--font-serif); font-size: 21px; color: #fff; white-space: nowrap; letter-spacing: -0.3px; }
.sc-title em { color: var(--gold); font-style: italic; }
.sc-search-wrap { position: relative; flex: 1; max-width: 340px; }
.sc-search-input {
  width: 100%; background: rgba(255, 255, 255, 0.055); border: 1px solid var(--border);
  border-radius: 9px; color: #fff; padding: 7px 13px 7px 34px;
  font-size: 13px; outline: none; transition: all 0.16s;
}
.sc-search-input::placeholder { color: var(--muted2); }
.sc-search-input:focus { border-color: var(--accent-border); background: var(--s2); }
.sc-enrich-btn {
  padding: 6px 14px; background: var(--accent-soft); border: 1px solid var(--accent-border);
  border-radius: 8px; color: var(--accent2); font-size: 11.5px; font-weight: 700;
  cursor: pointer; white-space: nowrap; transition: all 0.16s;
}
.sc-enrich-btn:hover { background: rgba(124, 106, 245, 0.22); color: #fff; }
.sc-tabs-bar { display: flex; gap: 3px; margin-left: auto; background: rgba(255, 255, 255, 0.04); border: 1px solid var(--border); border-radius: 10px; padding: 3px; }
.sc-tab-btn { padding: 6px 16px; border-radius: 7px; border: none; background: transparent; color: var(--muted2); font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.18s; white-space: nowrap; }
.sc-tab-btn:hover { color: #fff; }
.sc-tab-btn.active { background: rgba(255, 255, 255, 0.11); color: #fff; box-shadow: 0 2px 8px rgba(0,0,0,0.3); }

.enrich-bar { background: rgba(124, 106, 245, 0.1); border: 1px solid var(--accent-border); border-radius: 12px; padding: 1rem 1.3rem; margin-bottom: 1.6rem; }
.enrich-bar-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.5rem; }
.enrich-bar-label { font-size: 12.5px; font-weight: 700; color: var(--accent2); }
.enrich-bar-status { font-family: var(--font-mono); font-size: 11px; color: var(--text-soft); }
.enrich-bar-track { height: 5px; background: rgba(255, 255, 255, 0.08); border-radius: 99px; overflow: hidden; }
.enrich-bar-fill { height: 100%; width: 0%; background: linear-gradient(90deg, #5b46e8, var(--accent2)); border-radius: 99px; transition: width 0.3s; }
.enrich-bar-detail { margin-top: 0.6rem; font-size: 11.5px; color: var(--muted2); font-style: italic; }

.sc-detail-hdr-poster { width: 32px; height: 48px; object-fit: cover; border-radius: 5px; flex-shrink: 0; border: 1px solid var(--border2); }
.sc-detail-hdr-title { font-family: var(--font-serif); font-size: 20px; color: #fff; }
.sc-body { padding: 0 0 6rem; width: 100%; }
.sc-detail-body { flex: 1; width: 100%; min-width: 0; padding-bottom: 4rem; }
.sc-section-hdr { display: flex; align-items: baseline; gap: 10px; padding: 2rem 2rem 1rem; border-top: 1px solid var(--border); margin-top: 1rem; }
.sc-section-hdr:first-child { border-top: none; margin-top: 0; padding-top: 1.5rem; }
.sc-section-title { font-family: var(--font-serif); font-size: 24px; color: #fff; letter-spacing: -0.3px; }
.sc-section-count { font-family: var(--font-mono); font-size: 12px; color: var(--muted2); font-weight: 600; }
.sc-section-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(205px, 1fr)); gap: 16px; padding: 0 2rem 1.5rem; }
.sc-section-grid.sc-grid-people { grid-template-columns: repeat(auto-fill, minmax(205px, 1fr)); }

/* ═══ COMPLÉTION FILMOGRAPHIES (Acteurs / Réalisateurs) ═══ */
.sc-pc-wrap { padding: 0 2rem 1.5rem; }
.sc-pc-wrap .collection-section-title { font-size: 1.15rem; font-weight: 700; margin: 24px 0 12px; display: flex; align-items: center; gap: 8px; color: #fff; }
.sc-pc-wrap .collection-section-title:first-child { margin-top: 6px; }
.sc-pc-wrap .collection-section-title span.count { font-size: 0.85rem; font-weight: 500; color: #9ca3af; }
.sc-pc-wrap .grid-major { display: grid; grid-template-columns: repeat(10, minmax(0, 1fr)); gap: 12px; margin-bottom: 32px; }
.sc-pc-wrap .grid-minor { display: grid; grid-template-columns: repeat(15, minmax(0, 1fr)); gap: 8px; }
@media (max-width: 1200px) {
  .sc-pc-wrap .grid-major { grid-template-columns: repeat(6, minmax(0, 1fr)); }
  .sc-pc-wrap .grid-minor { grid-template-columns: repeat(8, minmax(0, 1fr)); }
}
@media (max-width: 700px) {
  .sc-pc-wrap { padding: 0 1rem 1.5rem; }
  .sc-pc-wrap .grid-major { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
  .sc-pc-wrap .grid-minor { grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 6px; }
}
.sc-pc-wrap .person-card { background: #16181d; border-radius: 10px; overflow: hidden; transition: transform 0.2s ease, box-shadow 0.2s ease; cursor: pointer; display: flex; flex-direction: column; }
.sc-pc-wrap .person-card:hover { transform: translateY(-4px); box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45); }
.sc-pc-wrap .person-poster-wrap { position: relative; width: 100%; aspect-ratio: 2 / 3; background: #22252c; }
.sc-pc-wrap .person-poster-wrap img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sc-pc-wrap .person-poster-ph { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; font-size: 1.6rem; opacity: 0.35; }
.sc-pc-wrap .completion-badge { position: absolute; top: 8px; right: 8px; background: rgba(10, 12, 16, 0.82); backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px); color: #fff; font-weight: 600; border-radius: 6px; padding: 3px 7px; font-size: 0.78rem; border: 1px solid rgba(255, 255, 255, 0.12); }
.sc-pc-wrap .grid-minor .completion-badge { font-size: 0.68rem; padding: 2px 5px; top: 5px; right: 5px; }
.sc-pc-wrap .progress-track { position: absolute; bottom: 0; left: 0; width: 100%; height: 4px; background: rgba(255, 255, 255, 0.18); }
.sc-pc-wrap .grid-major .progress-track { height: 5px; }
.sc-pc-wrap .progress-fill { height: 100%; background: #3b82f6; transition: width 0.3s ease; }
.sc-pc-wrap .grid-major .progress-fill { background: #10b981; }
.sc-pc-wrap .person-info { padding: 10px 12px; }
.sc-pc-wrap .grid-minor .person-info { padding: 5px 6px 6px; }
.sc-pc-wrap .person-name { font-weight: 600; color: #f3f4f6; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.sc-pc-wrap .grid-major .person-name { font-size: 0.92rem; }
.sc-pc-wrap .grid-minor .person-name { font-size: 0.7rem; }
.sc-pc-wrap .person-sub { color: #9ca3af; margin-top: 2px; }
.sc-pc-wrap .grid-major .person-sub { font-size: 0.78rem; }
.sc-pc-wrap .grid-minor .person-sub { font-size: 0.62rem; }
/* — Cartes premium « À la une » — */
.sc-pc-wrap .pc-premium {
  --gold-1: #f6dfa0; --gold-2: #c9a24e; --gold-3: #7a5c22;
  position: relative; border-radius: 16px; overflow: hidden; isolation: isolate;
  border: 1px solid transparent;
  background:
    linear-gradient(#0d0f13, #0d0f13) padding-box,
    linear-gradient(145deg, rgba(246,223,160,0.75), rgba(122,92,34,0.35) 35%, rgba(255,255,255,0.06) 55%, rgba(201,162,78,0.6)) border-box;
  box-shadow: 0 18px 40px -12px rgba(0,0,0,0.85), 0 2px 0 rgba(255,255,255,0.03) inset;
  transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.45s ease;
}
.sc-pc-wrap .pc-premium:hover {
  transform: translateY(-8px);
  box-shadow: 0 30px 60px -14px rgba(0,0,0,0.9), 0 0 0 1px rgba(246,223,160,0.25), 0 18px 50px -10px rgba(201,162,78,0.35);
}
.sc-pc-wrap .pc-premium .person-poster-wrap { aspect-ratio: 2 / 3; overflow: hidden; border-radius: 15px; background: #15171c; }
.sc-pc-wrap .pc-premium .person-poster-wrap img {
  filter: saturate(0.92) contrast(1.05);
  transition: transform 0.9s cubic-bezier(0.22, 1, 0.36, 1), filter 0.6s ease;
}
.sc-pc-wrap .pc-premium:hover .person-poster-wrap img { transform: scale(1.07); filter: saturate(1.05) contrast(1.08); }
/* Vignette + dégradé de lecture */
.sc-pc-wrap .pc-shade {
  position: absolute; inset: 0; pointer-events: none; z-index: 1;
  background:
    radial-gradient(120% 80% at 50% 30%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.45) 100%),
    linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 45%, rgba(6,7,10,0.78) 72%, rgba(6,7,10,0.97) 100%);
}
/* Reflet qui balaie la carte au survol */
.sc-pc-wrap .pc-shine {
  position: absolute; inset: -20%; z-index: 2; pointer-events: none;
  background: linear-gradient(115deg, transparent 40%, rgba(255,240,200,0.16) 50%, transparent 60%);
  transform: translateX(-60%); transition: transform 0s;
}
.sc-pc-wrap .pc-premium:hover .pc-shine { transform: translateX(60%); transition: transform 1.1s cubic-bezier(0.22, 1, 0.36, 1); }
/* Liseré intérieur façon cadre */
.sc-pc-wrap .pc-frame { position: absolute; inset: 5px; z-index: 2; pointer-events: none; border-radius: 11px; border: 1px solid rgba(246,223,160,0.12); }
.sc-pc-wrap .pc-pct {
  position: absolute; top: 13px; right: 13px; z-index: 3;
  font-family: var(--font-mono, ui-monospace, monospace); font-weight: 600; font-size: 0.72rem; letter-spacing: 0.2px;
  color: var(--gold-1); padding: 3px 8px; border-radius: 99px;
  background: rgba(14, 12, 8, 0.6); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
  border: 1px solid rgba(246,223,160,0.28);
}
.sc-pc-wrap .pc-overlay { position: absolute; left: 0; right: 0; bottom: 0; z-index: 3; padding: 0 10px 10px; }
.sc-pc-wrap .pc-role {
  font-size: 0.55rem; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase;
  color: var(--gold-2); display: flex; align-items: center; gap: 7px; margin-bottom: 5px;
}
.sc-pc-wrap .pc-role::before { content: ''; width: 10px; height: 1px; background: linear-gradient(90deg, var(--gold-1), transparent); }
.sc-pc-wrap .pc-premium .person-name {
  font-family: var(--font-serif, Georgia, serif); font-weight: 400; font-size: 0.95rem; line-height: 1.12;
  color: #fff; letter-spacing: -0.2px; white-space: normal;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
  text-shadow: 0 2px 14px rgba(0,0,0,0.7);
}
.sc-pc-wrap .pc-stats { display: flex; align-items: baseline; gap: 5px; margin-top: 6px; }
.sc-pc-wrap .pc-stats b { font-family: var(--font-serif, Georgia, serif); font-weight: 400; font-size: 1.08rem; line-height: 1; color: var(--gold-1); }
.sc-pc-wrap .pc-stats span { font-size: 0.7rem; color: rgba(229,231,235,0.62); letter-spacing: 0.02em; }
.sc-pc-wrap .pc-bar { margin-top: 10px; height: 2px; border-radius: 2px; background: rgba(255,255,255,0.1); overflow: hidden; }
.sc-pc-wrap .pc-bar i { display: block; height: 100%; border-radius: 2px; background: linear-gradient(90deg, var(--gold-3), var(--gold-2) 50%, var(--gold-1)); box-shadow: 0 0 10px rgba(246,223,160,0.55); }
.sc-pc-wrap .pc-premium.is-complete .pc-pct { color: #1a1306; background: linear-gradient(135deg, var(--gold-1), var(--gold-2)); border-color: transparent; font-weight: 700; }
.sc-pc-wrap .grid-major { gap: 12px; }
/* Bouton ☆ (admin) */
.sc-pc-wrap .pc-fav-btn {
  position: absolute; top: 8px; left: 8px; z-index: 5; width: 28px; height: 28px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center; font-size: 14px; line-height: 1; cursor: pointer;
  color: #e5e7eb; background: rgba(10,12,16,0.7); border: 1px solid rgba(255,255,255,0.18);
  backdrop-filter: blur(4px); -webkit-backdrop-filter: blur(4px); opacity: 0; transition: opacity 0.2s, transform 0.2s, background 0.2s;
}
.sc-pc-wrap .person-card:hover .pc-fav-btn, .sc-pc-wrap .pc-fav-btn.on { opacity: 1; }
.sc-pc-wrap .pc-fav-btn:hover { transform: scale(1.12); background: rgba(30,26,14,0.9); }
.sc-pc-wrap .pc-fav-btn.on { color: #f6dfa0; border-color: rgba(246,223,160,0.55); }
.sc-pc-wrap .pc-premium .pc-fav-btn { top: 12px; left: 12px; }
.sc-pc-hint { font-size: 0.78rem; color: #9ca3af; margin: 18px 0 4px; padding: 12px 14px; border: 1px dashed rgba(246,223,160,0.25); border-radius: 10px; }
@media (hover: none) { .sc-pc-wrap .pc-fav-btn { opacity: 1; } }

.sc-pc-loading { font-size: 0.75rem; color: #9ca3af; margin: 4px 0 0; }

.sc-people-tabs { display: flex; gap: 8px; padding: 1.3rem 2rem 0.9rem; }
.sc-people-tab {
  padding: 7px 18px; border-radius: 99px; border: 1px solid var(--border2);
  background: rgba(255, 255, 255, 0.03); color: var(--muted2);
  font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.16s; display: flex; align-items: center; gap: 7px;
}
.sc-people-tab:hover { color: #fff; border-color: var(--border3); }
.sc-people-tab.active { background: rgba(255, 255, 255, 0.11); color: #fff; border-color: var(--border3); }
.sc-people-count { font-family: var(--font-mono); font-size: 10.5px; background: rgba(255, 255, 255, 0.08); padding: 1px 7px; border-radius: 99px; }
.sc-empty { padding: 5rem 2rem; text-align: center; color: var(--muted2); font-size: 14px; }
.sc-empty-icon { font-size: 46px; margin-bottom: 1rem; opacity: 0.22; }

.sc-group {
  position: relative; border-radius: 12px; overflow: hidden;
  background: var(--s2); cursor: pointer;
  border: 1px solid var(--border);
  transition: transform 0.24s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.24s ease, border-color 0.24s ease;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45);
}
.sc-group:hover {
  transform: translateY(-5px) scale(1.02);
  box-shadow: 0 22px 48px rgba(0, 0, 0, 0.8);
  border-color: var(--border3);
}
.sc-group-poster-wrap { position: relative; width: 100%; overflow: hidden; background: var(--s1); aspect-ratio: 2/3; }
.sc-group-poster-wrap.square { aspect-ratio: 1/1; }
.sc-group-poster { width: 100%; height: 100%; object-fit: cover; object-position: top center; display: block; transition: transform 0.4s ease; }
.sc-group:hover .sc-group-poster { transform: scale(1.05); }
.sc-group-poster-placeholder { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; font-size: 42px; color: var(--muted); background: var(--s1); }
.sc-group-poster-wrap::after {
  content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 72%;
  background: linear-gradient(to top, rgba(7, 8, 11, 0.98) 0%, rgba(7, 8, 11, 0.65) 52%, transparent 100%);
  pointer-events: none; z-index: 1;
}
.sc-group-overlay { position: absolute; bottom: 0; left: 0; right: 0; padding: 14px 13px 12px; z-index: 2; }
.sc-group-name { font-size: 13.5px; font-weight: 800; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; line-height: 1.3; margin-bottom: 3px; }
.sc-group-count { font-family: var(--font-mono); font-size: 10.5px; color: var(--text-soft); opacity: 0.75; font-weight: 600; margin-top: 2px; }
.sc-group-meta { display: flex; align-items: center; gap: 5px; flex-wrap: wrap; margin-top: 6px; }
.sc-group-tag { font-size: 9.5px; font-weight: 700; padding: 2px 7px; border-radius: 5px; background: rgba(255, 255, 255, 0.09); color: var(--text-soft); white-space: nowrap; }
.sc-group-rating { font-family: var(--font-mono); font-size: 10px; font-weight: 700; color: #fbbf24; }

.sc-detail-card {
  cursor: pointer; border-radius: 9px; overflow: hidden;
  background: var(--s2); border: 1px solid var(--border);
  transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease;
  position: relative; box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45);
}
.sc-detail-card:hover { transform: translateY(-4px); box-shadow: 0 18px 38px rgba(0, 0, 0, 0.78); border-color: var(--border3); }
.sc-detail-card img { width: 100%; aspect-ratio: 2/3; object-fit: cover; display: block; }
.sc-detail-no-poster { width: 100%; aspect-ratio: 2/3; background: var(--s1); display: flex; align-items: center; justify-content: center; font-size: 28px; color: var(--muted); }
.sc-detail-card-title { font-size: 11.5px; font-weight: 700; padding: 7px 9px 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: #fff; }
.sc-detail-card-year { font-family: var(--font-mono); font-size: 10px; color: var(--muted2); padding: 0 9px 8px; font-weight: 500; }
.sc-detail-unavailable { opacity: 0.32; cursor: default; }
.sc-detail-unavailable:hover { transform: none !important; }
.sc-detail-lock { position: absolute; top: 6px; right: 6px; font-size: 12px; background: rgba(0,0,0,0.65); padding: 3px 5px; border-radius: 5px; }
.sc-detail-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(var(--card-w), 1fr)); gap: 12px; padding: 1.5rem 1.75rem; width: 100%; }

/* ══════════════════════════════════════════════════
   8. UTILITY MODALS & BACK TO TOP
   ══════════════════════════════════════════════════ */
#back-to-top {
  position: fixed; bottom: 26px; right: 26px; z-index: 998;
  width: 40px; height: 40px; border-radius: 50%;
  background: rgba(22, 25, 35, 0.92);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border2);
  color: #fff; font-size: 16px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  cursor: pointer; transition: all 0.2s;
  opacity: 0; pointer-events: none;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.6);
}
#back-to-top.visible { opacity: 1; pointer-events: all; }
#back-to-top:hover { background: var(--s3); border-color: var(--border3); transform: translateY(-2px); }

.btn-footer-dead {
  display: none;
  color: #fda4af;
  background: rgba(225, 29, 72, 0.14);
  border-color: rgba(225, 29, 72, 0.35);
}
.btn-footer-dead:hover {
  color: #fff;
  background: rgba(225, 29, 72, 0.26);
  border-color: rgba(225, 29, 72, 0.55);
}

.util-modal-backdrop {
  display: none; position: fixed; inset: 0;
  background: rgba(4, 5, 8, 0.85); backdrop-filter: blur(16px);
  z-index: 10000; align-items: center; justify-content: center; padding: 20px;
}
.util-modal-box {
  background: var(--s1); color: var(--text); width: 100%; max-width: 720px; max-height: 85vh;
  border-radius: 18px; border: 1px solid var(--border2);
  display: flex; flex-direction: column; overflow: hidden;
  box-shadow: 0 40px 90px rgba(0, 0, 0, 0.88);
}
.util-modal-hdr {
  padding: 18px 22px; background: var(--s2);
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 1px solid var(--border);
}
.util-modal-title { font-family: var(--font-serif); font-size: 21px; }
.util-modal-sub { color: var(--muted2); font-size: 11.5px; margin-top: 2px; }
.util-modal-actions { display: flex; align-items: center; gap: 10px; }
.util-danger-btn {
  background: rgba(239, 68, 68, 0.14); color: #f87171;
  border: 1px solid rgba(239, 68, 68, 0.35); padding: 7px 13px;
  border-radius: 8px; font-size: 11.5px; font-weight: 700; cursor: pointer;
}
.util-danger-btn:hover { background: rgba(239, 68, 68, 0.24); }
.util-close-btn { background: none; border: none; color: var(--text-soft); font-size: 20px; cursor: pointer; padding: 4px; }
.util-close-btn:hover { color: #fff; }
.util-modal-list { padding: 16px 22px; overflow-y: auto; display: flex; flex-direction: column; gap: 9px; }

/* ══════════════════════════════════════════════════
   9. FOOTER & RESPONSIVE
   ══════════════════════════════════════════════════ */
#library-view { flex: 1; }
footer {
  position: relative; z-index: 1; margin-top: auto;
  padding: 1.1rem 1.75rem; border-top: 1px solid var(--border);
  display: flex; gap: 8px; flex-wrap: wrap; align-items: center;
  background: rgba(11, 13, 18, 0.6);
}
.btn-footer {
  padding: 6px 13px; background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--border); border-radius: 8px;
  color: var(--text-soft); font-size: 11px; font-weight: 700; cursor: pointer;
  transition: all 0.16s; letter-spacing: 0.4px; text-transform: uppercase;
}
/* Fenêtre de connexion admin */
.login-modal { width: 360px; max-width: calc(100vw - 32px); }
.login-title { font-family: var(--font-serif); font-size: 20px; color: #fff; margin-bottom: 1rem; }
.login-label { display: block; font-size: 11px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted2); margin: 0.8rem 0 0.35rem; }
.login-input { width: 100%; padding: 10px 12px; background: var(--s2); border: 1px solid var(--border2); border-radius: 9px; color: #fff; font-size: 14px; outline: none; }
.login-input:focus { border-color: var(--accent-border); }
.login-error { min-height: 18px; margin-top: 0.7rem; font-size: 12.5px; color: #f87171; }

/* Outils d'administration : masqués tant que le mot de passe admin n'est pas saisi */
body:not(.is-admin) .admin-tool { display: none !important; }

.btn-footer:hover { border-color: var(--border2); color: #fff; background: rgba(255, 255, 255, 0.07); }

@media (max-width: 1260px) {
  .filter-bar { padding: 0 1rem; overflow-x: auto; }
  .filter-bar::before { display: none; }
  .popular-section { padding: 1.35rem 1.25rem 2.25rem; grid-template-columns: minmax(0, 1fr) 260px; gap: 20px; }
  .popular-grid { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
  .popular-grid-recent .popular-card:nth-child(n+9) { display: none; }
}
@media (max-width: 900px) {
  .popular-section { grid-template-columns: 1fr; }
  .popular-right { display: none; }
  .popular-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
  .popular-grid-recent .popular-card:nth-child(n+9) { display: none; }
}
@media (max-width: 768px) {
  header { padding: 0 1rem; height: 54px; flex-wrap: nowrap; gap: 8px; }
  .sc-page, .sc-detail-page { top: 54px; }
  .logo-name { font-size: 19px; }
  .search-wrap, .sync-badge, .btn-ghost, .btn-random, .hdr-nav { display: none; }
  .hdr-right { gap: 6px; }
  .mobile-menu-btn {
    display: flex; align-items: center; justify-content: center;
    width: 34px; height: 34px; background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--border2); border-radius: 8px;
    color: #fff; font-size: 16px; cursor: pointer; flex-shrink: 0;
  }
  .mobile-nav-drawer {
    display: none; position: fixed; top: 54px; left: 0; right: 0;
    background: rgba(13, 15, 20, 0.98); backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border2);
    z-index: 200; padding: 14px 16px; flex-direction: column; gap: 5px;
  }
  .mobile-nav-drawer.open { display: flex; }
  .mobile-nav-drawer .lbd-nav-link {
    display: block; padding: 10px 14px; border-radius: 8px; height: auto;
    font-size: 13.5px; font-weight: 700; color: var(--text-soft); text-align: left; width: 100%;
    border-bottom: none;
  }
  .mobile-nav-drawer .lbd-nav-link.active { color: var(--emerald); background: var(--emerald-soft); }
  .mobile-search-bar {
    width: 100%; background: rgba(255, 255, 255, 0.06); border: 1px solid var(--border2);
    border-radius: 9px; color: #fff; padding: 10px 14px;
    font-size: 14px; outline: none; margin-bottom: 6px;
  }
  .filter-bar { padding: 0 0.8rem; top: 54px; height: 42px; gap: 3px; overflow-x: auto; }
  .filter-bar::before, .bar-sep { display: none; }
  .grid { grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .content { padding: 0.8rem 0.9rem 5rem; }
  .lbd-list-banner { margin: 0.75rem 0.9rem 0; padding: 10px 13px; gap: 10px; }
  .lbd-banner-sub { display: none; }
  .lbd-banner-title { font-size: 12px; }
  .lbd-banner-cta { padding: 6px 10px; font-size: 10px; }
  .results-bar { padding: 0.6rem 0.9rem 0; }
  .popular-section { padding: 1rem 0.9rem 2rem; }
  .popular-left { gap: 20px; }
  .popular-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 9px; }
  .popular-grid-recent .popular-card:nth-child(n+10) { display: none; }
  #back-bar { padding: 8px 0.9rem; top: 96px; }
  .modal {
    border-radius: 20px 20px 0 0; position: fixed;
    bottom: 0; left: 0; right: 0; width: 100%; max-width: 100%; max-height: 92vh;
    padding: 1.6rem 1.2rem 2rem; overflow-y: auto;
    animation: modal-up-mob 0.25s cubic-bezier(0.32, 0.72, 0, 1);
  }
  .modal::before {
    content: ''; display: block; width: 40px; height: 4px;
    background: rgba(255, 255, 255, 0.22); border-radius: 99px; margin: -0.7rem auto 1rem;
  }
  @keyframes modal-up-mob { from { transform: translateY(100%); } to { transform: none; } }
  .mbg { padding: 0; }
  .mbg.open { align-items: flex-end; }
  .dmod { width: 100%; }
  .detail-body { flex-direction: column; align-items: center; text-align: center; gap: 1rem; }
  .detail-poster-wrap img { width: 125px; }
  .detail-no-poster { width: 125px; height: 188px; }
  .detail-title { font-size: 20px; }
  .detail-btns, .detail-tags, .detail-badges { justify-content: center; flex-wrap: wrap; gap: 6px; }
  .modal-actions { flex-wrap: wrap; gap: 8px; }
  .sc-header { padding: 8px 1rem; gap: 8px; flex-wrap: wrap; height: auto; min-height: 54px; }
  .sc-title { font-size: 16px; }
  .sc-search-wrap { order: 3; flex: 1 1 100%; max-width: 100%; margin-bottom: 4px; }
  .sc-tabs-bar { margin-left: 0; }
  .sc-section-grid { grid-template-columns: repeat(2, 1fr) !important; gap: 10px; padding: 0 0.9rem 1rem; }
  .sc-people-tabs { padding: 0.9rem 0.9rem 0.5rem; gap: 6px; }
  .sc-detail-grid { grid-template-columns: repeat(3, 1fr) !important; gap: 8px; padding: 1rem 0.9rem; }
  footer { padding: 0.9rem 1rem 5rem; justify-content: center; flex-wrap: wrap; gap: 7px; }
}
@media (max-width: 480px) {
  .count-badge { display: none; }
  .grid { grid-template-columns: repeat(3, 1fr); gap: 6px; }
  .btn-add { font-size: 11.5px; padding: 6px 12px; }
}
</style>
</head>
<body>

<!-- LOADING SCREEN -->
<div id="loading-screen" class="loading-screen">
  <div class="loading-logo">Ciné<em>Vault</em></div>
  <div class="loading-bar"><div class="loading-bar-inner"></div></div>
</div>

<!-- HEADER -->
<header>
  <div class="logo" onclick="closeSmartCollections();goHome();" title="Retour à l'accueil">
    <div class="logo-name">Ciné<em>Vault</em></div>
  </div>
  <nav class="lbd-nav hdr-nav">
    <button class="lbd-nav-link" data-nav="films" onclick="navTo('films')">Films</button>
    <button class="lbd-nav-link" data-nav="tv" onclick="navTo('tv')">Séries</button>
    <button class="lbd-nav-link" data-nav="collections" onclick="navTo('collections')">Collections</button>
    <button class="lbd-nav-link" data-nav="sagas" onclick="navTo('sagas')">Sagas</button>
  </nav>
  <div class="search-wrap" id="search-wrap">
    <span class="search-icon">🔍</span>
    <input class="search-input" type="text" id="sb" placeholder="Rechercher un film, une série, un genre…" oninput="onHeaderSearch(this.value)">
  </div>
  <div class="hdr-right">
    <div class="sync-badge">
      <div class="sync-dot" id="sdot"></div>
      <span id="slbl">...</span>
    </div>
    <span class="count-badge" id="tc">0</span>
    <button class="btn-random" onclick="openRandom()" title="Film aléatoire">🎲</button>
    <button class="btn-ghost" id="admin-lock-btn" onclick="toggleAdmin()" title="Mode admin">🔒</button>
    <button class="btn-add admin-only" onclick="openModal()" style="display:none">+ Ajouter</button>
    <button class="mobile-menu-btn" onclick="toggleMobileMenu()" id="mobile-menu-btn" style="display:none">☰</button>
  </div>
</header>

<!-- MOBILE NAV DRAWER -->
<div class="mobile-nav-drawer" id="mobile-nav-drawer">
  <input class="mobile-search-bar" type="text" placeholder="🔍 Rechercher..." oninput="document.getElementById('sb').value=this.value;onHeaderSearch(this.value);">
  <button class="lbd-nav-link" data-nav="films" onclick="navTo('films');closeMobileMenu()">🎬 Films</button>
  <button class="lbd-nav-link" data-nav="tv" onclick="navTo('tv');closeMobileMenu()">📺 Séries</button>
  <button class="lbd-nav-link" data-nav="collections" onclick="navTo('collections');closeMobileMenu()">🎭 Collections</button>
  <button class="lbd-nav-link" data-nav="sagas" onclick="navTo('sagas');closeMobileMenu()">⚡ Sagas</button>
</div>

<!-- FILTER BAR -->
<div class="filter-bar">
  <button class="chip active" data-q="" onclick="setFilter('',this)">Tout <span class="chip-count" id="cnt-all"></span></button>
  <div class="bar-sep"></div>
  <button class="chip" data-q="4kr" onclick="setFilter('4kr',this)">💎 4K Remux <span class="chip-count" id="cnt-4kr"></span></button>
  <button class="chip" data-q="4kl" onclick="setFilter('4kl',this)">✨ 4K Light <span class="chip-count" id="cnt-4kl"></span></button>
  <button class="chip" data-q="1r"  onclick="setFilter('1r',this)">🍀 1080p Remux <span class="chip-count" id="cnt-1r"></span></button>
  <button class="chip" data-q="1l"  onclick="setFilter('1l',this)">🎬 1080p Light <span class="chip-count" id="cnt-1l"></span></button>
  <div class="bar-sep"></div>

  <button class="chip" id="wl-chip" style="display:none" onclick="toggleWatchlistOnly()" title="Films de ma watchlist Letterboxd que j'ai déjà">🎞 Ma watchlist <span class="chip-count" id="cnt-wl"></span></button>

  <!-- Année -->
  <div class="dd-wrap">
    <button class="dd-btn" id="dd-annee-btn" onclick="toggleDD('annee')">
      Année <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
    </button>
    <div class="dd-menu" id="dd-annee" style="min-width:195px;">
      <a onclick="pickYear('')" class="active" id="dd-y-all">Toutes les années</a>
      <div class="dd-divider"></div>
      <div class="dd-section-label">Ères</div>
      <a onclick="pickYear('era-classic')">🎞 Classic Era <span class="dd-sub">1900–1949</span></a>
      <a onclick="pickYear('era-golden')">✨ Golden Age <span class="dd-sub">1950–1999</span></a>
      <a onclick="pickYear('era-modern')">🔥 Modern Era <span class="dd-sub">2000+</span></a>
      <div class="dd-divider"></div>
      <div class="dd-section-label">Décennies</div>
      <a onclick="pickYear('2020s')">2020s</a>
      <a onclick="pickYear('2010s')">2010s</a>
      <a onclick="pickYear('2000s')">2000s</a>
      <a onclick="pickYear('1990s')">1990s</a>
      <a onclick="pickYear('1980s')">1980s</a>
      <a onclick="pickYear('1970s')">1970s</a>
      <a onclick="pickYear('1960s')">1960s</a>
      <a onclick="pickYear('1950s')">1950s</a>
    </div>
  </div>

  <!-- Note -->
  <div class="dd-wrap">
    <button class="dd-btn" id="dd-note-btn" onclick="toggleDD('note')">
      Note <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
    </button>
    <div class="dd-menu" id="dd-note" style="min-width:185px;">
      <a onclick="pickNote('')" class="active" id="dd-n-all">Toutes les notes</a>
      <div class="dd-divider"></div>
      <a onclick="pickNote('9')">⭐ 9+ <span class="dd-sub">Exceptionnel</span></a>
      <a onclick="pickNote('8')">⭐ 8+ <span class="dd-sub">Excellent</span></a>
      <a onclick="pickNote('7')">⭐ 7+ <span class="dd-sub">Très bon</span></a>
      <a onclick="pickNote('6')">⭐ 6+ <span class="dd-sub">Bon</span></a>
      <a onclick="pickNote('0-5')">⭐ &lt;5 <span class="dd-sub">Passable</span></a>
    </div>
  </div>

  <!-- Genre -->
  <div class="dd-wrap">
    <button class="dd-btn" id="dd-genre-btn" onclick="toggleDD('genre')">
      Genre <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>
    </button>
    <div class="dd-menu" id="dd-genre" style="min-width:185px;max-height:330px;overflow-y:auto;">
      <a onclick="pickGenre('')" class="active" id="dd-g-all">Tous les genres</a>
      <div class="dd-divider"></div>
      <a onclick="pickGenre('Action')">Action</a>
      <a onclick="pickGenre('Aventure')">Aventure</a>
      <a onclick="pickGenre('Animation')">Animation</a>
      <a onclick="pickGenre('Comédie')">Comédie</a>
      <a onclick="pickGenre('Crime')">Crime</a>
      <a onclick="pickGenre('Documentaire')">Documentaire</a>
      <a onclick="pickGenre('Drame')">Drame</a>
      <a onclick="pickGenre('Familial')">Familial</a>
      <a onclick="pickGenre('Fantastique')">Fantastique</a>
      <a onclick="pickGenre('Histoire')">Histoire</a>
      <a onclick="pickGenre('Horreur')">Horreur</a>
      <a onclick="pickGenre('Musique')">Musique</a>
      <a onclick="pickGenre('Mystère')">Mystère</a>
      <a onclick="pickGenre('Romance')">Romance</a>
      <a onclick="pickGenre('Science-Fiction')">Science-Fiction</a>
      <a onclick="pickGenre('Thriller')">Thriller</a>
      <a onclick="pickGenre('Guerre')">Guerre</a>
      <a onclick="pickGenre('Western')">Western</a>
    </div>
  </div>

  <div class="bar-sep"></div>
  <select class="bar-select" id="sort-sel" onchange="setSort(this.value)">
    <option value="added">📅 Date ajout</option>
    <option value="alpha">🔤 A → Z</option>
    <option value="date">🗓 Date sortie</option>
    <option value="pop" selected>🔥 Popularité</option>
    <option value="dur">⏱ Durée</option>
    <option value="note">⭐ Note</option>
  </select>
  <button class="bar-select" id="sort-dir-btn" onclick="toggleSortDir()" title="Inverser l'ordre" style="cursor:pointer;font-size:13px;margin-left:4px;padding:0 9px;">↓</button>
</div>

<!-- BACK BAR (VUE BIBLIOTHÈQUE) -->
<div id="back-bar">
  <button class="back-btn" onclick="goHome()">← Accueil</button>
  <span class="back-bar-title">Bibliothèque</span>
</div>

<!-- VUE ACCUEIL -->
<div id="home-view">
  <div class="popular-section" id="popular-section"></div>
</div>

<!-- VUE BIBLIOTHÈQUE -->
<div id="library-view" style="display:none;">
  <div class="genre-bar" id="genre-bar" style="display:none;"></div>
  <div class="genre-active-bar" id="active-genre-bar"></div>
  <a id="lbd-films-banner" class="lbd-list-banner" href="https://letterboxd.com/poetita/list/https-aspitas21githubio-movie-database/" target="_blank" rel="noopener noreferrer">
    <div class="lbd-banner-left">
      <div class="lbd-banner-dots" aria-hidden="true"><span></span><span></span><span></span></div>
      <div class="lbd-banner-text">
        <div class="lbd-banner-title">Catalogue complet sur <span>Letterboxd</span></div>
        <div class="lbd-banner-sub">Consulte, trie et suis toute la liste des films directement sur Letterboxd</div>
      </div>
    </div>
    <span class="lbd-banner-cta">Voir la liste ↗</span>
  </a>
  <div class="results-bar" id="results-bar"><span class="results-label" id="rlabel"></span></div>
  <div class="content" id="ct"></div>
</div>

<!-- RETOUR EN HAUT -->
<button id="back-to-top" onclick="window.scrollTo({top:0,behavior:'smooth'})" title="Retour en haut">↑</button>

<!-- FOOTER -->
<footer class="admin-tool">
  <button class="btn-footer" onclick="exportData()">⬇ Exporter JSON</button>
  <button class="btn-footer" onclick="document.getElementById('import-file').click()">⬆ Importer JSON</button>
  <input type="file" id="import-file" accept=".json" style="display:none" onchange="importData(event)">
  <button class="btn-footer" style="color:#00e0a6;border-color:rgba(0,224,166,0.25)" onclick="exportLetterboxd()">🎞 Letterboxd CSV</button>
  <button class="btn-footer admin-tool" style="color:#00e0a6;border-color:rgba(0,224,166,0.25)" onclick="openWatchlistModal()">🎞 Ma watchlist</button>
  <button class="btn-footer" style="color:#60a5fa;border-color:rgba(96,165,250,0.25)" onclick="syncPopularity()" id="sync-pop-btn">📈 Sync Popularité</button>
  <div style="margin-left:auto;display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
    <button id="dead-links-widget" class="btn-footer btn-footer-dead" onclick="document.getElementById('dead-links-modal').style.display='flex'">
      ⚠️ <span id="dead-links-count">0</span> lien(s) expiré(s)
    </button>
    <button id="dupes-widget" class="btn-footer" onclick="openDupesModal()">
      🧹 Doublons
    </button>
  </div>
</footer>
<div class="ver-tag">CinéVault v5.4</div>

<!-- ═══ FILMOGRAPHIE MODAL (ACTORS STANDALONE) ═══ -->
<div class="mbg" id="fmod">
  <div class="modal fmod">
    <div class="modal-title">🎭 Importer une filmographie</div>
    <div class="field">
      <label>Acteur / Réalisateur</label>
      <div class="field-row">
        <input type="text" id="filmo-search" placeholder="ex: Robert De Niro, Christopher Nolan..."/>
        <button class="sbtn" onclick="searchFilmo()">🔍 Chercher</button>
      </div>
      <div class="status-msg" id="filmo-status"></div>
    </div>
    <div id="filmo-quality-field" style="display:none;" class="field">
      <label>Qualité par défaut</label>
      <select id="filmo-qual">
        <option value="4kr">💎 4K Remux</option>
        <option value="4kl">✨ 4K Light</option>
        <option value="1r" selected>🍀 1080p Remux</option>
        <option value="1l">🎬 1080p Light</option>
      </select>
    </div>
    <div id="filmo-bar" class="fmod-bar" style="display:none;">
      <span class="fmod-count" id="filmo-count"><strong>0</strong> sélectionnés</span>
      <button class="fmod-btn" onclick="filmoToggleAll()">Tout sélectionner</button>
      <button class="fmod-btn" onclick="filmoDeselectExisting()" style="color:#fbbf24;border-color:rgba(251,191,36,0.25)">Décocher existants</button>
    </div>
    <div id="filmo-grid" class="fmod-grid"></div>
    <div class="modal-actions" style="margin-top:1.2rem">
      <button class="btn-cancel" onclick="closeFilmo()">Annuler</button>
      <div class="modal-actions-right">
        <button class="btn-save" id="filmo-import-btn" style="display:none;" onclick="importFilmo()">⬇ Importer la sélection</button>
      </div>
    </div>
  </div>
</div>

<!-- ═══ ADD / EDIT MODAL ═══ -->
<div class="mbg" id="modal">
  <div class="modal">
    <div class="modal-title" id="modal-title">Ajouter</div>

    <div class="field">
      <label>Type</label>
      <div style="display:flex;gap:8px;flex-wrap:wrap;">
        <button class="type-btn active" id="type-movie"      onclick="setType('movie')">🎬 Film</button>
        <button class="type-btn"        id="type-tv"         onclick="setType('tv')">📺 Série</button>
        <button class="type-btn"        id="type-collection" onclick="setType('collection')">🎞 Collection</button>
        <button class="type-btn"        id="type-saga"       onclick="setType('saga')">⚡ Saga</button>
      </div>
    </div>

    <div class="field">
      <label id="search-label">Titre du film</label>
      <div class="field-row">
        <input type="text" id="ititle" placeholder="ex: Dune, Oppenheimer..."/>
        <button class="sbtn" onclick="searchPosters()">🔍 Chercher</button>
      </div>
      <div class="status-msg" id="status"></div>

      <div class="current-poster-wrap" id="current-poster-wrap">
        <div class="current-poster-label">Poster actuel</div>
        <div class="current-poster-inner">
          <img id="current-poster-img" src="" class="current-poster-img" alt="poster">
          <div class="current-poster-actions">
            <span class="current-poster-hint">Cherche un nouveau titre ou colle une URL</span>
            <button class="btn-remove-poster" onclick="clearPoster()">✕ Supprimer</button>
          </div>
        </div>
      </div>

      <div class="poster-url-row">
        <input type="text" id="iposterurl" placeholder="Ou colle une URL d'image directement..." oninput="applyPosterUrl(this.value)"/>
      </div>

      <div class="posters-row" id="posters"></div>
      <div class="genre-preview" id="gprev"></div>
    </div>

    <div class="field" id="links-field">
      <label>Lien(s)</label>
      <div id="links-container"></div>
      <button class="btn-add-link" onclick="addLinkRow()">+ Ajouter un lien</button>
    </div>

    <div class="field">
      <label>Qualité</label>
      <select id="iqual">
        <option value="4kr">💎 4K Remux</option>
        <option value="4kl">✨ 4K Light</option>
        <option value="1r">🍀 1080p Remux</option>
        <option value="1l">🎬 1080p Light</option>
      </select>
    </div>

    <!-- SAGA section -->
    <div id="saga-poster-section" style="display:none;" class="field">
      <label>Poster depuis la saga</label>
      <button type="button" id="loadSagaPostersBtn" class="sbtn" style="margin-bottom:10px;">📀 Charger les posters de la saga</button>
      <div id="saga-posters-grid" class="saga-posters-grid"></div>
    </div>

    <!-- SAGA FILMOGRAPHY section -->
    <div id="saga-filmography-section" style="display:none;" class="field">
      <div class="collection-import-hint">
        💡 Les films de la saga seront importés avec le lien que tu choisis ci-dessous.
      </div>
      <div id="saga-link-picker" class="link-picker-wrap" style="margin-bottom:10px;">
        <div class="link-picker-none">Aucun lien ajouté. Ajoute d'abord des liens dans le champ "Lien(s)" ci-dessus.</div>
      </div>
      <button type="button" id="loadSagaFilmsBtn" class="sbtn" style="width:100%;margin-bottom:10px;">🎬 Charger les films de la saga</button>
      <div id="saga-filmography-list" class="filmography-list"></div>
      <button type="button" id="importSelectedSagaFilmsBtn" class="btn-import-selected">⬇ Importer les films sélectionnés</button>
    </div>

    <!-- COLLECTION section -->
    <div id="collection-filmography-section" style="display:none;" class="field">
      <div class="collection-import-hint">
        💡 Les liens ajoutés ci-dessus seront proposés à l'import. Tu pourras choisir lequel attacher à chaque film.
      </div>
      <div id="collection-link-picker" class="link-picker-wrap" style="margin-bottom:10px;">
        <div class="link-picker-none">Aucun lien ajouté. Ajoute d'abord des liens dans le champ "Lien(s)" ci-dessus.</div>
      </div>
      <button type="button" id="loadFilmographyBtn" class="sbtn" style="width:100%;margin-bottom:10px;">🎭 Charger la filmographie</button>
      <div id="filmography-list" class="filmography-list"></div>
      <button type="button" id="importSelectedFilmsBtn" class="btn-import-selected">⬇ Importer les films sélectionnés</button>
    </div>

    <!-- Actions -->
    <div class="modal-actions" id="mact">
      <div class="modal-actions-right" style="margin-left:auto">
        <button class="btn-cancel" onclick="closeModal()">Annuler</button>
        <button class="btn-save" onclick="saveMovie()">Ajouter</button>
      </div>
    </div>
  </div>
</div>

<!-- ═══ SMART COLLECTIONS & SAGAS PAGE ═══ -->
<div id="sc-page" class="sc-page">
  <div class="sc-header">
    <button class="sc-back-btn" onclick="closeSmartCollections()">← Retour</button>
    <div class="sc-title">CinéVault <em>Collections</em></div>
    <button class="sc-enrich-btn admin-tool" onclick="startEnrich()" id="enrich-btn">🔄 Enrichir</button>
    <div id="sc-tabs" class="sc-tabs-bar"></div>
  </div>
  <div class="sc-body">
    <div id="enrich-bar" class="enrich-bar" style="display:none;margin:1.2rem 2rem 0;">
      <div class="enrich-bar-top">
        <span class="enrich-bar-label">🔄 Enrichissement bibliothèque</span>
        <span id="enrich-status" class="enrich-bar-status">—</span>
      </div>
      <div class="enrich-bar-track"><div id="enrich-progress" class="enrich-bar-fill"></div></div>
      <div id="enrich-detail" class="enrich-bar-detail">Prêt.</div>
    </div>
    <div id="sc-tab-actors" class="sc-tab-panel"></div>
    <div id="sc-tab-sagas" class="sc-tab-panel" style="display:none;"></div>
  </div>
</div>

<!-- ═══ SC DETAIL PAGE ═══ -->
<div id="sc-detail-page" class="sc-detail-page">
  <div class="sc-header">
    <button class="sc-back-btn" onclick="closeScDetail()">← Retour</button>
    <img id="sc-detail-poster" src="" class="sc-detail-hdr-poster" style="display:none;">
    <div id="sc-detail-title" class="sc-detail-hdr-title"></div>
  </div>
  <div class="sc-detail-body">
    <div id="sc-detail-grid" class="sc-detail-grid"></div>
  </div>
</div>

<!-- ═══ DETAIL MODAL ═══ -->
<div class="mbg" id="dmod"><div class="modal dmod" id="dcont"></div></div>

<!-- ═══ RANDOM MODAL ═══ -->
<div class="mbg" id="rmod"><div class="modal rmod" id="rcont"></div></div>

<!-- ═══ MODAL ALERTE LIENS MORTS ═══ -->

<div id="dead-links-modal" class="util-modal-backdrop">
  <div class="util-modal-box">
    <div class="util-modal-hdr">
      <div>
        <div class="util-modal-title">🚨 Liens expirés à remplacer</div>
        <div id="dead-links-date" class="util-modal-sub"></div>
      </div>
      <div class="util-modal-actions">
        <button class="util-danger-btn" onclick="removeAllDeadLinks(this)">🗑 Tout supprimer</button>
        <button class="util-close-btn" onclick="document.getElementById('dead-links-modal').style.display='none'">✕</button>
      </div>
    </div>
    <div id="dead-links-list" class="util-modal-list"></div>
  </div>
</div>

<!-- ═══ MODAL WATCHLIST LETTERBOXD ═══ -->
<div id="wl-modal" class="util-modal-backdrop">
  <div class="util-modal-box">
    <div class="util-modal-hdr">
      <div>
        <div class="util-modal-title">🎞 Ma watchlist Letterboxd</div>
        <div id="wl-sub" class="util-modal-sub"></div>
      </div>
      <div class="util-modal-actions">
        <button class="util-danger-btn" id="wl-clear-btn" style="display:none;" onclick="clearWatchlist()">🗑 Retirer</button>
        <button class="util-close-btn" onclick="document.getElementById('wl-modal').style.display='none'">✕</button>
      </div>
    </div>
    <div id="wl-body" class="util-modal-list"></div>
    <input type="file" id="wl-file" accept=".csv,text/csv" style="display:none" onchange="importWatchlist(this)">
  </div>
</div>

<!-- ═══ MODAL SUPPRESSION VRAIS DOUBLONS ═══ -->

<div id="dupes-modal" class="util-modal-backdrop">
  <div class="util-modal-box">
    <div class="util-modal-hdr">
      <div>
        <div class="util-modal-title">🧹 Vrais doublons détectés</div>
        <div id="dupes-subtitle" class="util-modal-sub">Critère : même affiche + même lien</div>
      </div>
      <div class="util-modal-actions">
        <button id="dupes-delete-all-btn" class="util-danger-btn" style="display:none;" onclick="deleteAllTrueDupes(this)">
          🗑 Supprimer les doublons
        </button>
        <button class="util-close-btn" onclick="document.getElementById('dupes-modal').style.display='none'">✕</button>
      </div>
    </div>
    <div id="dupes-list" class="util-modal-list"></div>
  </div>
</div>

<script>
// ══════════════════════════════════════════════════
//  CONFIGURATION
// ══════════════════════════════════════════════════
const SU = 'https://dnzrpvyeiyxplrcomsuo.supabase.co';
// Clé PUBLIQUE (publishable) : faite pour être visible. La sécurité vient des règles RLS de Supabase.
const SK = 'sb_publishable_xQ7sFvWkvQnrflE1ZZUzmQ_BxRRro3I';
// Seul ce compte Supabase peut modifier la base (voir les règles RLS)
const ADMIN_UID = '03cfbbef-135f-408b-bedb-3bc0f56c4a86';
const TK = '4dc76b66e8b41dd652e56c6cc3a425ab';
// En-têtes Supabase : « Authorization » n'est ajouté qu'une fois connecté (jeton de session)
const H  = { 'Content-Type': 'application/json', 'apikey': SK };

const QLABEL = { '4kr': '4K Remux', '4kl': '4K Light', '1r': '1080p Remux', '1l': '1080p Light' };
const QICON  = { '4kr': '💎', '4kl': '✨', '1r': '🍀', '1l': '🎬' };

const BG_GLOWS = {
  '':    'radial-gradient(ellipse,rgba(100,80,220,0.07) 0%,transparent 70%)',
  '4kr': 'radial-gradient(ellipse,rgba(192,132,252,0.1) 0%,transparent 70%)',
  '4kl': 'radial-gradient(ellipse,rgba(74,222,128,0.08) 0%,transparent 70%)',
  '1r':  'radial-gradient(ellipse,rgba(56,189,248,0.09) 0%,transparent 70%)',
  '1l':  'radial-gradient(ellipse,rgba(251,146,60,0.08) 0%,transparent 70%)'
};

// ── STATE ─────────────────────────────────────────
let movies    = [];
let selPoster = '';
let srt       = 'pop';
let meta      = {};
let editIdx   = -1;
let mediaType = 'movie';
let mediaFilt = '';
let filts     = new Set();
let sortDir   = 1;
let genreInc  = new Set();
let genreExc  = new Set();

// Filmographie standalone
let filmoResults = [];
let filmoSel     = new Set();

// Collection inline filmography
let currentFilmography = [];
let currentSagaFilmography = [];
  
// ══════════════════════════════════════════════════
//  HELPERS
// ══════════════════════════════════════════════════
function ss(s, l) {
  document.getElementById('sdot').className = 'sync-dot ' + s;
  document.getElementById('slbl').textContent = l;
}

function fmt(m) {
  if (!m) return '';
  return Math.floor(m / 60) + 'h' + String(m % 60).padStart(2, '0');
}

function setSort(s)      { srt = s; render(); }
function toggleSortDir() {
  sortDir *= -1;
  document.getElementById('sort-dir-btn').textContent = sortDir === 1 ? '↓' : '↑';
  render();
}

function setMediaFilter(t) {
  mediaFilt = t;
  render();
}

// Onglet du menu souligné : uniquement celui sur lequel on a cliqué (aucun à l'arrivée)
function setNavActive(key) {
  document.querySelectorAll('.lbd-nav-link[data-nav]').forEach(btn => {
    btn.classList.toggle('active', !!key && btn.dataset.nav === key);
  });
}

function navTo(key) {
  const detail = document.getElementById('sc-detail-page');
  if (detail) detail.style.display = 'none';
  if (key === 'films' || key === 'tv') {
    setMediaFilter(key === 'tv' ? 'tv' : '');
    closeSmartCollections();
    showAllFilms();
  } else if (key === 'collections' || key === 'sagas') {
    openSmartCollections();
    switchScTab(key === 'sagas' ? 'sagas' : 'actors');
  }
  setNavActive(key);
  window.scrollTo({ top: 0 });
}

function setFilter(f, btn) {
  if (f === '') {
    filts.clear(); wlOnly = false;
    document.querySelectorAll('.chip').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    document.documentElement.style.setProperty('--bg-glow', BG_GLOWS['']);
  } else {
    document.querySelector('.chip[data-q=""]').classList.remove('active');
    if (filts.has(f)) { filts.delete(f); btn.classList.remove('active'); }
    else              { filts.add(f);    btn.classList.add('active'); }
    if (filts.size === 0) {
      document.querySelector('.chip[data-q=""]').classList.add('active');
      document.documentElement.style.setProperty('--bg-glow', BG_GLOWS['']);
    } else {
      const last = [...filts][filts.size - 1];
      document.documentElement.style.setProperty('--bg-glow', BG_GLOWS[last] || BG_GLOWS['']);
    }
  }
  if (filts.size > 0) showAllFilms();
  render();
}

function toggleGenre(g) {
  if (!genreInc.has(g) && !genreExc.has(g)) genreInc.add(g);
  else if (genreInc.has(g)) { genreInc.delete(g); genreExc.add(g); }
  else genreExc.delete(g);
  if (genreInc.size > 0 || genreExc.size > 0) showAllFilms();
  render();
}
function clearGenres() { genreInc.clear(); genreExc.clear(); render(); }

function sorted(list) {
  const a = [...list];
  const d = sortDir;
  if (srt === 'alpha')  return a.sort((x,y) => d * x.title.localeCompare(y.title));
  if (srt === 'date')   return a.sort((x,y) => d * ((y.release_date||'').localeCompare(x.release_date||'')));
  if (srt === 'pop')    return a.sort((x,y) => d * ((y.popularity||0) - (x.popularity||0)));
  if (srt === 'dur')    return a.sort((x,y) => d * ((y.runtime||0) - (x.runtime||0)));
  if (srt === 'note')   return a.sort((x,y) => d * ((y.vote_average||0) - (x.vote_average||0)));
  if (srt === 'added')  return d === 1 ? a : a.reverse();
  return a;
}

// ══════════════════════════════════════════════════
//  GENRE BAR
// ══════════════════════════════════════════════════
function updGenres() { updateActiveGenreBar();
  const all = new Set();
  movies.forEach(m => (m.tags || []).forEach(t => all.add(t)));
  const bar = document.getElementById('genre-bar');
  bar.innerHTML = '';
  if (!all.size) return;
  const hasFilter = genreInc.size > 0 || genreExc.size > 0;
  const hint = document.createElement('span');
  hint.className = 'genre-hint';
  hint.textContent = hasFilter ? '🎭' : 'Genre :';
  bar.appendChild(hint);
  if (hasFilter) {
    const clr = document.createElement('button');
    clr.className = 'genre-clear'; clr.textContent = 'Effacer';
    clr.onclick = clearGenres;
    bar.appendChild(clr);
  }
  [...all].sort().forEach(g => {
    const chip = document.createElement('button');
    chip.className = 'gchip';
    if (genreInc.has(g)) chip.classList.add('inc');
    if (genreExc.has(g)) chip.classList.add('exc');
    chip.textContent = (genreInc.has(g) ? '✓ ' : genreExc.has(g) ? '✕ ' : '') + g;
    chip.onclick = () => toggleGenre(g);
    bar.appendChild(chip);
  });
}

// ══════════════════════════════════════════════════
//  COUNTS
// ══════════════════════════════════════════════════
function updCounts() {
  document.getElementById('cnt-all').textContent = movies.length;
  ['4kr','4kl','1r','1l'].forEach(q => {
    const el = document.getElementById('cnt-' + q);
    if (el) el.textContent = movies.filter(m => m.quality === q).length;
  });
  const ids = { movie: 'cnt-movie', tv: 'cnt-tv', collection: 'cnt-col', saga: 'cnt-saga' };
  Object.entries(ids).forEach(([type, id]) => {
    const el = document.getElementById(id);
    if (el) el.textContent = movies.filter(m => (m.media_type||'movie') === type).length;
  });
}

// ══════════════════════════════════════════════════
//  POPULAR SHOWCASE
// ══════════════════════════════════════════════════
function renderRecent() {
  const sec = document.getElementById('popular-section');
  if (!sec) return;
  if (filts.size > 0 || genreInc.size > 0 || genreExc.size > 0 || mediaFilt || document.getElementById('sb').value.trim() || activeYearFilter || activeNoteFilter || activeGenreDD) {
    sec.style.display = 'none'; return;
  }
  const pool = [...movies].filter(m => !m.media_type || m.media_type === 'movie');
  if (!pool.length) { sec.style.display = 'none'; return; }
  sec.style.display = '';

  // Dédupliquer par tmdb_id — garder 1 exemplaire par film
  const seenIds = new Set();
  const poolUniq = pool.filter(m => {
    const key = m.tmdb_id || m.title;
    if (seenIds.has(key)) return false;
    seenIds.add(key); return true;
  });

  const last100  = poolUniq.slice(-100);
  const recent10 = [...last100].sort((a,b) => (b.popularity||0) - (a.popularity||0)).slice(0, 10);
  const top10 = [...poolUniq].sort((a,b) => (b.popularity||0) - (a.popularity||0)).slice(0, 10);

  const renderCard = (m) => {
    const idx = movies.indexOf(m);
    const year = m.release_date ? m.release_date.slice(0,4) : '';
    const rating = m.imdb_rating || m.vote_average;
    const icon = m.media_type === 'tv' ? '📺' : '🎬';
    const qi = QICON[m.quality] || '';
    return '<div class="popular-card" onclick="openDetail(event,'+idx+')">'
      + (m.poster ? '<img src="'+m.poster+'" loading="lazy" alt="'+escapeHtml(m.title)+'">' : '<div class="popular-card-no-poster">'+icon+'</div>')
      + (m.quality ? '<div class="popular-card-qbadge '+m.quality+'">'+qi+'</div>' : '')
      + '<div class="popular-card-info"><div class="popular-card-title">'+escapeHtml(m.title)+'</div>'
      + '<div class="popular-card-meta"><span>'+year+'</span>'
      + (rating ? '<span>⭐ '+Number(rating).toFixed(1)+'</span>' : '')
      + '</div></div></div>';
  };

  sec.innerHTML = `
    <div class="popular-left">
      <div class="showcase-block">
        <div class="popular-header">
          <div class="popular-title">Populaires — Récemment ajoutés</div>
          <button class="popular-more" onclick="showAllFilms();setSort('pop');document.getElementById('sort-sel').value='pop';render();">Voir plus →</button>
        </div>
        <div class="popular-grid popular-grid-recent">
          ${recent10.map(m => renderCard(m)).join('')}
        </div>
      </div>
    </div>
    <div class="popular-right">
      <div class="popular-right-header">
        <div class="popular-right-title">Les + populaires</div>
        <button class="btn-voir-tous" onclick="showAllFilms();setSort('pop');document.getElementById('sort-sel').value='pop';render();">Voir tous →</button>
      </div>
      <div class="top-list">
        ${top10.map((m, i) => {
          const idx = movies.indexOf(m);
          const year = m.release_date ? m.release_date.slice(0,4) : '';
          const rating = m.imdb_rating || m.vote_average;
          const icon = m.media_type === 'tv' ? '📺' : '🎬';
          return '<div class="top-item" onclick="openDetail(event,'+idx+')">'
            + '<div class="top-rank">'+(i+1)+'</div>'
            + (m.poster ? '<img class="top-thumb" src="'+m.poster+'" loading="lazy" alt="'+escapeHtml(m.title)+'">' : '<div class="top-thumb-placeholder">'+icon+'</div>')
            + '<div class="top-info"><div class="top-title">'+escapeHtml(m.title)+'</div>'
            + '<div class="top-meta">'+year+(rating ? ' · ⭐ '+Number(rating).toFixed(1) : '')+'</div>'
            + '</div></div>';
        }).join('')}
      </div>
    </div>`;
}

// ══════════════════════════════════════════════════
//  RENDER GRID
// ══════════════════════════════════════════════════

// ══════════════════════════════════════════════════
//  RECHERCHE INTELLIGENTE
// ══════════════════════════════════════════════════
function normSearch(str) {
  return String(str || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, ' ').trim();
}
// Distance de Damerau-Levenshtein (inversion de 2 lettres = 1 faute), avec arrêt anticipé
function editDistance(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const d = [];
  for (let i = 0; i <= a.length; i++) { d[i] = [i]; }
  for (let j = 0; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) {
    let rowMin = Infinity;
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
      if (d[i][j] < rowMin) rowMin = d[i][j];
    }
    if (rowMin > max) return max + 1;
  }
  return d[a.length][b.length];
}
// Fautes tolérées selon la longueur du mot tapé
function allowedTypos(len) { return len >= 8 ? 2 : len >= 4 ? 1 : 0; }

const _searchIndex = new WeakMap();
function searchFields(m) {
  let f = _searchIndex.get(m);
  if (f) return f;
  const title = normSearch([m.title, m.original_title].filter(Boolean).join(' '));
  const people = normSearch((m._credits || []).map(c => c.name).concat(m.person_name || []).join(' | '));
  const tags = normSearch((m.tags || []).join(' '));
  f = {
    title, people, tags,
    titleCompact: title.replace(/ /g, ''),
    titleWords: title.split(' ').filter(Boolean),
    peopleWords: people.split(' ').filter(Boolean),
    tagWords: tags.split(' ').filter(Boolean)
  };
  _searchIndex.set(m, f);
  return f;
}
function wordMatch(token, words, allowFuzzy) {
  // 2 = mot qui commence par le texte tapé, 1 = mot à une faute près, 0 = rien
  if (words.some(w => w.startsWith(token))) return 2;
  if (!allowFuzzy) return 0;
  const max = allowedTypos(token.length);
  if (!max) return 0;
  // mot entier avec une faute (« nolna » → nolan) ou début de mot avec une faute (« intersel » → interstellar)
  return words.some(w => editDistance(token, w, max) <= max
    || (w.length > token.length && editDistance(token, w.slice(0, token.length), max) <= max)) ? 1 : 0;
}
// Score de pertinence (0 = pas de résultat)
function searchScore(m, rawQ) {
  const q = normSearch(rawQ);
  if (!q) return 1;
  const f = searchFields(m);
  // Correspondances exactes
  if (f.title === q) return 1000;
  if (f.title.startsWith(q)) return 900;
  if (f.title.includes(q)) return 800;
  if (f.people.includes(q)) return 700;
  // Titre tapé d'un bloc avec une faute (« interstelar »)
  const qCompact = q.replace(/ /g, '');
  const maxT = allowedTypos(qCompact.length);
  if (maxT && editDistance(qCompact, f.titleCompact, maxT) <= maxT) return 650;
  // Mot à mot : chaque mot tapé doit se retrouver quelque part
  const tokens = q.split(' ').filter(Boolean);
  let score = 0;
  for (const t of tokens) {
    const tm = wordMatch(t, f.titleWords, true);
    if (tm) { score += tm === 2 ? 120 : 70; continue; }
    const pm = wordMatch(t, f.peopleWords, true);
    if (pm) { score += pm === 2 ? 90 : 50; continue; }
    const gm = wordMatch(t, f.tagWords, false);
    if (gm) { score += 30; continue; }
    return 0;
  }
  return score;
}

function render() {
  updGenres(); updCounts(); renderRecent(); updWlChip();
  const lbdBanner = document.getElementById('lbd-films-banner');
  if (lbdBanner) lbdBanner.style.display = (mediaFilt === 'tv') ? 'none' : 'flex';
  const q  = document.getElementById('sb').value.toLowerCase().trim();
  const ct = document.getElementById('ct');
  document.getElementById('tc').textContent = movies.length + (movies.length > 1 ? ' films' : ' film');
  ct.innerHTML = '';

  let list = [...movies];
  if (filts.size > 0)    list = list.filter(m => filts.has(m.quality));
  if (mediaFilt)         list = list.filter(m => (m.media_type||'movie') === mediaFilt);
  else                   list = list.filter(m => !m.media_type || m.media_type === 'movie' || m.media_type === 'collection' || m.media_type === 'saga');
  if (genreInc.size > 0) list = list.filter(m => [...genreInc].every(g => (m.tags||[]).includes(g)));
  if (genreExc.size > 0) list = list.filter(m => [...genreExc].every(g => !(m.tags||[]).includes(g)));
  if (wlOnly && wlList.length) list = list.filter(m => wlMatchIdx(m) >= 0);
  // Recherche : titre, acteurs / réalisateurs, genres, tolérante aux fautes de frappe
  let _searchScores = null;
  if (q) {
    _searchScores = new Map();
    list = list.filter(m => { const sc = searchScore(m, q); if (sc > 0) _searchScores.set(m, sc); return sc > 0; });
  }
  // ── filtres déroulants barre
  if (activeYearFilter) {
    list = list.filter(m => {
      const y = parseInt((m.release_date||'').slice(0,4));
      if (!y) return false;
      switch(activeYearFilter) {
        case 'era-classic': return y >= 1900 && y <= 1949;
        case 'era-golden':  return y >= 1950 && y <= 1999;
        case 'era-modern':  return y >= 2000;
        case '2020s': return y >= 2020;
        case '2010s': return y >= 2010 && y <= 2019;
        case '2000s': return y >= 2000 && y <= 2009;
        case '1990s': return y >= 1990 && y <= 1999;
        case '1980s': return y >= 1980 && y <= 1989;
        case '1970s': return y >= 1970 && y <= 1979;
        case '1960s': return y >= 1960 && y <= 1969;
        case '1950s': return y >= 1950 && y <= 1959;
        default: return (m.release_date||'').startsWith(activeYearFilter);
      }
    });
  }
  if (activeNoteFilter) {
    const getScore = m => m.imdb_rating || m.vote_average || 0;
    if (activeNoteFilter === '0-5') list = list.filter(m => getScore(m) < 5);
    else list = list.filter(m => getScore(m) >= parseFloat(activeNoteFilter));
  }
  if (activeGenreDD) list = list.filter(m => (m.tags||[]).includes(activeGenreDD));
    // Appliquer le filtre de la smart collection si actif
  if (window._groupFilter && window._groupFilter.size) {
    list = list.filter(m => window._groupFilter.has(movies.indexOf(m)));
  }
  list = sorted(list);
  // Pendant une recherche : les meilleurs résultats d'abord (l'ordre choisi départage les égalités)
  if (_searchScores) list.sort((a, b) => (_searchScores.get(b) || 0) - (_searchScores.get(a) || 0));

  const filtLabel = filts.size > 0 ? [...filts].map(f => QLABEL[f]).join(', ') : '';
  const gLabel    = [[...genreInc].map(g => '✓'+g), [...genreExc].map(g => '✕'+g)].flat().join(' ');

  document.getElementById('rlabel').innerHTML =
    `Affichage de <strong>${list.length}</strong> film${list.length > 1 ? 's' : ''}${filtLabel ? ' — <strong>'+filtLabel+'</strong>' : ''}${gLabel ? ' — '+gLabel : ''}${q ? ' — <strong>"'+q+'"</strong>' : ''}`;

  if (!list.length) {
    ct.innerHTML = `<div class="empty"><div class="empty-icon">🎬</div><div class="empty-title">${q ? 'Aucun résultat' : 'Bibliothèque vide'}</div><div class="empty-sub">${q ? 'Essayez un autre terme' : 'Cliquez sur "+ Ajouter" pour commencer'}</div></div>`;
    return;
  }

  const grid = document.createElement('div');
  grid.className = 'grid';
  const frag = document.createDocumentFragment();

  // Fusionner les doublons par tmdb_id
  const mergedMap = new Map();
  const noIdList  = [];
  list.forEach(m => {
    const key = m.tmdb_id ? String(m.tmdb_id) + '_' + (m.media_type || 'movie') : null;
    if (!key || m.media_type === 'collection' || m.media_type === 'saga') {
      noIdList.push([m]);
      return;
    }
    if (!mergedMap.has(key)) mergedMap.set(key, []);
    mergedMap.get(key).push(m);
  });
  const groups = [...mergedMap.values(), ...noIdList];

  groups.forEach((versions, i) => {
    const m    = versions[0];
    const idx  = movies.indexOf(m);
    const year = m.release_date ? m.release_date.slice(0,4) : '';
    const dur  = fmt(m.runtime);
    const rating  = m.imdb_rating ? '⭐ ' + m.imdb_rating.toFixed(1) : m.vote_average ? '⭐ ' + m.vote_average.toFixed(1) : '';
    const rtBadge = m.rt_rating ? `<span class="rt-badge">${m.rt_rating >= 60 ? '🍅' : '🤢'} ${m.rt_rating}%</span>` : '';
    const isCol   = m.media_type === 'collection';
    const isSaga  = m.media_type === 'saga';
    const isMulti = versions.length > 1;

    const card = document.createElement('div');
    card.className = `card ${m.quality}${isCol ? ' collection' : ''}${isSaga ? ' collection' : ''}`;
    card.style.animationDelay = (Math.min(i, 30) * 0.022) + 's';

    if (isMulti) {
      const vKey = storeVersions(versions.map(v => movies.indexOf(v)));
      card.onclick = e => { if (!e.target.closest('.detail-btn')) openVersions(vKey); };
      card.innerHTML = (m.poster
        ? `<div class="poster-wrap"><img class="cposter" loading="lazy" src="${m.poster}" alt="${m.title}" onerror="this.outerHTML='<div class=&quot;no-poster&quot;>🎬</div>'">`
        : `<div class="poster-wrap"><div class="no-poster">🎬</div>`)
        + (rating ? `<div class="c-rating">${rating}</div>` : '')
        + `<div class="card-overlay"><div class="cov-title">${escapeHtml(m.title)}</div>${year ? `<div class="cov-year">${year}</div>` : ''}</div>`
        + `<div class="card-multi-badges">${versions.map(v => `<span class="card-qbadge-corner ${v.quality||''}">${QICON[v.quality]||'?'}</span>`).join('')}</div>`
        + `</div>`
        + `<button class="detail-btn admin-only" style="display:${isAdmin?'':'none'}" onclick="openVersions('${vKey}')">⋯</button>`;
    } else {
      card.onclick = e => { if (!e.target.closest('.detail-btn')) openDetail(e, idx); };
      let posterHtml;
      if (isCol || isSaga) {
        const roleLabel = isSaga ? 'Saga' : (m.person_role || 'Collection');
        posterHtml = `<div class="col-portrait-wrap">`
          + (m.poster ? `<img class="col-portrait" loading="lazy" src="${m.poster}" alt="${m.title}" onerror="this.outerHTML='<div class=&quot;no-portrait&quot;>${isCol?'🎞':'⚡'}</div>'">` : `<div class="no-portrait">${isCol ? '🎞' : '⚡'}</div>`)
          + `<div class="col-name-overlay"><div class="col-role">${roleLabel}</div><div class="col-title">${escapeHtml(m.title)}</div></div>`
          + `</div>`;
      } else {
        posterHtml = `<div class="poster-wrap">`
          + (m.poster ? `<img class="cposter" loading="lazy" src="${m.poster}" alt="${m.title}" onerror="this.outerHTML='<div class=&quot;no-poster&quot;>🎬</div>'">` : `<div class="no-poster">🎬</div>`)
          + (rating ? `<div class="c-rating">${rating}${rtBadge ? ' '+rtBadge : ''}</div>` : (rtBadge ? `<div class="c-rating">${rtBadge}</div>` : ''))
          + `<div class="card-overlay"><div class="cov-title">${escapeHtml(m.title)}</div>${year ? `<div class="cov-year">${year}${dur ? ' · '+dur : ''}</div>` : ''}</div>`
          + (m.quality ? `<div class="card-qbadge-corner ${m.quality}">${QICON[m.quality]||''}</div>` : '')
          + `</div>`;
      }
      card.innerHTML = posterHtml + `<button class="detail-btn admin-only" style="display:${isAdmin?'':'none'}" onclick="openDetail(event,${idx})">⋯</button>`;
    }

    frag.appendChild(card);
  });

  grid.appendChild(frag);
  ct.appendChild(grid);
}

// ══════════════════════════════════════════════════
//  DETAIL MODAL
// ══════════════════════════════════════════════════
function openDetail(e, idx) {
  e.stopPropagation();
  const m    = movies[idx];
  const year = m.release_date ? m.release_date.slice(0,4) : '';
  const dur  = fmt(m.runtime);
  const imdbStr  = m.imdb_rating ? `⭐ ${m.imdb_rating.toFixed(1)} IMDb` : (m.vote_average ? `⭐ ${m.vote_average.toFixed(1)}` : '');
  const rtStr    = m.rt_rating   ? `${m.rt_rating >= 60 ? '🍅' : '🤢'} ${m.rt_rating}% RT` : '';
  const rating   = [imdbStr, rtStr].filter(Boolean).join('  ');
  const ql   = QLABEL[m.quality] || m.quality;
  const qi   = QICON[m.quality]  || '';
  const isTV = m.media_type === 'tv';
  const lbUrl    = m.tmdb_id ? (isTV ? `https://letterboxd.com/search/${encodeURIComponent(m.title)}/` : `https://letterboxd.com/tmdb/${m.tmdb_id}/`) : '';
  const allocUrl = `https://www.allocine.fr/rechercher/?q=${encodeURIComponent(m.title)}`;
  const subUrl   = `https://www.opensubtitles.com/fr/search-all/q-${encodeURIComponent(m.title)}/hearing_impaired-include/machine_translated-exclude/trusted_sources-include`;

  // Build links: merge links array + legacy link field, deduplicate
  const rawLinks = [];
  if (m.links && m.links.length) m.links.forEach(l => { if (l && l.url) rawLinks.push(l); });
  if (m.link && !rawLinks.some(l => l.url === m.link)) rawLinks.push({ name: '', url: m.link });
  const links = rawLinks;
  const linksHtml = links.length
    ? `<div style="display:flex;flex-direction:column;gap:6px;margin-top:10px">`
      + links.map(l => `<a class="dbtn watch" href="${safeUrl(l.url)}" target="_blank" rel="noopener noreferrer">▶ ${escapeHtml(l.name || 'Ouvrir le lien')}</a>`).join('')
      + `</div>`
    : `<span class="no-link">Aucun lien ajouté</span>`;

  document.getElementById('dcont').innerHTML = `
    <div class="detail-body">
      <div class="detail-poster-wrap">
        ${m.poster ? `<img src="${m.poster}" alt="${escapeHtml(m.title)}">` : `<div class="detail-no-poster">${isTV ? '📺' : '🎬'}</div>`}
      </div>
      <div class="detail-info">
        <div class="detail-title">${isTV ? '📺 ' : ''}${escapeHtml(m.title)}</div>
        ${year ? `<div class="detail-year">${year}</div>` : ''}
        ${m.quality && ql ? `<span class="detail-qbadge ${m.quality}">${qi} ${ql}</span>` : ''}
        <div class="detail-badges">
          ${rating ? `<span class="detail-badge r">${rating}</span>` : ''}
          ${dur    ? `<span class="detail-badge d">⏱ ${dur}</span>` : ''}
        </div>
        ${m.tags && m.tags.length ? `<div class="detail-tags">${m.tags.map(t => `<span class="gpill">${escapeHtml(t)}</span>`).join('')}</div>` : ''}
        <div class="detail-btns">
          ${lbUrl ? `<a class="dbtn lb" href="${lbUrl}" target="_blank" rel="noopener noreferrer">🎞 Letterboxd</a>` : ''}
          <a class="dbtn alloc" href="${allocUrl}" target="_blank" rel="noopener noreferrer">🎬 Allociné</a>
          <a class="dbtn sub"   href="${subUrl}"   target="_blank" rel="noopener noreferrer">💬 Sous-titres</a>
        </div>
        ${linksHtml}
      </div>
    </div>
    <div class="modal-actions" style="margin-top:1.5rem">
      <button class="btn-delete admin-only" style="display:${isAdmin?'':'none'}" onclick="closeDet();openEdit(null,${idx})">✎ Modifier</button>
      <div class="modal-actions-right"><button class="btn-cancel" onclick="closeDet()">Fermer</button></div>
    </div>`;
  document.getElementById('dmod').classList.add('open');
}
function closeDet() { document.getElementById('dmod').classList.remove('open'); }



// ── Versions d'un même film : regroupement + fiche unique avec tous les liens ──
const QUALITY_ORDER = ['4kr', '4kl', '1r', '1l'];
function filmGroupKey(m) {
  return m.tmdb_id ? (m.media_type || 'movie') + ':' + String(m.tmdb_id) : 't:' + normFilmTitle(m.title);
}
function sortVersionsByQuality(versions) {
  const rank = q => { const r = QUALITY_ORDER.indexOf(q); return r < 0 ? 99 : r; };
  return [...versions].sort((a, b) => rank(a.quality) - rank(b.quality));
}
// Titre affiché pour un film en plusieurs versions : le plus court (« Dune » plutôt que « Dune 4K »)
function cleanestTitle(versions) {
  return versions.map(v => v.title || '').filter(Boolean).sort((a, b) => a.length - b.length)[0] || '';
}
function movieLinks(m) {
  const out = [];
  (m.links || []).forEach(l => { if (l && l.url) out.push({ name: l.name || '', url: String(l.url).trim() }); });
  if (m.link && !out.some(l => l.url === String(m.link).trim())) out.push({ name: '', url: String(m.link).trim() });
  return out;
}

function openMergedDetail(key) {
  const indices = (_versionsStore.get(key) || []).filter(i => movies[i]);
  if (!indices.length) return;
  if (indices.length === 1) { openDetail({ stopPropagation: () => {} }, indices[0]); return; }
  const versions = sortVersionsByQuality(indices.map(i => movies[i]));
  const m = { ...(versions.find(v => v.poster) || versions[0]), title: cleanestTitle(versions) };
  const year = m.release_date ? m.release_date.slice(0,4) : '';
  const dur  = fmt(m.runtime);
  const imdbStr = m.imdb_rating ? `⭐ ${m.imdb_rating.toFixed(1)} IMDb` : (m.vote_average ? `⭐ ${m.vote_average.toFixed(1)}` : '');
  const rtStr   = m.rt_rating   ? `${m.rt_rating >= 60 ? '🍅' : '🤢'} ${m.rt_rating}% RT` : '';
  const rating  = [imdbStr, rtStr].filter(Boolean).join('  ');
  const isTV = m.media_type === 'tv';
  const lbUrl    = m.tmdb_id ? (isTV ? `https://letterboxd.com/search/${encodeURIComponent(m.title)}/` : `https://letterboxd.com/tmdb/${m.tmdb_id}/`) : '';
  const allocUrl = `https://www.allocine.fr/rechercher/?q=${encodeURIComponent(m.title)}`;
  const subUrl   = `https://www.opensubtitles.com/fr/search-all/q-${encodeURIComponent(m.title)}/hearing_impaired-include/machine_translated-exclude/trusted_sources-include`;
  const tags = [...new Set(versions.flatMap(v => v.tags || []))];

  // Tous les liens de toutes les versions, sans doublon, chacun avec son badge de qualité
  const seen = new Set();
  const links = [];
  versions.forEach(v => movieLinks(v).forEach(l => {
    if (!l.url || seen.has(l.url)) return;
    seen.add(l.url);
    links.push({ ...l, quality: v.quality });
  }));
  const qBadge = q => `<span class="dlink-q q-${escapeHtml(q || '')}">${QICON[q] || ''} ${escapeHtml(QLABEL[q] || q || '?')}</span>`;
  const linksHtml = links.length
    ? `<div style="display:flex;flex-direction:column;gap:6px;margin-top:10px">`
      + links.map(l => `<a class="dbtn watch dlink" href="${safeUrl(l.url)}" target="_blank" rel="noopener noreferrer">${qBadge(l.quality)}<span class="dlink-name">▶ ${escapeHtml(l.name || 'Ouvrir le lien')}</span></a>`).join('')
      + `</div>`
    : `<span class="no-link">Aucun lien ajouté</span>`;

  const editBtns = versions.map(v => {
    const i = movies.indexOf(v);
    return `<button class="btn-delete admin-only" style="display:${isAdmin?'':'none'}" onclick="closeDet();openEdit(null,${i})">✎ ${QICON[v.quality] || ''} ${escapeHtml(QLABEL[v.quality] || 'Modifier')}</button>`;
  }).join('');

  document.getElementById('dcont').innerHTML = `
    <div class="detail-body">
      <div class="detail-poster-wrap">
        ${m.poster ? `<img src="${m.poster}" alt="${escapeHtml(m.title)}">` : `<div class="detail-no-poster">${isTV ? '📺' : '🎬'}</div>`}
      </div>
      <div class="detail-info">
        <div class="detail-title">${isTV ? '📺 ' : ''}${escapeHtml(m.title)}</div>
        ${year ? `<div class="detail-year">${year}</div>` : ''}
        <div style="display:flex;flex-wrap:wrap;gap:6px;">${versions.filter(v => v.quality).map(v => `<span class="detail-qbadge ${v.quality}">${QICON[v.quality] || ''} ${QLABEL[v.quality] || v.quality}</span>`).join('')}</div>
        <div class="detail-badges">
          ${rating ? `<span class="detail-badge r">${rating}</span>` : ''}
          ${dur    ? `<span class="detail-badge d">⏱ ${dur}</span>` : ''}
        </div>
        ${tags.length ? `<div class="detail-tags">${tags.map(t => `<span class="gpill">${escapeHtml(t)}</span>`).join('')}</div>` : ''}
        <div class="detail-btns">
          ${lbUrl ? `<a class="dbtn lb" href="${lbUrl}" target="_blank" rel="noopener noreferrer">🎞 Letterboxd</a>` : ''}
          <a class="dbtn alloc" href="${allocUrl}" target="_blank" rel="noopener noreferrer">🎬 Allociné</a>
          <a class="dbtn sub"   href="${subUrl}"   target="_blank" rel="noopener noreferrer">💬 Sous-titres</a>
        </div>
        ${linksHtml}
      </div>
    </div>
    <div class="modal-actions" style="margin-top:1.5rem">
      <div style="display:flex;flex-wrap:wrap;gap:6px;">${editBtns}</div>
      <div class="modal-actions-right"><button class="btn-cancel" onclick="closeDet()">Fermer</button></div>
    </div>`;
  document.getElementById('dmod').classList.add('open');
}
document.getElementById('dmod').addEventListener('click', e => { if (e.target === document.getElementById('dmod')) closeDet(); });

// ══════════════════════════════════════════════════
//  RANDOM MODAL
// ══════════════════════════════════════════════════
function openRandom() {
  if (!movies.length) return;
  let pool = [...movies];
  if (filts.size > 0)    pool = pool.filter(m => filts.has(m.quality));
  if (mediaFilt)         pool = pool.filter(m => (m.media_type||'movie') === mediaFilt);
  if (genreInc.size > 0) pool = pool.filter(m => [...genreInc].every(g => (m.tags||[]).includes(g)));
  if (genreExc.size > 0) pool = pool.filter(m => [...genreExc].every(g => !(m.tags||[]).includes(g)));
  if (!pool.length) pool = [...movies];
  const m     = pool[Math.floor(Math.random() * pool.length)];
  const year  = m.release_date ? m.release_date.slice(0,4) : '';
  const dur   = fmt(m.runtime);
  const imdbStr = m.imdb_rating ? `⭐ ${m.imdb_rating.toFixed(1)} IMDb` : (m.vote_average ? `⭐ ${m.vote_average.toFixed(1)}` : '');
  const rtStr   = m.rt_rating   ? `${m.rt_rating >= 60 ? '🍅' : '🤢'} ${m.rt_rating}% RT` : '';
  const meta2 = [year, dur, imdbStr, rtStr].filter(Boolean).join(' · ');
  const lbUrl    = m.tmdb_id ? `https://letterboxd.com/tmdb/${m.tmdb_id}/` : '';
  const allocUrl = `https://www.allocine.fr/rechercher/?q=${encodeURIComponent(m.title)}`;
  const rawLinks2 = [];
  if (m.links && m.links.length) m.links.forEach(l => { if (l && l.url) rawLinks2.push(l); });
  if (m.link && !rawLinks2.some(l => l.url === m.link)) rawLinks2.push({ name: '', url: m.link });
  const links    = rawLinks2;

  document.getElementById('rcont').innerHTML = `
    <div class="random-label">🎲 Suggestion pour vous</div>
    <div style="width:115px;margin:0 auto 1.2rem;border-radius:11px;overflow:hidden;box-shadow:0 22px 52px rgba(0,0,0,0.7)">
      ${m.poster ? `<img src="${m.poster}" style="width:100%;display:block">` : `<div style="height:172px;background:var(--s2);display:flex;align-items:center;justify-content:center;font-size:32px">🎬</div>`}
    </div>
    <div class="random-title">${escapeHtml(m.title)}</div>
    <div class="random-meta">${meta2}</div>
    ${m.tags && m.tags.length ? `<div style="display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin-bottom:1rem">${m.tags.map(t => `<span class="gpill">${escapeHtml(t)}</span>`).join('')}</div>` : ''}
    <div style="margin-top:0.75rem;display:flex;gap:7px;justify-content:center;flex-wrap:wrap">
      <button class="btn-reroll" onclick="openRandom()">🎲 Autre</button>
      ${lbUrl ? `<a class="dbtn lb" href="${safeUrl(lbUrl)}" target="_blank" rel="noopener noreferrer">🎞 Letterboxd</a>` : ''}
      <a class="dbtn alloc" href="${allocUrl}" target="_blank" rel="noopener noreferrer">🎬 Allociné</a>
      ${links.length ? `<a class="dbtn watch" href="${safeUrl(links[0].url)}" target="_blank" rel="noopener noreferrer">▶ Regarder</a>` : ''}
    </div>
    <div style="margin-top:1rem"><button class="btn-cancel" onclick="closeRnd()">Fermer</button></div>`;
  document.getElementById('rmod').classList.add('open');
}
function closeRnd() { document.getElementById('rmod').classList.remove('open'); }
document.getElementById('rmod').addEventListener('click', e => { if (e.target === document.getElementById('rmod')) closeRnd(); });

// ══════════════════════════════════════════════════
//  ADD / EDIT MODAL
// ══════════════════════════════════════════════════
function openModal() {
  editIdx = -1; mediaType = 'movie';
  document.getElementById('modal-title').textContent = 'Ajouter un film';
  ['movie','tv','collection','saga'].forEach(x => {
    const el = document.getElementById('type-' + x);
    if (el) el.classList.toggle('active', x === 'movie');
  });
  document.getElementById('search-label').textContent = 'Titre du film';
  document.getElementById('ititle').placeholder = 'ex: Dune, Oppenheimer...';
  document.getElementById('ititle').value = '';
  setLinks([]);
  document.getElementById('posters').innerHTML = '';
  document.getElementById('status').textContent = '';
  document.getElementById('gprev').innerHTML = '';
  selPoster = ''; meta = {};
  showCurrentPoster('');
  document.getElementById('iposterurl').value = '';
  document.getElementById('mact').innerHTML = `
    <div class="modal-actions-right" style="margin-left:auto">
      <button class="btn-cancel" onclick="closeModal()">Annuler</button>
      <button class="btn-save" onclick="saveMovie()">Ajouter</button>
    </div>`;
  document.getElementById('saga-poster-section').style.display = 'none';
  document.getElementById('collection-filmography-section').style.display = 'none';
  document.getElementById('saga-filmography-section').style.display = 'none';
  document.getElementById('modal').classList.add('open');
  setTimeout(() => document.getElementById('ititle').focus(), 100);
}

function openEdit(e, idx) {
  if (e) { e.preventDefault(); e.stopPropagation(); }
  editIdx = idx;
  const m = movies[idx];
  mediaType = m.media_type || 'movie';
  document.getElementById('modal-title').textContent = 'Modifier';
  document.getElementById('ititle').value = m.title;
  document.getElementById('iqual').value  = m.quality;
  document.getElementById('posters').innerHTML = '';
  document.getElementById('status').textContent = '';
  selPoster = m.poster || '';
  meta = {
    release_date: m.release_date || '', popularity: m.popularity || 0,
    vote_average: m.vote_average || 0, tags: m.tags || [],
    runtime: m.runtime || 0, tmdb_id: m.tmdb_id || null,
    media_type: mediaType, person_role: m.person_role || ''
  };
  const labels = { movie:'Titre du film', tv:'Titre de la série', collection:'Nom acteur / réalisateur', saga:'Nom de la saga' };
  document.getElementById('search-label').textContent = labels[mediaType] || 'Titre';
  showCurrentPoster(m.poster || '');
  document.getElementById('iposterurl').value = '';
  showGP(m.tags || []);
  ['movie','tv','collection','saga'].forEach(x => {
    const el = document.getElementById('type-' + x);
    if (el) el.classList.toggle('active', x === mediaType);
  });
  const existingLinks = [];
  if (m.links && m.links.length) m.links.forEach(l => { if (l && l.url) existingLinks.push(l); });
  if (m.link && !existingLinks.some(l => l.url === m.link)) existingLinks.push({ name: '', url: m.link });
  setLinks(existingLinks.length ? existingLinks : []);
  document.getElementById('mact').innerHTML = `
    <button class="btn-delete" onclick="delFromModal()">🗑 Supprimer</button>
    <div class="modal-actions-right">
      <button class="btn-cancel" onclick="closeModal()">Annuler</button>
      <button class="btn-save" onclick="saveMovie()">Enregistrer</button>
    </div>`;

  const sagaSection = document.getElementById('saga-poster-section');
  const colSection  = document.getElementById('collection-filmography-section');
  if (mediaType === 'saga') {
    sagaSection.style.display = 'block'; colSection.style.display = 'none';
    document.getElementById('saga-filmography-section').style.display = 'block';
    document.getElementById('saga-posters-grid').innerHTML = '';
    currentSagaFilmography = [];
    const loadBtn = document.getElementById('loadSagaPostersBtn');
    const newBtn  = loadBtn.cloneNode(true);
    loadBtn.parentNode.replaceChild(newBtn, loadBtn);
    newBtn.addEventListener('click', loadSagaPosters);
    rebindSagaButtons();
  } else if (mediaType === 'collection') {
    colSection.style.display  = 'block'; sagaSection.style.display = 'none';
    document.getElementById('filmography-list').innerHTML = '';
    currentFilmography = [];
    rebindCollectionButtons();
  } else {
    sagaSection.style.display = 'none'; colSection.style.display = 'none';
    document.getElementById('saga-filmography-section').style.display = 'none';
  }
  document.getElementById('modal').classList.add('open');
}

function rebindCollectionButtons() {
  const loadBtn = document.getElementById('loadFilmographyBtn');
  const newLoadBtn = loadBtn.cloneNode(true);
  loadBtn.parentNode.replaceChild(newLoadBtn, loadBtn);
  newLoadBtn.addEventListener('click', loadFilmographyForCollection);

  const importBtn = document.getElementById('importSelectedFilmsBtn');
  const newImportBtn = importBtn.cloneNode(true);
  importBtn.parentNode.replaceChild(newImportBtn, importBtn);
  newImportBtn.addEventListener('click', importSelectedFilms);

  refreshCollectionLinkPicker();
}

// Auto-refresh link picker when links-container changes
const _lcObs = new MutationObserver(() => {
  if (document.getElementById('collection-filmography-section').style.display !== 'none') {
    refreshCollectionLinkPicker();
  }
});
// Wire up after DOM is ready — done at bottom of script

function closeModal() { document.getElementById('modal').classList.remove('open'); }
document.getElementById('modal').addEventListener('click', e => { if (e.target === document.getElementById('modal')) closeModal(); });
document.getElementById('ititle').addEventListener('keydown', e => { if (e.key === 'Enter') searchPosters(); });

function setType(t) {
  mediaType = t;
  ['movie','tv','collection','saga'].forEach(x => {
    const el = document.getElementById('type-' + x);
    if (el) el.classList.toggle('active', x === t);
  });
  const labels = { movie:'Titre du film', tv:'Titre de la série', collection:'Nom acteur / réalisateur', saga:'Nom de la saga' };
  const placeholders = { movie:'ex: Dune, Oppenheimer...', tv:'ex: Breaking Bad, Severance...', collection:'ex: Christopher Nolan, Tom Hanks...', saga:'ex: Godzilla, Marvel, James Bond...' };
  document.getElementById('search-label').textContent = labels[t] || 'Titre';
  document.getElementById('ititle').placeholder = placeholders[t] || '';
  document.getElementById('posters').innerHTML = '';
  document.getElementById('status').textContent = '';
  document.getElementById('gprev').innerHTML = '';
  if (editIdx < 0) selPoster = '';
  const sagaSection = document.getElementById('saga-poster-section');
  const colSection  = document.getElementById('collection-filmography-section');
 if (t === 'saga') {
    sagaSection.style.display = 'block'; colSection.style.display = 'none';
    document.getElementById('saga-filmography-section').style.display = 'block';
    rebindSagaButtons();
  }
  else if (t === 'collection') {
    colSection.style.display  = 'block'; sagaSection.style.display = 'none';
    rebindCollectionButtons();
  }
  else { sagaSection.style.display = 'none'; colSection.style.display = 'none'; document.getElementById('saga-filmography-section').style.display = 'none'; }
}

// ── Delete helpers ─────────────────────────────────
function delFromModal() {
  if (editIdx < 0) return;
  const t = movies[editIdx].title;
  document.getElementById('mact').innerHTML = `
    <span style="font-size:12px;color:var(--muted2);font-weight:500">Supprimer "${t}" ?</span>
    <div class="modal-actions-right">
      <button class="btn-cancel" onclick="resetAct()">Annuler</button>
      <button class="btn-delete-confirm" onclick="delM(${editIdx})">Oui, supprimer</button>
    </div>`;
}
function resetAct() {
  document.getElementById('mact').innerHTML = `
    <button class="btn-delete" onclick="delFromModal()">🗑 Supprimer</button>
    <div class="modal-actions-right">
      <button class="btn-cancel" onclick="closeModal()">Annuler</button>
      <button class="btn-save" onclick="saveMovie()">Enregistrer</button>
    </div>`;
}

// ── Poster helpers ─────────────────────────────────
function applyPosterUrl(url) {
  if (!url || !url.startsWith('http')) return;
  selPoster = url;
  showCurrentPoster(url);
}
function clearPoster() {
  selPoster = '';
  document.getElementById('current-poster-wrap').style.display = 'none';
  document.getElementById('iposterurl').value = '';
}
function showCurrentPoster(url) {
  const wrap = document.getElementById('current-poster-wrap');
  const img  = document.getElementById('current-poster-img');
  if (url) { wrap.style.display = 'block'; img.src = url; }
  else     { wrap.style.display = 'none'; }
}
function showGP(tags) {
  const el = document.getElementById('gprev');
  if (!el) return;
  el.innerHTML = tags && tags.length ? tags.map(t => `<span class="gpill">${t}</span>`).join('') : '';
}

// ── Link rows ──────────────────────────────────────
function addLinkRow(name='', url='') {
  const row = document.createElement('div');
  row.className = 'link-row';
  const nameInput = document.createElement('input');
  nameInput.type = 'text'; nameInput.className = 'link-name link-input';
  nameInput.placeholder = 'Titre du film / Nom...'; nameInput.value = name;
  const urlInput = document.createElement('input');
  urlInput.type = 'text'; urlInput.className = 'link-url link-input';
  urlInput.placeholder = 'https://...'; urlInput.value = url;
  const rmBtn = document.createElement('button');
  rmBtn.className = 'btn-rm-link'; rmBtn.textContent = '✕';
  rmBtn.onclick = () => { const rows = document.querySelectorAll('#links-container .link-row'); if (rows.length > 1) row.remove(); };
  row.appendChild(nameInput); row.appendChild(urlInput); row.appendChild(rmBtn);
  document.getElementById('links-container').appendChild(row);
}
function getLinks() {
  return [...document.querySelectorAll('#links-container .link-row')].map(row => ({
    name: row.querySelector('.link-name').value.trim(),
    url:  row.querySelector('.link-url').value.trim()
  })).filter(l => l.url);
}
function setLinks(links) {
  const container = document.getElementById('links-container');
  container.innerHTML = '';
  if (!links || !links.length) addLinkRow();
  else links.forEach(l => addLinkRow(l.name || '', l.url || ''));
}

// ══════════════════════════════════════════════════
//  SEARCH POSTERS
// ══════════════════════════════════════════════════
async function searchPosters() {
  const title = document.getElementById('ititle').value.trim();
  if (!title) return;
  const st  = document.getElementById('status');
  const row = document.getElementById('posters');
  st.textContent = 'Recherche...'; row.innerHTML = '';
  document.getElementById('gprev').innerHTML = '';
  if (editIdx < 0) selPoster = '';
  try {
    let results = [], gmap = {};
    if (mediaType === 'collection') {
      const res  = await fetch(`https://api.themoviedb.org/3/search/person?api_key=${TK}&query=${encodeURIComponent(title)}&language=en-US`);
      const data = await res.json();
      results = (data.results || []).filter(r => r.profile_path).sort((a,b) => (b.popularity||0)-(a.popularity||0)).slice(0, 8);
      if (!results.length) { st.textContent = 'Aucune personne trouvée.'; return; }
      st.textContent = 'Sélectionne une personne :';
      results.forEach(r => {
        const url  = `https://image.tmdb.org/t/p/w342${r.profile_path}`;
        const wrap = document.createElement('div');
        wrap.style.cssText = 'display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;';
        const img  = document.createElement('img');
        img.className = 'poster-opt'; img.src = url; img.alt = r.name;
        img.title = r.name + (r.known_for_department ? ' — ' + r.known_for_department : '');
        const lbl = document.createElement('div');
        lbl.style.cssText = 'font-size:9px;color:var(--muted2);font-weight:600;text-align:center;max-width:66px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;';
        lbl.textContent = r.name;
        img.onclick = () => {
          document.querySelectorAll('.poster-opt').forEach(i => i.classList.remove('sel'));
          img.classList.add('sel'); selPoster = url;
          showCurrentPoster(url);
          meta = { release_date:'', popularity: r.popularity||0, vote_average:0, tags:[r.known_for_department||''], runtime:0, tmdb_id: r.id||null, media_type:'collection', person_role: r.known_for_department||'' };
          document.getElementById('ititle').value = r.name;
          st.textContent = '';
          // Auto-load filmography when a person is selected in collection mode
          if (document.getElementById('modal').classList.contains('open') && mediaType === 'collection') {
            setTimeout(() => { if (meta.tmdb_id) loadFilmographyForCollection(); }, 300);
          }
        };
        wrap.appendChild(img); wrap.appendChild(lbl);
        row.appendChild(wrap);
      });
    } else if (mediaType === 'saga') {
      // TMDB collections + movies
      const [resCol, resMovie] = await Promise.all([
        fetch(`https://api.themoviedb.org/3/search/collection?api_key=${TK}&query=${encodeURIComponent(title)}&language=en-US`),
        fetch(`https://api.themoviedb.org/3/search/movie?api_key=${TK}&query=${encodeURIComponent(title)}&language=en-US`)
      ]);
      const [dataCol, dataMovie] = await Promise.all([resCol.json(), resMovie.json()]);

      // AniList : plusieurs résultats
      let aniResults = [];
      try {
        const aniRes = await fetch('https://graphql.anilist.co', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            query: `query($s:String){Page(perPage:5){media(search:$s,type:ANIME,sort:POPULARITY_DESC){id title{romaji english french}coverImage{large}popularity startDate{year}}}}`,
            variables: { s: title }
          })
        });
        const aniData = await aniRes.json();
        aniResults = (aniData?.data?.Page?.media || []).map(m => ({
          _anilist: true,
          _anilist_id: m.id,
          id: null,
          poster_path: null,
          _poster_url: m.coverImage?.large || '',
          name: m.title.french || m.title.english || m.title.romaji || '',
          release_date: m.startDate?.year ? `${m.startDate.year}-01-01` : '',
          popularity: m.popularity || 0
        })).filter(r => r._poster_url && r.name);
      } catch(e) {}

     const tmdbResults = [
        ...(dataCol.results||[]).filter(r => r.poster_path).sort((a,b)=>(b.popularity||0)-(a.popularity||0)).slice(0,6)
      ];

      const combined = [...tmdbResults, ...aniResults].slice(0, 12);
      if (!combined.length) { st.textContent = 'Aucune saga trouvée.'; return; }
      st.textContent = 'Sélectionne une affiche :';
      combined.forEach(r => {
        const url  = r._anilist ? r._poster_url : `https://image.tmdb.org/t/p/w342${r.poster_path}`;
        const name = r.name || r.title || '';
        const wrap = document.createElement('div');
        wrap.style.cssText = 'display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;';
        const img  = document.createElement('img');
        img.className = 'poster-opt'; img.src = url; img.alt = name;
        const badge = document.createElement('div');
        badge.style.cssText = 'font-size:8px;font-weight:700;text-align:center;color:' + (r._anilist ? '#e879f9' : 'var(--muted2)') + ';';
        badge.textContent = r._anilist ? '🎌 AniList' : '🎬 TMDB';
        const lbl = document.createElement('div');
        lbl.style.cssText = 'font-size:9px;color:var(--muted2);font-weight:600;text-align:center;max-width:66px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;';
        lbl.textContent = name.length > 12 ? name.slice(0,12)+'…' : name;
        img.onclick = () => {
          document.querySelectorAll('.poster-opt').forEach(i => i.classList.remove('sel'));
          img.classList.add('sel'); selPoster = url;
          showCurrentPoster(url);
          meta = {
            release_date: r.release_date || '',
            popularity:   r.popularity   || 0,
            vote_average: r.vote_average || 0,
            tags:         r._anilist ? ['Anime'] : [],
            runtime:      0,
            tmdb_id:      r._anilist ? null : (r.id || null),
            anilist_id:   r._anilist ? r._anilist_id : null,
            media_type:   'saga',
            _source:      r._anilist ? 'anilist' : 'tmdb'
          };
          document.getElementById('ititle').value = name;
          refreshSagaLinkPicker();
          st.textContent = '';
        };
        wrap.appendChild(img); wrap.appendChild(badge); wrap.appendChild(lbl);
        row.appendChild(wrap);
      });
    } else {
      const endpoint = mediaType === 'tv'
        ? `https://api.themoviedb.org/3/search/tv?api_key=${TK}&query=${encodeURIComponent(title)}&language=en-US`
        : `https://api.themoviedb.org/3/search/movie?api_key=${TK}&query=${encodeURIComponent(title)}&language=en-US`;
      const res  = await fetch(endpoint);
      const data = await res.json();
      const allResults = (data.results || []).filter(r => r.poster_path);
      results = allResults.slice(0, 10);
      if (!results.length) { st.textContent = 'Aucun résultat trouvé.'; return; }
      try {
        const gEndpoint = mediaType === 'tv'
          ? `https://api.themoviedb.org/3/genre/tv/list?api_key=${TK}&language=en-US`
          : `https://api.themoviedb.org/3/genre/movie/list?api_key=${TK}&language=en-US`;
        (await (await fetch(gEndpoint)).json()).genres.forEach(g => { gmap[g.id] = g.name; });
      } catch(e) {}
      st.textContent = 'Sélectionne une affiche :';

      const renderResults = (list) => {
        list.forEach(r => {
          const url          = `https://image.tmdb.org/t/p/w342${r.poster_path}`;
          const rawDate      = mediaType === 'tv' ? r.first_air_date : r.release_date;
          const year         = rawDate ? rawDate.slice(0,4) : '';
          const displayTitle = mediaType === 'tv' ? r.name : r.title;
          const wrap = document.createElement('div');
          wrap.style.cssText = 'display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;';
          const img  = document.createElement('img');
          img.className = 'poster-opt'; img.src = url; img.alt = displayTitle;
          img.title = `${displayTitle}${year?' ('+year+')':''}`;
          const lbl = document.createElement('div');
          lbl.style.cssText = 'font-size:9px;color:var(--muted2);font-weight:600;text-align:center;max-width:66px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;';
          lbl.textContent = year || '?';
          img.onclick = async () => {
            document.querySelectorAll('.poster-opt').forEach(i => i.classList.remove('sel'));
            img.classList.add('sel'); selPoster = url;
            showCurrentPoster(url);
            const tags = (r.genre_ids || []).map(id => gmap[id]).filter(Boolean);
            const releaseDate = mediaType === 'tv' ? r.first_air_date||'' : r.release_date||'';
            meta = { release_date: releaseDate, popularity: r.popularity||0, vote_average: r.vote_average||0, tags, runtime:0, tmdb_id: r.id||null, media_type: mediaType };
            showGP(tags);
            document.getElementById('ititle').value = displayTitle;
            if (mediaType === 'movie') {
              try {
                st.textContent = 'Récupération de la durée...';
                const dd = await (await fetch(`https://api.themoviedb.org/3/movie/${r.id}?api_key=${TK}`)).json();
                meta.runtime = dd.runtime || 0;
                st.textContent = dd.runtime ? `⏱ ${fmt(dd.runtime)}` : '';
              } catch(e) { st.textContent = ''; }
            } else { st.textContent = ''; }
          };
          wrap.appendChild(img); wrap.appendChild(lbl);
          row.appendChild(wrap);
        });
      };

      renderResults(results);

      // Bouton "Voir plus" si + de 10 résultats
      if (allResults.length > 10) {
        const moreBtn = document.createElement('div');
        moreBtn.style.cssText = 'display:flex;flex-direction:column;align-items:center;justify-content:center;cursor:pointer;gap:3px;min-width:60px;';
        moreBtn.innerHTML = '<div style="width:48px;height:68px;border-radius:6px;background:rgba(255,255,255,0.05);border:1px dashed rgba(255,255,255,0.2);display:flex;align-items:center;justify-content:center;font-size:18px;">＋</div>'
          + '<div style="font-size:9px;color:var(--muted2);font-weight:600;">Voir plus</div>';
        moreBtn.onclick = () => {
          moreBtn.remove();
          renderResults(allResults.slice(10, 25));
        };
        row.appendChild(moreBtn);
      }
    }
  } catch(e) { document.getElementById('status').textContent = 'Erreur réseau.'; }
}

// ══════════════════════════════════════════════════
//  SAVE MOVIE
// ══════════════════════════════════════════════════

async function saveMovie() {
  const title   = document.getElementById('ititle').value.trim();
  const quality = document.getElementById('iqual').value;
  if (!title) { document.getElementById('ititle').focus(); return; }
  const links = getLinks();
  const link  = links.length > 0 ? links[0].url : '';
  const orig  = editIdx >= 0 ? movies[editIdx] : {};

  const m = {
    title, link, links, quality,
    poster:       selPoster,
    release_date: meta.release_date  || orig.release_date  || '',
    popularity:   meta.popularity    || orig.popularity    || 0,
    vote_average: meta.vote_average  || orig.vote_average  || 0,
    tags:         meta.tags && meta.tags.length ? meta.tags : (orig.tags || []),
    runtime:      meta.runtime       || orig.runtime       || 0,
    tmdb_id:      meta.tmdb_id       || orig.tmdb_id       || null,
    media_type:   meta.media_type    || orig.media_type    || mediaType || 'movie',
    person_role:  meta.person_role   || orig.person_role   || '',
    person_id:    meta.tmdb_id       || orig.person_id     || null,
    person_name:  meta.media_type === 'collection' ? (document.getElementById('ititle').value.trim() || orig.person_name || '') : (orig.person_name || ''),
  };
  closeModal();
  if (editIdx >= 0) await updM(editIdx, m); else await addM(m);
  meta = {};
}

// ══════════════════════════════════════════════════
//  COLLECTION FILMOGRAPHY (inline in add/edit modal)
// ══════════════════════════════════════════════════
async function loadFilmographyForCollection() {
  const personId = meta.tmdb_id;
  if (!personId) { alert('Aucun TMDB ID. Veuillez d\'abord rechercher via le bouton Chercher.'); return; }
  const st = document.getElementById('status');
  st.textContent = 'Chargement de la filmographie...';
  try {
    const res  = await fetch(`https://api.themoviedb.org/3/person/${personId}/combined_credits?api_key=${TK}&language=en-US`);
    const data = await res.json();

    // Cast : films où la personne joue (acteur)
    const castMovies = (data.cast || []).filter(m =>
      m.media_type === 'movie' &&
      m.poster_path &&
      !m.adult &&
      (m.vote_count || 0) >= 10
    );

    // Crew : films où la personne est réalisateur, scénariste, producteur...
    const crewMovies = (data.crew || []).filter(m =>
      m.media_type === 'movie' &&
      m.poster_path &&
      !m.adult &&
      (m.vote_count || 0) >= 10 &&
      ['Director','Screenplay','Writer','Producer','Story'].includes(m.job)
    );

    // Fusionner et dédupliquer par tmdb id, en gardant le plus haut vote_count
    const byId = new Map();
    [...castMovies, ...crewMovies].forEach(m => {
      const existing = byId.get(m.id);
      if (!existing || (m.vote_count||0) > (existing.vote_count||0)) byId.set(m.id, m);
    });

    let cast = [...byId.values()];
    // Trier par date de sortie décroissante
    cast.sort((a,b) => (b.release_date||'').localeCompare(a.release_date||''));
    cast = cast.slice(0, 200);

    currentFilmography = cast.map(movie => ({ movie, selected: false, quality: '1l' }));
    renderFilmographyList();
    const roles = castMovies.length && crewMovies.length ? 'acteur + réalisateur/créateur' : crewMovies.length ? 'réalisateur/créateur' : 'acteur';
    st.textContent = `${cast.length} films trouvés (${roles}) — triés du plus récent au plus ancien.`;
  } catch(e) {
    st.textContent = 'Erreur lors du chargement.';
  }
}

function renderFilmographyList() {
  const container = document.getElementById('filmography-list');
  if (!container) return;
  container.innerHTML = '';
  if (!currentFilmography.length) {
    container.innerHTML = '<div style="text-align:center;padding:2rem;color:var(--muted2)">Aucun film trouvé</div>';
    return;
  }
  currentFilmography.forEach((item, idx) => {
    const movie = item.movie;
    const div   = document.createElement('div');
    div.className = 'filmo-item' + (item.selected ? ' selected' : '');

    const cb = document.createElement('input');
    cb.type = 'checkbox'; cb.checked = item.selected;
    cb.addEventListener('change', () => {
      item.selected   = cb.checked;
      div.classList.toggle('selected', item.selected);
    });

    const img = document.createElement('img');
    img.src     = movie._anilist ? (movie._poster_url || '') : `https://image.tmdb.org/t/p/w92${movie.poster_path}`;
    img.alt   = movie.title;
    img.loading = 'lazy';

    const info = document.createElement('div');
    info.className = 'filmo-item-info';
    info.innerHTML = `<div class="filmo-item-title">${escapeHtml(movie.title)}</div><div class="filmo-item-year">${movie.release_date ? movie.release_date.slice(0,4) : 'N/A'}</div>`;

    const qualWrap = document.createElement('div');
    qualWrap.className = 'filmo-item-quality';
    const sel = document.createElement('select');
    sel.innerHTML = `
      <option value="4kr" ${item.quality==='4kr'?'selected':''}>💎 4K Remux</option>
      <option value="4kl" ${item.quality==='4kl'?'selected':''}>✨ 4K Light</option>
      <option value="1r"  ${item.quality==='1r' ?'selected':''}>🍀 1080p Remux</option>
      <option value="1l"  ${item.quality==='1l' ?'selected':''}>🎬 1080p Light</option>`;
    sel.addEventListener('change', () => { item.quality = sel.value; });
    qualWrap.appendChild(sel);

    // Click on row toggles checkbox
    div.addEventListener('click', e => {
      if (e.target === cb || e.target === sel || e.target.tagName === 'OPTION') return;
      cb.checked    = !cb.checked;
      item.selected = cb.checked;
      div.classList.toggle('selected', item.selected);
    });
cb.addEventListener('click', e => e.stopPropagation());
    
    div.appendChild(cb); div.appendChild(img); div.appendChild(info); div.appendChild(qualWrap);
    container.appendChild(div);
  });
}

// ── Refresh collection link picker from links-container ───
function refreshCollectionLinkPicker() {
  const picker = document.getElementById('collection-link-picker');
  if (!picker) return;
  const personName = document.getElementById('ititle').value.trim();
  const personId   = meta.tmdb_id;

  const autoLinks = personName ? [
    { name: 'Letterboxd', url: `https://letterboxd.com/search/${encodeURIComponent(personName)}/` },
    { name: 'Allociné',   url: `https://www.allocine.fr/rechercher/?q=${encodeURIComponent(personName)}` },
    { name: 'TMDB',       url: personId ? `https://www.themoviedb.org/person/${personId}` : '' },
    { name: 'Wikipedia',  url: `https://fr.wikipedia.org/wiki/${encodeURIComponent(personName)}` }
  ].filter(l => l.url) : [];

  const manualLinks = getLinks();
  const allLinks = [...manualLinks, ...autoLinks];

  if (!allLinks.length) {
    picker.innerHTML = '<div class="link-picker-none">Recherche un acteur/réalisateur pour voir les liens disponibles.</div>';
    return;
  }

  picker.innerHTML = '<div class="link-picker-label">Quel lien attacher à chaque film importé ?</div>'
    + allLinks.map((l, i) => `
      <label class="link-picker-option">
        <input type="radio" name="col-link-pick" value="${i}" ${i===0?'checked':''}>
        <div>
          <div class="link-picker-option-text">${escapeHtml(l.name)}</div>
          <div class="link-picker-option-url">${escapeHtml(l.url)}</div>
        </div>
      </label>`).join('');

  picker._allLinks = allLinks;
}

let _importingCol = false;
async function importSelectedFilms() {
  if (_importingCol) return;
  const rawSelected = currentFilmography.filter(item => item.selected);
  if (!rawSelected.length) { alert('Aucun film sélectionné.'); return; }

  // Dédupliquer la sélection par ID TMDB
  const seenIds = new Set();
  const toImport = rawSelected.filter(item => {
    const id = item.movie && item.movie.id;
    if (!id || seenIds.has(id)) return false;
    seenIds.add(id);
    return true;
  });

  const btn = document.getElementById('importSelectedFilmsBtn');
  _importingCol = true;
  if (btn) { btn.disabled = true; btn.textContent = '⏳ Import en cours...'; }

  // Vider immédiatement la sélection pour empêcher tout double import
  currentFilmography = [];
  document.getElementById('filmography-list').innerHTML = '';

  const picker   = document.getElementById('collection-link-picker');
  const allLinks = picker._allLinks || getLinks();
  let chosenLink = null;
  if (allLinks.length) {
    const picked = document.querySelector('input[name="col-link-pick"]:checked');
    const idx    = picked ? parseInt(picked.value) : 0;
    chosenLink   = allLinks[idx] || allLinks[0];
  }

  let imported = 0, skipped = 0;
  try {
    ss('loading', `Import 0/${toImport.length}...`);
    for (const item of toImport) {
      const movie   = item.movie;
      const quality = item.quality;
      const linkUrl = chosenLink ? chosenLink.url : '';

      // Éviter d'ajouter un doublon exact (même tmdb_id + qualité + lien)
      const alreadyExists = movies.some(ex =>
        ex.tmdb_id === movie.id &&
        (ex.quality || '1l') === quality &&
        (ex.link || '') === linkUrl
      );
      if (alreadyExists) { skipped++; continue; }

      const poster  = movie._anilist ? (movie._poster_url || '') : (movie.poster_path ? `https://image.tmdb.org/t/p/w342${movie.poster_path}` : '');
      let runtime   = 0;
      if (!movie._anilist) {
        try {
          const d    = await fetch(`https://api.themoviedb.org/3/movie/${movie.id}?api_key=${TK}`);
          const data = await d.json();
          runtime = data.runtime || 0;
        } catch(e) {}
      }
      const sharedLinks = chosenLink ? [{ name: chosenLink.name || 'Regarder', url: chosenLink.url }] : [];
      const newMovie = {
        title:        movie.title,
        link:         linkUrl,
        links:        sharedLinks,
        quality,
        poster,
        release_date: movie.release_date || '',
        popularity:   movie.popularity   || 0,
        vote_average: movie.vote_average || 0,
        tags:         (Array.isArray(movie.genre_ids) && movie.genre_ids.includes(16)) ? ['Animation'] : [],
        runtime,
        tmdb_id:      movie.id,
        media_type:   'movie',
        person_role:  meta.person_role || '',
        person_id:    meta.tmdb_id || null,
        person_name:  document.getElementById('ititle').value.trim() || ''
      };
      await addM(newMovie);
      imported++;
      ss('loading', `Import ${imported}/${toImport.length}...`);
    }
    ss('ok', `${imported} film(s) importé(s) !`);
    alert(`✅ ${imported} film(s) importé(s).${skipped ? ` (${skipped} doublon(s) ignoré(s))` : ''}${chosenLink ? ' Lien "' + (chosenLink.name || chosenLink.url) + '" attaché à chacun.' : ''}`);
    document.getElementById('status').textContent = '';
    render();
  } finally {
    _importingCol = false;
    if (btn) { btn.disabled = false; btn.textContent = '⬇ Importer les films sélectionnés'; }
  }
}

// ══════════════════════════════════════════════════
//  SAGA POSTERS
// ══════════════════════════════════════════════════
async function loadSagaPosters() {
  const sagaId = meta.tmdb_id;
  if (!sagaId) { alert('Aucun TMDB ID pour cette saga. Cherchez d\'abord via le bouton Chercher.'); return; }
  try {
    const res  = await fetch(`https://api.themoviedb.org/3/collection/${sagaId}?api_key=${TK}&language=en-US`);
    const data = await res.json();
    const parts = (data.parts || []).filter(p => p.poster_path);
    if (!parts.length) { alert('Aucun film trouvé dans cette collection.'); return; }
    const container = document.getElementById('saga-posters-grid');
    container.innerHTML = '';
    parts.forEach(p => {
      const url    = `https://image.tmdb.org/t/p/w342${p.poster_path}`;
      const item   = document.createElement('div');
      item.className = 'saga-poster-item';
      const img    = document.createElement('img');
      img.src = url; img.loading = 'lazy';
      const lbl    = document.createElement('div');
      lbl.className = 'saga-poster-label';
      lbl.textContent = p.title.slice(0,15);
      item.onclick = () => {
        selPoster = url; showCurrentPoster(url);
        container.querySelectorAll('img').forEach(i => i.classList.remove('selected'));
        img.classList.add('selected');
      };
      item.appendChild(img); item.appendChild(lbl);
      container.appendChild(item);
    });
  } catch(e) { alert('Erreur lors du chargement des films de la saga.'); }
}

// ══════════════════════════════════════════════════
//  SAGA FILMOGRAPHY (inline in add/edit modal)
// ══════════════════════════════════════════════════

function refreshSagaLinkPicker() {
  const picker = document.getElementById('saga-link-picker');
  if (!picker) return;
  const sagaName = document.getElementById('ititle').value.trim();
  const sagaId   = meta.tmdb_id;

  const autoLinks = sagaName ? [
    { name: 'Letterboxd', url: `https://letterboxd.com/search/${encodeURIComponent(sagaName)}/` },
    { name: 'Allociné',   url: `https://www.allocine.fr/rechercher/?q=${encodeURIComponent(sagaName)}` },
    { name: 'TMDB',       url: sagaId ? `https://www.themoviedb.org/collection/${sagaId}` : '' }
  ].filter(l => l.url) : [];

  const manualLinks = getLinks();
  const allLinks = [...manualLinks, ...autoLinks];

  if (!allLinks.length) {
    picker.innerHTML = '<div class="link-picker-none">Recherche une saga pour voir les liens disponibles.</div>';
    return;
  }

  picker.innerHTML = '<div class="link-picker-label">Quel lien attacher à chaque film importé ?</div>'
    + allLinks.map((l, i) => `
      <label class="link-picker-option">
        <input type="radio" name="saga-link-pick" value="${i}" ${i===0?'checked':''}>
        <div>
          <div class="link-picker-option-text">${escapeHtml(l.name)}</div>
          <div class="link-picker-option-url">${escapeHtml(l.url)}</div>
        </div>
      </label>`).join('');

  picker._allLinks = allLinks;
}

async function loadFilmographyForSaga() {
  const st = document.getElementById('status');

  // ── AniList source ──────────────────────────────
  if (meta._source === 'anilist' && meta.anilist_id) {
    st.textContent = 'Chargement depuis AniList...';
    try {
      const aniRes = await fetch('https://graphql.anilist.co', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          query: `query($id:Int){Media(id:$id,type:ANIME){relations{edges{relationType(version:2) node{id title{romaji english french}coverImage{large}startDate{year}episodes type format popularity}}}}}`,
          variables: { id: meta.anilist_id }
        })
      });
      const aniData = await aniRes.json();
      const edges = aniData?.data?.Media?.relations?.edges || [];
      // Garde seulement les séquelles, prequels, side stories du même univers
      const keep = ['SEQUEL','PREQUEL','SIDE_STORY','ALTERNATIVE','SPIN_OFF','PARENT','SUMMARY'];
      let related = edges
        .filter(e => keep.includes(e.relationType) && ['TV','MOVIE','OVA','ONA','SPECIAL'].includes(e.node.format))
        .map(e => e.node);
      // Ajoute le média principal lui-même
      related.unshift({ id: meta.anilist_id, title: { french: document.getElementById('ititle').value.trim() }, coverImage: { large: selPoster }, startDate: { year: meta.release_date?.slice(0,4) || '' }, format: 'TV' });
      // Déduplique par id
      related = related.filter((m, i, arr) => arr.findIndex(x => x.id === m.id) === i);
      related.sort((a,b) => (a.startDate?.year||9999) - (b.startDate?.year||9999));

      currentSagaFilmography = related.map(m => ({
        movie: {
          id:           m.id,
          title:        m.title.french || m.title.english || m.title.romaji || '?',
          poster_path:  null,
          _poster_url:  m.coverImage?.large || '',
          release_date: m.startDate?.year ? `${m.startDate.year}-01-01` : '',
          popularity:   m.popularity || 0,
          vote_average: 0,
          _anilist:     true
        },
        selected: false,
        quality: '1l'
      }));
      renderSagaFilmographyList();
      st.textContent = `${currentSagaFilmography.length} entrée(s) trouvée(s) sur AniList.`;
      refreshSagaLinkPicker();
    } catch(e) {
      st.textContent = 'Erreur AniList.';
    }
    return;
  }

  // ── TMDB source ─────────────────────────────────
  const sagaId = meta.tmdb_id;
  if (!sagaId) { alert('Aucun ID trouvé. Cherche d\'abord via le bouton Chercher.'); return; }
  st.textContent = 'Chargement depuis TMDB...';
  try {
    const res  = await fetch(`https://api.themoviedb.org/3/collection/${sagaId}?api_key=${TK}&language=en-US`);
    const data = await res.json();
    const parts = (data.parts || []).filter(p => p.poster_path);
    parts.sort((a,b) => (a.release_date||'').localeCompare(b.release_date||''));
    if (!parts.length) { st.textContent = 'Aucun film trouvé dans cette saga.'; return; }
    currentSagaFilmography = parts.map(movie => ({ movie, selected: false, quality: '1l' }));
    renderSagaFilmographyList();
    st.textContent = `${parts.length} films trouvés.`;
    refreshSagaLinkPicker();
  } catch(e) {
    st.textContent = 'Erreur lors du chargement.';
  }
}

function renderSagaFilmographyList() {
  const container = document.getElementById('saga-filmography-list');
  if (!container) return;
  container.innerHTML = '';
  if (!currentSagaFilmography.length) {
    container.innerHTML = '<div style="text-align:center;padding:2rem;color:var(--muted2)">Aucun film trouvé</div>';
    return;
  }
  currentSagaFilmography.forEach((item, idx) => {
    const movie = item.movie;
    const div   = document.createElement('div');
    div.className = 'filmo-item' + (item.selected ? ' selected' : '');

    const cb = document.createElement('input');
    cb.type = 'checkbox'; cb.checked = item.selected;
    cb.addEventListener('change', () => {
      item.selected = cb.checked;
      div.classList.toggle('selected', item.selected);
    });

    const img = document.createElement('img');
    img.src     = `https://image.tmdb.org/t/p/w92${movie.poster_path}`;
    img.alt     = movie.title;
    img.loading = 'lazy';

    const info = document.createElement('div');
    info.className = 'filmo-item-info';
    info.innerHTML = `<div class="filmo-item-title">${escapeHtml(movie.title)}</div><div class="filmo-item-year">${movie.release_date ? movie.release_date.slice(0,4) : 'N/A'}</div>`;

    const qualWrap = document.createElement('div');
    qualWrap.className = 'filmo-item-quality';
    const sel = document.createElement('select');
    sel.innerHTML = `
      <option value="4kr" ${item.quality==='4kr'?'selected':''}>💎 4K Remux</option>
      <option value="4kl" ${item.quality==='4kl'?'selected':''}>✨ 4K Light</option>
      <option value="1r"  ${item.quality==='1r' ?'selected':''}>🍀 1080p Remux</option>
      <option value="1l"  ${item.quality==='1l' ?'selected':''}>🎬 1080p Light</option>`;
    sel.addEventListener('change', () => { item.quality = sel.value; });
    qualWrap.appendChild(sel);

    div.addEventListener('click', e => {
      if (e.target === cb || e.target === sel || e.target.tagName === 'OPTION') return;
      cb.checked    = !cb.checked;
      item.selected = cb.checked;
      div.classList.toggle('selected', item.selected);
    });

    div.appendChild(cb); div.appendChild(img); div.appendChild(info); div.appendChild(qualWrap);
    container.appendChild(div);
  });
}

let _importingSaga = false;
async function importSelectedSagaFilms() {
  if (_importingSaga) return;
  const rawSelected = currentSagaFilmography.filter(item => item.selected);
  if (!rawSelected.length) { alert('Aucun film sélectionné.'); return; }

  // Dédupliquer la sélection par ID
  const seenIds = new Set();
  const toImport = rawSelected.filter(item => {
    const id = item.movie && item.movie.id;
    if (!id || seenIds.has(id)) return false;
    seenIds.add(id);
    return true;
  });

  const btn = document.getElementById('importSelectedSagaFilmsBtn');
  _importingSaga = true;
  if (btn) { btn.disabled = true; btn.textContent = '⏳ Import en cours...'; }

  // Vider immédiatement la sélection pour empêcher tout double import
  currentSagaFilmography = [];
  document.getElementById('saga-filmography-list').innerHTML = '';

  const picker   = document.getElementById('saga-link-picker');
  const allLinks = picker._allLinks || getLinks();
  let chosenLink = null;
  if (allLinks.length) {
    const picked = document.querySelector('input[name="saga-link-pick"]:checked');
    const idx    = picked ? parseInt(picked.value) : 0;
    chosenLink   = allLinks[idx] || allLinks[0];
  }

  let imported = 0, skipped = 0;
  try {
    ss('loading', `Import 0/${toImport.length}...`);
    for (const item of toImport) {
      const movie   = item.movie;
      const quality = item.quality;
      const linkUrl = chosenLink ? chosenLink.url : '';

      // Éviter d'ajouter un doublon exact (même tmdb_id + qualité + lien)
      const alreadyExists = movies.some(ex =>
        ex.tmdb_id === movie.id &&
        (ex.quality || '1l') === quality &&
        (ex.link || '') === linkUrl
      );
      if (alreadyExists) { skipped++; continue; }

      const poster  = movie._anilist ? (movie._poster_url || '') : (movie.poster_path ? `https://image.tmdb.org/t/p/w342${movie.poster_path}` : '');
      let runtime   = 0;
      if (!movie._anilist) {
        try {
          const d    = await fetch(`https://api.themoviedb.org/3/movie/${movie.id}?api_key=${TK}`);
          const data = await d.json();
          runtime = data.runtime || 0;
        } catch(e) {}
      }
      const sharedLinks = chosenLink ? [{ name: chosenLink.name || 'Regarder', url: chosenLink.url }] : [];
      const newMovie = {
        title:        movie.title,
        link:         linkUrl,
        links:        sharedLinks,
        quality,
        poster,
        release_date: movie.release_date || '',
        popularity:   movie.popularity   || 0,
        vote_average: movie.vote_average || 0,
        tags:         movie._anilist ? ['Anime'] : ((Array.isArray(movie.genre_ids) && movie.genre_ids.includes(16)) ? ['Animation'] : []),
        runtime,
        tmdb_id:      movie._anilist ? null : movie.id,
        anilist_id:   movie._anilist ? movie.id : null,
        media_type:   'movie',
        person_role:  '',
        saga_id:      meta.tmdb_id || null,
        saga_name:    document.getElementById('ititle').value.trim() || ''
      };
      await addM(newMovie);
      imported++;
      ss('loading', `Import ${imported}/${toImport.length}...`);
    }
    ss('ok', `${imported} film(s) importé(s) !`);
    alert(`✅ ${imported} film(s) importé(s).${skipped ? ` (${skipped} doublon(s) ignoré(s))` : ''}`);
    document.getElementById('status').textContent = '';
    render();
  } finally {
    _importingSaga = false;
    if (btn) { btn.disabled = false; btn.textContent = '⬇ Importer les films sélectionnés'; }
  }
}

function rebindSagaButtons() {
  const loadBtn = document.getElementById('loadSagaFilmsBtn');
  const newLoadBtn = loadBtn.cloneNode(true);
  loadBtn.parentNode.replaceChild(newLoadBtn, loadBtn);
  newLoadBtn.addEventListener('click', loadFilmographyForSaga);

  const importBtn = document.getElementById('importSelectedSagaFilmsBtn');
  const newImportBtn = importBtn.cloneNode(true);
  importBtn.parentNode.replaceChild(newImportBtn, importBtn);
  newImportBtn.addEventListener('click', importSelectedSagaFilms);

  refreshSagaLinkPicker();
}
  
// ══════════════════════════════════════════════════
//  SMART COLLECTIONS TAB
// ══════════════════════════════════════════════════
let scActiveTab = 'actors';
  
function isAnimationEntry(m) {
  if (!m) return false;
  if (m.anilist_id || m._anilist) return true;
  if (Array.isArray(m.genre_ids) && m.genre_ids.includes(16)) return true;
  return (m.tags || []).some(t => {
    const low = String(t).toLowerCase().trim();
    return low === 'animation' || low === 'anime' || low === '16';
  });
}

// ══════════════════════════════════════════════════
//  ENRICHISSEMENT TMDB (casting + réalisateur)
// ══════════════════════════════════════════════════
let enrichRunning = false;

async function startEnrich() {
  if (enrichRunning) return;
  enrichRunning = true;

  const toEnrich = movies.filter(m =>
    (m.media_type === 'movie' || m.media_type === 'tv') &&
    m.tmdb_id &&
    (!m._credits || !m._credits.length || !m._person_photos || Object.keys(m._person_photos || {}).length === 0 || !m.tags || !m.tags.length || (!m._tmdb_collection && !m._enriched))
  );

  const bar    = document.getElementById('enrich-bar');
  const prog   = document.getElementById('enrich-progress');
  const status = document.getElementById('enrich-status');
  const detail = document.getElementById('enrich-detail');

  bar.style.display = 'block';

  if (!toEnrich.length) {
    status.textContent = '✅ Tout est déjà enrichi';
    detail.textContent = 'Aucun nouveau film à traiter.';
    enrichRunning = false;
    buildSmartCollections();
    return;
  }

  status.textContent = `0 / ${toEnrich.length}`;
  detail.textContent = 'Démarrage...';

  let done = 0;
  for (const m of toEnrich) {
    const idx = movies.indexOf(m);
    detail.textContent = '"' + m.title + '"';

    try {
      // ── 1. Crédits (acteurs + réalisateur) ──────────────────
      const credEndpoint = m.media_type === 'tv'
        ? 'https://api.themoviedb.org/3/tv/' + m.tmdb_id + '/credits?api_key=' + TK + '&language=en-US'
        : 'https://api.themoviedb.org/3/movie/' + m.tmdb_id + '/credits?api_key=' + TK + '&language=en-US';
      const credData = await (await fetch(credEndpoint)).json();

      const isAnimMovie = isAnimationEntry(m);
      const cast = isAnimMovie ? [] : (credData.cast || [])
        .filter(p => !/\((voice|voix)\)/i.test(p.character || ''))
        .slice(0, 5)
        .map(p => ({ id: p.id, name: p.name, role: 'Acting', character: p.character || '', popularity: p.popularity || 0 }));
      const directors = (credData.crew || []).filter(p => p.job === 'Director').slice(0, 2).map(p => ({ id: p.id, name: p.name, role: 'Directing', popularity: p.popularity || 0 }));
      const credits = [...cast, ...directors];

      const _person_photos = {};
      [...(credData.cast || []).slice(0,5), ...(credData.crew || []).filter(p => p.job === 'Director').slice(0,2)]
        .forEach(p => { if (p.profile_path) _person_photos[String(p.id)] = 'https://image.tmdb.org/t/p/w185' + p.profile_path; });

      // ── 2. Détails du film (belongs_to_collection) ───────────
      let _tmdb_collection = m._tmdb_collection || null;
      try {
        const detailEndpoint = m.media_type === 'tv'
          ? 'https://api.themoviedb.org/3/tv/' + m.tmdb_id + '?api_key=' + TK + '&language=en-US'
          : 'https://api.themoviedb.org/3/movie/' + m.tmdb_id + '?api_key=' + TK + '&language=en-US';
        const detailData = await (await fetch(detailEndpoint)).json();
        if (Array.isArray(detailData.genres) && detailData.genres.length) {
          if (!Array.isArray(m.tags) || !m.tags.length) {
            m.tags = detailData.genres.map(g => g.name).filter(Boolean);
          }
          if (detailData.genres.some(g => g.id === 16 || String(g.name).toLowerCase() === 'animation')) {
            if (!m.tags.some(t => String(t).toLowerCase() === 'animation')) m.tags.push('Animation');
            credits.splice(0, credits.length, ...directors);
          }
        }
        if (detailData.belongs_to_collection) {
          _tmdb_collection = {
            id:     detailData.belongs_to_collection.id,
            name:   detailData.belongs_to_collection.name,
            poster: detailData.belongs_to_collection.poster_path
              ? 'https://image.tmdb.org/t/p/w342' + detailData.belongs_to_collection.poster_path
              : null
          };
        }
      } catch(e) {}

      // ── 3. Si pas de collection TMDB → chercher via /search/collection ──
      if (!_tmdb_collection) {
        try {
          // Extraire le mot principal du titre (ignore les articles, chiffres romains, etc.)
          const stopWords = new Set(['the','a','an','le','la','les','de','du','des','et','and','of','in','l','d']);
          const titleWords = m.title.toLowerCase()
            .replace(/[^\w\s]/g, '')
            .split(/\s+/)
            .filter(w => w.length > 3 && !stopWords.has(w) && !/^\d+$/.test(w));

          if (titleWords.length > 0) {
            // Chercher avec le mot le plus long/significatif
            const searchWord = titleWords.sort((a,b) => b.length - a.length)[0];
            const colRes = await fetch('https://api.themoviedb.org/3/search/collection?api_key=' + TK + '&language=en-US&query=' + encodeURIComponent(searchWord));
            const colData = await colRes.json();
            const results = colData.results || [];

            // Trouver une collection dont le nom contient un mot du titre du film
            const match = results.find(col => {
              const colName = col.name.toLowerCase();
              return titleWords.some(w => colName.includes(w));
            });

            if (match) {
              // Vérifier que ce film fait bien partie de cette collection
              const colDetail = await (await fetch('https://api.themoviedb.org/3/collection/' + match.id + '?api_key=' + TK + '&language=en-US')).json();
              const partIds = (colDetail.parts || []).map(p => p.id);
              if (partIds.includes(m.tmdb_id)) {
                _tmdb_collection = {
                  id:     match.id,
                  name:   match.name,
                  poster: match.poster_path ? 'https://image.tmdb.org/t/p/w342' + match.poster_path : null
                };
              }
            }
          }
        } catch(e) {}
      }

      const updated = { ...m, tags: m.tags || [], _enriched: true, _credits: credits, _tmdb_collection, _person_photos };
      // Sauvegarde silencieuse (sans re-render de toute la grille à chaque film)
      if (idx >= 0 && await updMSilent(idx, updated)) movies[idx] = updated;

    } catch(e) { /* erreur silencieuse */ }

    done++;
    prog.style.width   = Math.round((done / toEnrich.length) * 100) + '%';
    status.textContent = done + ' / ' + toEnrich.length;
    await new Promise(r => setTimeout(r, 300));
  }

  // ── 4. Fallback : mots communs dans les titres ────────────
  // Pour les franchises que TMDB ne connaît pas du tout
  detail.textContent = 'Détection des franchises par titre...';
  const titleGroupMap = {};
  const stopWords2 = new Set(['the','a','an','le','la','les','de','du','des','et','and','of','in','l','d','film','part','episode','chapitre']);
  movies.forEach(m => {
    if (m.media_type !== 'movie' && m.media_type !== 'tv') return;
    if (m._tmdb_collection) return; // déjà groupé
    const words = m.title.toLowerCase().replace(/[^\w\s]/g,'').split(/\s+/)
      .filter(w => w.length > 6 && !stopWords2.has(w) && !/^\d+$/.test(w));
    words.forEach(w => {
      if (!titleGroupMap[w]) titleGroupMap[w] = [];
      if (!titleGroupMap[w].includes(m)) titleGroupMap[w].push(m);
    });
  });
  // Sauvegarder les groupes de titres détectés sur chaque film
  for (const [word, films] of Object.entries(titleGroupMap)) {
    if (films.length < 3) continue;
    // Vérifier que le mot est au début du titre (premier ou deuxième mot) pour éviter les faux positifs
    const allStartWithWord = films.every(f => {
      const firstWords = f.title.toLowerCase().replace(/[^\w\s]/g,'').split(/\s+/).slice(0,2);
      return firstWords.some(w => w === word);
    });
    if (!allStartWithWord) continue;
    // Trouver le titre le plus représentatif (le plus court contenant le mot)
    const representative = films.sort((a,b) => a.title.length - b.title.length)[0];
    for (const fm of films) {
      const fidx = movies.indexOf(fm);
      if (fidx < 0) continue;
      const existing = fm._title_franchise || [];
      if (!existing.includes(word)) {
        const updated2 = { ...fm, _title_franchise: [...existing, word], _franchise_label: representative.title };
        await updM(fidx, updated2);
      }
    }
  }

  detail.textContent  = '✅ ' + done + ' film(s) enrichi(s) !';
  status.textContent  = 'Terminé';
  enrichRunning = false;
  render();
  buildSmartCollections();
}
  
// ── Recherche du header : films sur l'accueil, acteurs / réalisateurs / sagas dans Collections & Sagas
var scSearchMode = false;
var _libSearchSaved = '';
const SB_PLACEHOLDER_LIB = 'Rechercher un film, une série, un genre…';
const SB_PLACEHOLDER_SC  = 'Rechercher un acteur, un réalisateur, une saga…';

function onHeaderSearch(v) {
  if (scSearchMode) { filterScGroups(v); return; }
  if (v.trim()) showAllFilms();
  render();
}

function setScSearchMode(on) {
  const sb = document.getElementById('sb');
  if (!sb || on === scSearchMode) return;
  scSearchMode = on;
  if (on) {
    _libSearchSaved = sb.value;          // on garde la recherche films de côté
    sb.value = '';
    sb.placeholder = SB_PLACEHOLDER_SC;
  } else {
    sb.value = _libSearchSaved;          // et on la restaure en revenant
    sb.placeholder = SB_PLACEHOLDER_LIB;
  }
  const mob = document.querySelector('.mobile-search-bar');
  if (mob) mob.value = sb.value;
}

function openSmartCollections() {
  document.getElementById('sc-page').style.display = 'flex';
  setScSearchMode(true);
  // Un enrichissement tourne encore : on réaffiche sa progression
  if (enrichRunning) { const eb = document.getElementById('enrich-bar'); if (eb) eb.style.display = 'block'; }
  buildSmartCollections();
  const q = document.getElementById('sb')?.value || '';
  if (q) filterScGroups(q);
}

function filterScGroups(q) {
  q = (q || '').toLowerCase().trim();
  document.querySelectorAll('.sc-group').forEach(card => {
    const name = (card.querySelector('.sc-group-name')?.textContent || '').toLowerCase();
    card.style.display = (!q || name.includes(q)) ? '' : 'none';
  });
  document.querySelectorAll('.sc-pc-wrap .person-card').forEach(card => {
    const name = (card.querySelector('.person-name')?.textContent || '').toLowerCase();
    card.style.display = (!q || name.includes(q)) ? '' : 'none';
  });
}

function switchPeopleTab(tab, btn) {
  document.getElementById('sc-people-directors').style.display = tab === 'directors' ? '' : 'none';
  document.getElementById('sc-people-actors').style.display   = tab === 'actors'    ? '' : 'none';
  document.querySelectorAll('.sc-people-tab').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  // On garde la recherche en cours et on la réapplique sur le nouvel onglet
  filterScGroups(scSearchMode ? (document.getElementById('sb')?.value || '') : '');
}

function switchScTab(tabId) {
  scActiveTab = tabId;
  document.querySelectorAll('.sc-tab-panel').forEach(panel => panel.style.display = 'none');
  const targetPanel = document.getElementById('sc-tab-' + tabId);
  if (targetPanel) targetPanel.style.display = 'block';
  document.querySelectorAll('.sc-tab-btn').forEach(btn => btn.classList.remove('active'));
  const activeBtn = document.querySelector(`.sc-tab-btn[onclick*="${tabId}"]`);
  if (activeBtn) activeBtn.classList.add('active');
}
  
function closeSmartCollections() {
  document.getElementById('sc-page').style.display = 'none';
  setScSearchMode(false);
  setNavActive(null);
  // On masque la barre, mais l'enrichissement en cours continue (et reste verrouillé)
  const enrichBar = document.getElementById('enrich-bar');
  if (enrichBar) enrichBar.style.display = 'none';
}
// ── Sagas : fusion des doublons + affiche de repli ─────────────────
// Nom normalisé : sans emoji, accents, « collection », « saga », articles…
function normSagaName(name) {
  return String(name || '')
    .replace(/^[^\p{L}\p{N}]+/u, '')
    .toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/\b(the|la|le|les|l|collection|collections|saga|sagas|integrale|trilogie|trilogy|franchise|films?|movies?)\b/g, ' ')
    .replace(/[^a-z0-9]+/g, ' ').trim();
}
function sagaFilmKey(m) { return m.tmdb_id ? 'id:' + String(m.tmdb_id) : 't:' + normFilmTitle(m.title); }

function mergeSagaGroups(groups) {
  // Union-find simple : deux groupes sont la même saga s'ils partagent
  // un id de collection TMDB, un film en commun, ou le même nom normalisé
  const parent = groups.map((_, i) => i);
  const find = i => parent[i] === i ? i : (parent[i] = find(parent[i]));
  const unite = (a, b) => { a = find(a); b = find(b); if (a !== b) parent[b] = a; };
  const byKey = {};
  const link = (key, i) => { if (!key) return; if (byKey[key] == null) byKey[key] = i; else unite(byKey[key], i); };

  // person_id = identifiant d'un ACTEUR/réalisateur pour les films venant d'une fiche Collection :
  // on ne s'en sert que s'il correspond réellement à une fiche Saga, sinon toutes les sagas
  // d'un même acteur (ex. De Niro) seraient collées ensemble.
  const sagaFicheIds = new Set(movies.filter(m => m.media_type === 'saga' && m.tmdb_id).map(m => String(m.tmdb_id)));
  groups.forEach((g, i) => {
    const colId = g.tmdbCollectionId || (g._sagaFiche && g._sagaFiche.tmdb_id);
    if (colId) link('col:' + String(colId), i);
    const n = normSagaName(g.name);
    if (n) link('name:' + n, i);
    g.films.forEach(f => {
      const sid = f.saga_id || f.person_id;
      if (sid && sagaFicheIds.has(String(sid))) link('col:' + String(sid), i);
    });
  });
  // Un film présent dans deux groupes (ex. fiche Saga + collection TMDB) = même saga
  const filmOwner = {};
  groups.forEach((g, i) => g.films.forEach(f => {
    const k = sagaFilmKey(f);
    if (filmOwner[k] == null) filmOwner[k] = i;
    else if (find(filmOwner[k]) !== find(i)) {
      // Seulement si le nom se ressemble aussi (évite de fusionner deux sagas différentes via un crossover)
      const a = normSagaName(groups[filmOwner[k]].name), b = normSagaName(g.name);
      if (a && b && (a.includes(b) || b.includes(a))) unite(filmOwner[k], i);
    }
  }));

  const clusters = {};
  groups.forEach((g, i) => { (clusters[find(i)] = clusters[find(i)] || []).push(g); });

  return Object.values(clusters).map(list => {
    const uniqueCount = g => new Set(g.films.map(sagaFilmKey)).size;
    // On garde le groupe qui a le plus de films comme base (nom, affiche)
    list.sort((a, b) => uniqueCount(b) - uniqueCount(a) || (b.poster ? 1 : 0) - (a.poster ? 1 : 0));
    const base = list[0];
    const merged = { ...base, films: [] };
    const seen = new Set();
    list.forEach(g => g.films.forEach(f => {
      const k = sagaFilmKey(f);
      if (seen.has(k)) return;
      seen.add(k); merged.films.push(f);
    }));
    if (!merged.poster) merged.poster = (list.find(g => g.poster) || {}).poster || null;
    if (!merged.tmdbCollectionId) merged.tmdbCollectionId = (list.find(g => g.tmdbCollectionId) || {}).tmdbCollectionId || null;
    if (!merged._sagaFiche) merged._sagaFiche = (list.find(g => g._sagaFiche) || {})._sagaFiche;
    // Pas d'affiche : celle du premier film (par date de sortie)
    if (!merged.poster && merged.films.length) {
      const first = [...merged.films]
        .filter(f => f.poster)
        .sort((a, b) => (a.release_date || '9999').localeCompare(b.release_date || '9999'))[0];
      if (first) merged.poster = first.poster;
    }
    return merged;
  });
}

function buildSmartCollections() {
  const actorMap = {};
  const directorMap = {};
  const universeMap = {};

  // Recenser toutes les sagas et collections TMDB pour éviter qu'elles polluent l'onglet Collections
  const sagaIdSet = new Set();
  const sagaNameSet = new Set();
  movies.forEach(s => {
    if (s.media_type === 'saga') {
      if (s.tmdb_id) sagaIdSet.add(String(s.tmdb_id));
      if (s.title) sagaNameSet.add(s.title.toLowerCase().trim());
    }
    if (s._tmdb_collection) {
      if (s._tmdb_collection.id) sagaIdSet.add(String(s._tmdb_collection.id));
      if (s._tmdb_collection.name) sagaNameSet.add(s._tmdb_collection.name.toLowerCase().trim());
    }
  });

  // --- Regroupement par acteurs/réalisateurs (via person_id, person_name ou _credits) ---
  movies.forEach((m) => {
    if (m.media_type !== 'movie' && m.media_type !== 'tv') return;
    const isAnimation = isAnimationEntry(m);

    // Ancienne méthode (fiche Collection) — ignorer si c'est une saga
    if (m.person_id || m.person_name) {
      const pIdStr = m.person_id ? String(m.person_id) : '';
      const pNameLow = (m.person_name || '').toLowerCase().trim();
      const isSagaEntry = (pIdStr && sagaIdSet.has(pIdStr))
        || (pNameLow && sagaNameSet.has(pNameLow))
        || /\b(collection|saga)\b/i.test(pNameLow);

      if (!isSagaEntry) {
        const key = pIdStr || pNameLow;
        const name = m.person_name || key;
        const role = (m.person_role || '').toLowerCase();
        const isDirector = role.includes('directing') || role.includes('réalisa');
        const isVoiceRole = role.includes('voice') || role.includes('doublage');
        if (!isVoiceRole && (isDirector || !isAnimation)) {
          const target = isDirector ? directorMap : actorMap;
          if (!target[key]) target[key] = { id: key, name, films: [], poster: null };
          if (!target[key].films.includes(m)) target[key].films.push(m);
        }
      }
    }

    // Méthode TMDB (_credits)
    if (m._credits && m._credits.length) {
      m._credits.forEach(credit => {
        const key = String(credit.id);
        const name = credit.name;
        const isDirector = (credit.role || '').toLowerCase().includes('directing');
        // Si film d'animation (ID 16 / Animation / Anime), on ignore tout son casting d'acteurs
        if (!isDirector && isAnimation) return;
        const isVoice = /\((voice|voix)\)/i.test(credit.character || '');
        if (isVoice) return;
        const target = isDirector ? directorMap : actorMap;
        if (!target[key]) target[key] = { id: key, name, films: [], poster: null };
        if (!target[key].films.includes(m)) target[key].films.push(m);
      });
    }
  });

  // --- Récupération des posters depuis les fiches Collection ---
  movies.forEach((m) => {
    if (m.media_type !== 'collection') return;
    const key = m.tmdb_id ? String(m.tmdb_id) : m.title.toLowerCase().trim();
    const role = (m.person_role || '').toLowerCase();
    const isDirector = role.includes('directing') || role.includes('réalisa');
    const target = isDirector ? directorMap : actorMap;
    if (target[key]) target[key].poster = m.poster || null;
  });

  // Récupérer les photos depuis _person_photos déjà stocké sur les films (uniquement si la personne est dans _credits du film)
  [actorMap, directorMap].forEach(map => {
    Object.values(map).forEach(g => {
      if (g.poster) return;
      for (const film of g.films) {
        const inCredits = (film._credits || []).some(c => String(c.id) === String(g.id));
        if (inCredits && film._person_photos && film._person_photos[String(g.id)]) {
          g.poster = film._person_photos[String(g.id)];
          break;
        }
      }
    });
  });
  
  // --- Regroupement par sagas (fiches Saga) ---
  movies.forEach((m) => {
    if (m.media_type !== 'movie' && m.media_type !== 'tv') return;
    const sid = m.saga_id || m.person_id;
    if (!sid) return;
    const saga = movies.find(s => s.media_type === 'saga' && s.tmdb_id && String(s.tmdb_id) === String(sid));
    if (!saga) return;
    const key = 'saga_' + String(sid);
    if (!universeMap[key]) universeMap[key] = { name: '⚡ ' + saga.title, films: [], poster: saga.poster || null };
    if (!universeMap[key].films.includes(m)) universeMap[key].films.push(m);
  });

  // --- Regroupement par sagas TMDB (_tmdb_collection) ---
  movies.forEach((m) => {
    if (m.media_type !== 'movie' && m.media_type !== 'tv') return;
    if (!m._tmdb_collection) return;
    const col = m._tmdb_collection;
    const key = 'tmdb_col_' + col.id;
    if (!universeMap[key]) universeMap[key] = { name: '🎬 ' + col.name, films: [], poster: col.poster || null, tmdbCollectionId: col.id };
    if (!universeMap[key].films.includes(m)) universeMap[key].films.push(m);
  });

  // --- Filtrage et tri ---
  // Dédupliquer les films dans chaque groupe saga
  Object.values(universeMap).forEach(g => {
    const seen = new Set();
    g.films = g.films.filter(m => {
      const key = m.tmdb_id || m.title;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    });
  });

  const maxPop = g => Math.max(...g.films.map(m => m.popularity || 0), 0);
  const actorGroups    = Object.values(actorMap).filter(g => g.films.length >= 3).sort((a,b) => maxPop(b) - maxPop(a));
  const directorGroups = Object.values(directorMap).filter(g => g.films.length >= 2).sort((a,b) => maxPop(b) - maxPop(a));
  // Ajouter les fiches Saga elles-mêmes même sans films rattachés
  movies.forEach(m => {
    if (m.media_type !== 'saga') return;
    const key = 'saga_fiche_' + (m.tmdb_id || m.title);
    if (universeMap[key]) return;
    const alreadyExists = m.tmdb_id && Object.keys(universeMap).some(k => k === 'saga_' + String(m.tmdb_id));
    if (alreadyExists) return;
    universeMap[key] = { name: m.title, films: [], poster: m.poster || null, _sagaFiche: m };
  });
  const sagaGroups = mergeSagaGroups(Object.values(universeMap))
    .filter(g => g._sagaFiche || g.films.length >= 2)
    // Tri par popularité du film le PLUS populaire de la saga (pas la somme), puis nb de films, puis nom
    .sort((a,b) => maxPop(b) - maxPop(a) || (b.films.length||0) - (a.films.length||0) || String(a.name).localeCompare(String(b.name)));
  
  // Trier acteurs et réalisateurs par nombre de films décroissant
  actorGroups.sort((a,b) => (b.films.length||0) - (a.films.length||0));
  directorGroups.sort((a,b) => (b.films.length||0) - (a.films.length||0));

  // --- Construction des onglets ---
  const tabs = [
    { id: 'actors',    label: `🎭 Collections (${actorGroups.length + directorGroups.length})`, groups: null, isCollections: true, actorGroups, directorGroups },
    { id: 'sagas',     label: `⚡ Univers & Sagas (${sagaGroups.length})`,   groups: sagaGroups }
  ];

  const tabBar = document.getElementById('sc-tabs');
  tabBar.innerHTML = tabs.map(t =>
    `<button class="sc-tab-btn ${scActiveTab === t.id ? 'active' : ''}" onclick="switchScTab('${t.id}')">${t.label}</button>`
  ).join('');

  tabs.forEach(t => {
    const panel = document.getElementById('sc-tab-' + t.id);
    if (!panel) return;

    if (t.isCollections) {
      let html = '<div class="sc-people-tabs">'
        + '<button class="sc-people-tab active" onclick="switchPeopleTab(\'directors\',this)">🎬 Réalisateurs <span class="sc-people-count">' + t.directorGroups.length + '</span></button>'
        + '<button class="sc-people-tab" onclick="switchPeopleTab(\'actors\',this)">🎭 Acteurs <span class="sc-people-count">' + t.actorGroups.length + '</span></button>'
        + '</div>';

      // Réalisateurs (visible par défaut)
      html += '<div id="sc-people-directors">';
      html += t.directorGroups.length
        ? '<div class="sc-pc-wrap" id="sc-pc-directors"></div>'
        : '<div class="sc-empty"><p>Aucun réalisateur trouvé.</p></div>';
      html += '</div>';

      // Acteurs (caché par défaut)
      html += '<div id="sc-people-actors" style="display:none;">';
      html += t.actorGroups.length
        ? '<div class="sc-pc-wrap" id="sc-pc-actors"></div>'
        : '<div class="sc-empty"><p>Aucun acteur trouvé.</p></div>';
      html += '</div>';

      panel.innerHTML = html;
      _scPeopleData = { directors: t.directorGroups, actors: t.actorGroups };
      renderScPeopleCollections();
      return;
    }

    if (!t.groups.length) {
      panel.innerHTML = '<div class="sc-empty"><div class="sc-empty-icon">🎬</div><p>Aucune donnée.</p></div>';
      return;
    }
    const isPeople = false;
    panel.innerHTML = '<div class="sc-section-hdr">'
      + '<div class="sc-section-title">Univers & Sagas</div>'
      + '<div class="sc-section-count">' + t.groups.length + ' saga' + (t.groups.length > 1 ? 's' : '') + '</div>'
      + '</div>'
      + '<div class="sc-section-grid">'
      + t.groups.map(g => renderScGroup(g, false)).join('')
      + '</div>';
  });
}

// ═══════════════════════════════════════════════════════════
//  COMPLÉTION DES FILMOGRAPHIES (Acteurs / Réalisateurs)
//  ownedCount = films possédés · totalCount = filmo TMDB (cache 30 j)
// ═══════════════════════════════════════════════════════════
const PERSON_TOTALS_KEY = 'cv_person_totals_v2';
const PERSON_TOTALS_TTL = 30 * 24 * 3600 * 1000;
var _scPeopleData = { directors: [], actors: [] };
var _personTotals = (() => { try { return JSON.parse(localStorage.getItem(PERSON_TOTALS_KEY) || '{}') || {}; } catch (e) { return {}; } })();
var _personTotalsRunning = false;

function savePersonTotals() {
  try { localStorage.setItem(PERSON_TOTALS_KEY, JSON.stringify(_personTotals)); } catch (e) {}
}

function getPersonTotal(id, role) {
  const e = _personTotals[role + '_' + id];
  if (!e || (Date.now() - e.t) > PERSON_TOTALS_TTL) return null;
  return e.n;
}

function getPersonPop(id, role) {
  const e = _personTotals[role + '_' + id];
  return e && typeof e.pop === 'number' ? e.pop : null;
}

// Compte les films DIFFÉRENTS (les versions 4K / 1080p / doublons d'un même film ne comptent qu'une fois)
function normFilmTitle(t) {
  return String(t || '').toLowerCase()
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/\b(4k|uhd|2160p|1080p|720p|remux|light|hdr|dv|bluray|web-?dl|multi|vf|vostfr)\b/g, '')
    .replace(/\(\s*\d{4}\s*\)|\[[^\]]*\]|\([^)]*\)/g, '')
    .replace(/[^a-z0-9]+/g, ' ').trim();
}
function countUniqueFilms(films) {
  const ids = new Set(), titles = new Set();
  films.forEach(m => { if (m.tmdb_id) { ids.add(String(m.tmdb_id)); titles.add(normFilmTitle(m.title)); } });
  const extra = new Set();
  films.forEach(m => {
    if (m.tmdb_id) return;
    const t = normFilmTitle(m.title);
    if (t && !titles.has(t)) extra.add(t);
  });
  return ids.size + extra.size;
}

// Convertit un groupe (buildSmartCollections) au format attendu par renderPeopleCollection
function scGroupToPerson(g, role) {
  const films = g.films.map(f => typeof f === 'number' ? movies[f] : f).filter(Boolean);
  const ownedCount = countUniqueFilms(films);
  let photo = g.poster || '';
  if (photo && photo.startsWith('/')) photo = 'https://image.tmdb.org/t/p/w342' + photo;
  const isNumericId = /^\d+$/.test(String(g.id || ''));
  const total = isNumericId ? getPersonTotal(g.id, role) : null;
  // Notoriété : popularité TMDB de la personne (cache), sinon celle stockée dans les crédits des films
  let popularity = isNumericId ? getPersonPop(g.id, role) : null;
  if (popularity == null) {
    popularity = 0;
    films.forEach(f => (f._credits || []).forEach(c => {
      if (String(c.id) === String(g.id) && (c.popularity || 0) > popularity) popularity = c.popularity;
    }));
  }
  return {
    popularity,
    id: g.id,
    name: g.label || g.name || '?',
    photoUrl: photo,
    ownedCount,
    // Si le total TMDB est inconnu (pas encore chargé), on affiche au minimum ce qu'on possède
    totalCount: total == null ? 0 : Math.max(total, ownedCount),
    totalKnown: total != null,
    indices: films.map(m => movies.indexOf(m))
  };
}

function renderScPeopleCollections() {
  const q = scSearchMode ? (document.getElementById('sb')?.value || '') : '';
  if (_scPeopleData.directors.length)
    renderPeopleCollection(_scPeopleData.directors.map(g => scGroupToPerson(g, 'directing')), 'sc-pc-directors', 'réalisateurs');
  if (_scPeopleData.actors.length)
    renderPeopleCollection(_scPeopleData.actors.map(g => scGroupToPerson(g, 'acting')), 'sc-pc-actors', 'acteurs');
  if (q) filterScGroups(q);
}

async function fetchPersonTotal(id, role) {
  // Un seul appel : fiche personne (popularité) + filmographie
  const res = await fetch(`https://api.themoviedb.org/3/person/${id}?api_key=${TK}&language=en-US&append_to_response=movie_credits`);
  if (!res.ok) throw new Error('HTTP ' + res.status);
  const person = await res.json();
  const data = person.movie_credits || {};
  const today = new Date().toISOString().slice(0, 10);
  const released = m => m.release_date && m.release_date <= today;
  let list;
  if (role === 'directing') {
    list = (data.crew || []).filter(m => m.job === 'Director' && released(m));
  } else {
    // Même règle que la collection : on exclut les rôles de doublage
    list = (data.cast || []).filter(m => released(m) && !/\((voice|voix)\)/i.test(m.character || ''));
  }
  return { n: new Set(list.map(m => m.id)).size, pop: person.popularity || 0 };
}

async function fetchMissingPersonTotals() {
  if (_personTotalsRunning) return;
  const queue = [];
  [['directing', _scPeopleData.directors], ['acting', _scPeopleData.actors]].forEach(([role, groups]) => {
    groups.forEach(g => {
      if (/^\d+$/.test(String(g.id || '')) && getPersonTotal(g.id, role) == null) queue.push({ id: g.id, role });
    });
  });
  if (!queue.length) return;
  _personTotalsRunning = true;
  let done = 0, lastRender = Date.now();
  const worker = async () => {
    while (queue.length) {
      const job = queue.shift();
      try {
        const r = await fetchPersonTotal(job.id, job.role);
        _personTotals[job.role + '_' + job.id] = { n: r.n, pop: r.pop, t: Date.now() };
      } catch (e) { /* on réessaiera à la prochaine ouverture */ }
      done++;
      if (Date.now() - lastRender > 1200) { lastRender = Date.now(); savePersonTotals(); renderScPeopleCollections(); }
    }
  };
  try {
    await Promise.all([worker(), worker(), worker(), worker()]);
  } finally {
    _personTotalsRunning = false;
    savePersonTotals();
    renderScPeopleCollections();
  }
}

function openPersonCollection(containerId, cardEl) {
  const p = (cardEl && cardEl._person) || null;
  if (!p) return;
  openScDetail(p.indices, p.name, p.photoUrl || '', null);
}

// ── Sélection manuelle « À la une » (stockée dans Supabase, ligne de config) ──
var _featuredPeople = new Set((() => { try { return JSON.parse(localStorage.getItem('cv_featured_people') || '[]'); } catch (e) { return []; } })());
var _configRowId = null;

function featuredKey(role, id) { return role + '_' + id; }

async function saveFeaturedPeople() {
  const list = [..._featuredPeople];
  try { localStorage.setItem('cv_featured_people', JSON.stringify(list)); } catch (e) {}
  const payload = { media_type: '_config', featured_people: list };
  try {
    const r = _configRowId
      ? await fetch(`${SU}/rest/v1/movies?id=eq.${_configRowId}`, { method: 'PATCH', headers: { ...H, Prefer: 'return=minimal' }, body: JSON.stringify({ data: payload }) })
      : await fetch(`${SU}/rest/v1/movies`, { method: 'POST', headers: { ...H, Prefer: 'return=representation' }, body: JSON.stringify({ data: payload }) });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    if (!_configRowId) { const rows = await r.json(); _configRowId = rows[0] && rows[0].id; }
    ss('ok', 'Synchronisé');
    return true;
  } catch (e) {
    console.warn('Sélection À la une non sauvegardée', e);
    ss('error', 'Sélection non sauvegardée');
    return false;
  }
}

function toggleFeaturedPerson(ev, role, id) {
  ev.stopPropagation();
  if (!isAdmin) return;
  const k = featuredKey(role, id);
  if (_featuredPeople.has(k)) _featuredPeople.delete(k); else _featuredPeople.add(k);
  renderScPeopleCollections();
  saveFeaturedPeople();
}

function renderPeopleCollection(peopleList, containerId, roleLabel = "acteurs") {
  const container = document.getElementById(containerId);
  if (!container) return;
  const role = containerId === 'sc-pc-directors' ? 'directing' : 'acting';
  const roleSingular = role === 'directing' ? 'Réalisateur' : 'Acteur';

  const enriched = peopleList
    .map(p => {
      const owned = p.ownedCount;
      const total = p.totalCount;
      const pct = total > 0 ? Math.round((owned / total) * 100) : 0;
      return { ...p, owned, total, pct, featured: _featuredPeople.has(featuredKey(role, p.id)) };
    })
    // Tri de base : nombre de films possédés
    .sort((a, b) => b.owned - a.owned || a.name.localeCompare(b.name));

  const majorList = enriched.filter(p => p.featured);
  const minorList = enriched.filter(p => !p.featured);

  const esc = v => escapeHtml(String(v == null ? '' : v));
  const favBtn = p => isAdmin
    ? `<button class="pc-fav-btn${p.featured ? ' on' : ''}" title="${p.featured ? 'Retirer de la une' : 'Mettre à la une'}"
         onclick="toggleFeaturedPerson(event,'${role}','${esc(String(p.id).replace(/'/g, ''))}')">${p.featured ? '★' : '☆'}</button>`
    : '';

  const createCardHTML = (person, i, isMajor) => {
    const img = person.photoUrl
      ? `<img src="${esc(person.photoUrl)}" alt="${esc(person.name)}" loading="lazy" onerror="this.outerHTML='<div class=&quot;person-poster-ph&quot;>🎭</div>'">`
      : `<div class="person-poster-ph">🎭</div>`;

    if (isMajor) {
      return `
      <div class="person-card pc-premium" data-id="${esc(person.id)}" data-k="M${i}">
        <div class="person-poster-wrap">
          ${img}
          <div class="pc-shade"></div>
          <div class="pc-shine"></div>
          <div class="pc-frame"></div>
          ${favBtn(person)}
          <div class="pc-overlay">
            <div class="pc-role">${roleSingular}</div>
            <div class="person-name" title="${esc(person.name)}">${esc(person.name)}</div>
            <div class="pc-stats"><b>${person.owned}</b><span>film${person.owned > 1 ? 's' : ''}</span></div>
          </div>
        </div>
      </div>`;
    }

    const sub = `${person.owned} film${person.owned > 1 ? 's' : ''}`;
    return `
      <div class="person-card" data-id="${esc(person.id)}" data-k="m${i}">
        <div class="person-poster-wrap">
          ${img}
          ${favBtn(person)}
        </div>
        <div class="person-info">
          <div class="person-name" title="${esc(person.name)}">${esc(person.name)}</div>
          <div class="person-sub">${sub}</div>
        </div>
      </div>`;
  };

  let html = "";

  if (majorList.length > 0) {
    html += `
      <div class="collection-section-title">À la une <span class="count">(${majorList.length})</span></div>
      <div class="grid-major">
        ${majorList.map((p, i) => createCardHTML(p, i, true)).join("")}
      </div>`;
  } else if (isAdmin) {
    html += `<div class="sc-pc-hint">☆ Survole une carte et clique sur l'étoile pour mettre un ${roleSingular.toLowerCase()} à la une.</div>`;
  }

  if (minorList.length > 0) {
    html += `
      <div class="collection-section-title">${majorList.length ? 'Autres ' + roleLabel : roleLabel.charAt(0).toUpperCase() + roleLabel.slice(1)} <span class="count">(${minorList.length})</span></div>
      <div class="grid-minor">
        ${minorList.map((p, i) => createCardHTML(p, i, false)).join("")}
      </div>`;
  }

  container.innerHTML = html;

  container.querySelectorAll('.person-card').forEach(card => {
    const k = card.dataset.k;
    const list = k[0] === 'M' ? majorList : minorList;
    card._person = list[parseInt(k.slice(1), 10)];
    card.addEventListener('click', () => openPersonCollection(containerId, card));
  });
}

function renderScGroup(g, isPeople = false) {
  const films = g.films.map(f => typeof f === 'number' ? movies[f] : f).filter(Boolean);
  const label = g.label || g.name || '?';
  let posterSrc = g.poster || '';
  if (posterSrc && posterSrc.startsWith('/')) posterSrc = 'https://image.tmdb.org/t/p/w342' + posterSrc;
  const indicesJson = JSON.stringify(films.map(m => movies.indexOf(m)));
  const labelEsc = escapeHtml(label).replace(/'/g, "\\'");
  const posterEsc = posterSrc.replace(/'/g, "\\'");
  const tmdbColId = g.tmdbCollectionId || null;
  const wrapClass = isPeople ? 'square' : 'portrait';
  const icon = isPeople ? '🎭' : '🎬';

  let imageHtml;
  if (posterSrc) {
    imageHtml = '<img class="sc-group-poster" src="' + posterSrc + '" alt="' + escapeHtml(label) + '" onerror="this.outerHTML=\'<div class=&quot;sc-group-poster-placeholder&quot;>' + icon + '</div>\'">';
  } else {
    imageHtml = '<div class="sc-group-poster-placeholder">' + icon + '</div>';
  }

  const uniqueCount = new Set(films.map(m => m.tmdb_id || m.title)).size;
  const countLabel = films.length > 0 ? uniqueCount + ' film' + (uniqueCount !== 1 ? 's' : '') + (films.length > uniqueCount ? ' (×'+films.length+')' : '') : '⚡ Saga';

  // Infos supplémentaires pour sagas/collections
  let metaHtml = '';
  if (!isPeople && films.length > 0) {
    // Années
    const years = films.map(m => parseInt((m.release_date||'').slice(0,4))).filter(y => y > 1800).sort();
    const yearStr = years.length > 1 ? years[0] + ' – ' + years[years.length-1] : (years[0] || '');
    // Note moyenne
    const rated = films.filter(m => m.vote_average > 0);
    const avgRating = rated.length ? (rated.reduce((s,m) => s + m.vote_average, 0) / rated.length).toFixed(1) : null;
    // Top genre
    const genreCount = {};
    films.forEach(m => (m.tags||[]).forEach(t => { genreCount[t] = (genreCount[t]||0)+1; }));
    const topGenre = Object.entries(genreCount).sort((a,b)=>b[1]-a[1])[0];

    metaHtml = '<div class="sc-group-meta">';
    if (yearStr) metaHtml += '<span class="sc-group-tag">' + yearStr + '</span>';
    if (topGenre) metaHtml += '<span class="sc-group-tag">' + topGenre[0] + '</span>';
    if (avgRating) metaHtml += '<span class="sc-group-rating">★ ' + avgRating + '</span>';
    metaHtml += '</div>';
  }

  const sagaIdx = g._sagaFiche ? movies.indexOf(g._sagaFiche) : -1;
  const clickAction = g._sagaFiche && films.length === 0 && sagaIdx >= 0
    ? 'openDetail(event,' + sagaIdx + ')'
    : 'openScDetail(' + indicesJson + ',\'' + labelEsc + '\',\'' + posterEsc + '\',' + tmdbColId + ')';

  return '<div class="sc-group" onclick="' + clickAction + '">'
    + '<div class="sc-group-poster-wrap ' + wrapClass + '">'
    + imageHtml
    + '<div class="sc-group-overlay">'
    + '<div class="sc-group-name">' + escapeHtml(label) + '</div>'
    + '<div class="sc-group-count">' + countLabel + '</div>'
    + metaHtml
    + '</div>'
    + '</div>'
    + '</div>';
}

 async function openScDetail(indices, label, posterSrc, tmdbCollectionId) {
  const page = document.getElementById('sc-detail-page');
  const ownedSet = new Set(indices);
  const ownedFilms = indices.map(i => movies[i]).filter(Boolean);

  document.getElementById('sc-detail-title').textContent = label;
  document.getElementById('sc-detail-poster').src = posterSrc;
  document.getElementById('sc-detail-poster').style.display = posterSrc ? 'block' : 'none';
  page.style.display = 'flex';

  const grid = document.getElementById('sc-detail-grid');
  grid.innerHTML = '<div style="color:var(--muted2);font-size:12px;padding:1rem;">Chargement...</div>';

// Garder les indices originaux pour pouvoir ouvrir le détail
  const ownedIndices = {};
  ownedFilms.forEach((m, i) => { ownedIndices[m.tmdb_id || m.title] = indices[i]; });

  // 1 carte par film : les versions (4K, 1080p…) d'un même film sont regroupées
  const groupsByKey = new Map();
  ownedFilms.forEach(m => {
    const k = filmGroupKey(m);
    if (!groupsByKey.has(k)) groupsByKey.set(k, []);
    if (!groupsByKey.get(k).includes(m)) groupsByKey.get(k).push(m);
  });
  let allFilms = [...groupsByKey.values()].map(versions => {
    const sorted = sortVersionsByQuality(versions);
    const rep = sorted.find(v => v.poster) || sorted[0];
    return { ...rep, title: cleanestTitle(sorted), _owned: true, _origIdx: movies.indexOf(rep), _versions: sorted.map(v => movies.indexOf(v)).filter(i => i >= 0) };
  });

  // Si on a un ID de collection TMDB, récupérer TOUS les films de la saga
  if (tmdbCollectionId) {
    try {
      const res  = await fetch(`https://api.themoviedb.org/3/collection/${tmdbCollectionId}?api_key=${TK}&language=en-US`);
      const data = await res.json();
      const parts = data.parts || [];
      parts.forEach(p => {
        const owned = ownedFilms.find(m => m.tmdb_id && String(m.tmdb_id) === String(p.id));
        if (!owned) {
          allFilms.push({
            title: p.title, release_date: p.release_date || '',
            poster: p.poster_path ? `https://image.tmdb.org/t/p/w342${p.poster_path}` : '',
            _owned: false, _origIdx: -1, tmdb_id: p.id
          });
        }
      });
    } catch(e) {}
  }

  allFilms.sort((a,b) => (a.release_date||'').localeCompare(b.release_date||''));

  grid.innerHTML = allFilms.map(m => {
    const idx = m._origIdx;
    const year = m.release_date ? m.release_date.slice(0,4) : '?';
    const clickable = m._owned && idx >= 0;
    const multi = m._versions && m._versions.length > 1;
    const onClick = !clickable ? '' : multi
      ? `onclick="openMergedDetail('${storeVersions(m._versions)}')"`
      : `onclick="openDetail(event,${idx})"`;
    const qBadges = m._owned && m._versions
      ? `<div class="sc-q-badges">${m._versions.map(i => movies[i]).filter(Boolean).map(v => `<span class="q-pill q-${escapeHtml(v.quality || '')}" title="${escapeHtml(QLABEL[v.quality] || '')}">${QICON[v.quality] || '•'}</span>`).join('')}</div>`
      : '';
    return `<div class="sc-detail-card${m._owned ? '' : ' sc-detail-unavailable'}" ${onClick}>
      ${m.poster ? `<img src="${m.poster}" alt="${escapeHtml(m.title)}">` : '<div class="sc-detail-no-poster">🎬</div>'}
      ${multi ? qBadges : ''}
      ${!m._owned ? '<div class="sc-detail-lock">🔒</div>' : ''}
      <div class="sc-detail-card-title">${escapeHtml(m.title)}</div>
      <div class="sc-detail-card-year">${year}</div>
    </div>`;
  }).join('');
}

  function closeScDetail() {
  document.getElementById('sc-detail-page').style.display = 'none';
  if (_versionsOrigin) {
    _versionsOrigin = false;
  } else {
    document.getElementById('sc-page').style.display = 'flex';
  }
}
  
 function filterByGroup(indices) {
  closeScDetail();
  window._groupFilter = null;
  render();
}

function clearGroupFilter() {
  window._groupFilter = null;
  const banner = document.getElementById('group-filter-banner');
  if (banner) banner.style.display = 'none';
  render();
}
  
function closeFilmo() { document.getElementById('fmod').classList.remove('open'); }
document.getElementById('fmod').addEventListener('click', e => { if (e.target === document.getElementById('fmod')) closeFilmo(); });
document.getElementById('filmo-search').addEventListener('keydown', e => { if (e.key === 'Enter') searchFilmo(); });

async function searchFilmo() {
  const q  = document.getElementById('filmo-search').value.trim();
  if (!q) return;
  const st = document.getElementById('filmo-status');
  st.textContent = 'Recherche...';
  document.getElementById('filmo-grid').innerHTML = '';
  document.getElementById('filmo-bar').style.display = 'none';
  document.getElementById('filmo-quality-field').style.display = 'none';
  document.getElementById('filmo-import-btn').style.display = 'none';
  filmoSel.clear();
  try {
    const res  = await fetch(`https://api.themoviedb.org/3/search/person?api_key=${TK}&query=${encodeURIComponent(q)}&language=en-US`);
    const data = await res.json();
    const people = (data.results || []).filter(p => p.known_for_department);
    if (!people.length) { st.textContent = 'Aucune personne trouvée.'; return; }
    if (people.length > 1) {
      st.innerHTML = 'Plusieurs résultats : ' + people.slice(0,4).map(p =>
        `<button onclick="loadFilmo(${p.id},'${p.name.replace(/'/g,"\\'")}','${p.known_for_department}')" style="margin:3px;padding:4px 10px;background:var(--s2);border:1px solid var(--border);border-radius:7px;color:var(--text);font-family:'DM Sans',sans-serif;font-size:11px;cursor:pointer;">${p.name} <span style="color:var(--muted2)">(${p.known_for_department})</span></button>`
      ).join('');
    } else { loadFilmo(people[0].id, people[0].name, people[0].known_for_department); }
  } catch(e) { document.getElementById('filmo-status').textContent = 'Erreur réseau.'; }
}

async function loadFilmo(personId, name, dept) {
  const st = document.getElementById('filmo-status');
  st.textContent = `Chargement de la filmographie de ${name}...`;
  try {
    const res  = await fetch(`https://api.themoviedb.org/3/person/${personId}/combined_credits?api_key=${TK}&language=en-US`);
    const data = await res.json();
    let cast = (data.cast || []).filter(m => m.media_type === 'movie' && m.poster_path);
    cast.sort((a,b) => (b.release_date||'').localeCompare(a.release_date||''));
    cast = cast.slice(0, 200);
    if (!cast.length) { st.textContent = 'Aucun film trouvé.'; return; }
    filmoResults = cast;
    filmoSel = new Set(cast.map((_,i) => i).filter(i => !movies.some(m => m.tmdb_id === cast[i].id)));
    st.textContent = `${cast.length} films trouvés pour ${name}`;
    document.getElementById('filmo-bar').style.display = 'flex';
    document.getElementById('filmo-quality-field').style.display = 'block';
    document.getElementById('filmo-import-btn').style.display = 'block';
    renderFilmoGrid();
  } catch(e) { document.getElementById('filmo-status').textContent = 'Erreur réseau.'; }
}

function renderFilmoGrid() {
  const grid = document.getElementById('filmo-grid');
  grid.innerHTML = '';
  filmoResults.forEach((m, i) => {
    const already = movies.some(ex => ex.tmdb_id === m.id);
    const card = document.createElement('div');
    card.className = 'fcard' + (filmoSel.has(i) ? ' sel' : '');
    card.innerHTML = `<div class="fcheck">✓</div>`
      + (m.poster_path ? `<img src="https://image.tmdb.org/t/p/w185${m.poster_path}" loading="lazy" alt="${m.title}">` : `<div class="fcard-no-poster">🎬</div>`)
      + `<div class="fcard-title">${m.title}</div>`
      + `<div class="fcard-year">${m.release_date ? m.release_date.slice(0,4) : '?'}${already ? ' ✓' : ''}</div>`;
    card.onclick = () => {
      if (filmoSel.has(i)) filmoSel.delete(i); else filmoSel.add(i);
      card.classList.toggle('sel', filmoSel.has(i));
      document.getElementById('filmo-count').innerHTML = `<strong>${filmoSel.size}</strong> sélectionnés`;
    };
    grid.appendChild(card);
  });
  document.getElementById('filmo-count').innerHTML = `<strong>${filmoSel.size}</strong> sélectionnés`;
}

function filmoToggleAll() {
  if (filmoSel.size === filmoResults.length) filmoSel.clear();
  else filmoResults.forEach((_,i) => filmoSel.add(i));
  renderFilmoGrid();
}
function filmoDeselectExisting() {
  filmoResults.forEach((m,i) => { if (movies.some(ex => ex.tmdb_id === m.id)) filmoSel.delete(i); });
  renderFilmoGrid();
}
async function importFilmo() {
  const qual = document.getElementById('filmo-qual').value;
  const sel  = [...filmoSel].map(i => filmoResults[i]);
  if (!sel.length) { alert('Aucun film sélectionné.'); return; }
  closeFilmo();
  let done = 0;
  for (const m of sel) {
    const poster = m.poster_path ? `https://image.tmdb.org/t/p/w342${m.poster_path}` : '';
    let runtime  = 0;
    try { const d = await (await fetch(`https://api.themoviedb.org/3/movie/${m.id}?api_key=${TK}`)).json(); runtime = d.runtime||0; } catch(e) {}
    const obj = { title: m.title, link:'', links:[], quality: qual, poster, release_date: m.release_date||'', popularity: m.popularity||0, vote_average: m.vote_average||0, tags: (Array.isArray(m.genre_ids) && m.genre_ids.includes(16)) ? ['Animation'] : [], runtime, tmdb_id: m.id, media_type:'movie', person_role:'' };
    await addM(obj);
    done++;
    ss('loading', `Import ${done}/${sel.length}...`);
  }
  ss('ok', `${done} films importés !`);
}

// ══════════════════════════════════════════════════
//  EXPORT / IMPORT
// ══════════════════════════════════════════════════

// ══════════════════════════════════════════════════
//  WATCHLIST LETTERBOXD (import du watchlist.csv exporté depuis Letterboxd)
// ══════════════════════════════════════════════════
var wlList = [], wlIndex = new Map(), wlOnly = false, _wlCache = new WeakMap();
function loadWatchlist() {
  try { wlList = JSON.parse(localStorage.getItem('cv_letterboxd_watchlist') || '[]'); } catch (e) { wlList = []; }
  if (!Array.isArray(wlList)) wlList = [];
  buildWlIndex();
}
function buildWlIndex() {
  wlIndex = new Map(); _wlCache = new WeakMap();
  wlList.forEach((w, i) => {
    const k = normFilmTitle(w.name);
    if (!k) return;
    if (!wlIndex.has(k)) wlIndex.set(k, []);
    wlIndex.get(k).push(i);
  });
}
// Index de l'entrée de watchlist correspondant à ce film (titre + année ±1), ou -1
function wlMatchIdx(m) {
  if (!wlList.length || m.media_type === 'tv') return -1;
  if (_wlCache.has(m)) return _wlCache.get(m);
  const y = parseInt((m.release_date || '').slice(0, 4)) || 0;
  let found = -1;
  for (const t of [m.title, m.original_title]) {
    const c = wlIndex.get(normFilmTitle(t));
    if (!c) continue;
    for (const i of c) {
      const wy = wlList[i].year;
      if (!wy || !y || Math.abs(wy - y) <= 1) { found = i; break; }
    }
    if (found >= 0) break;
  }
  _wlCache.set(m, found);
  return found;
}
function wlMatchedSet() {
  const set = new Set();
  movies.forEach(m => { const i = wlMatchIdx(m); if (i >= 0) set.add(i); });
  return set;
}
function updWlChip() {
  const chip = document.getElementById('wl-chip');
  if (!chip) return;
  chip.style.display = wlList.length ? '' : 'none';
  chip.classList.toggle('active', wlOnly);
  const c = document.getElementById('cnt-wl');
  if (c && wlList.length) c.textContent = wlMatchedSet().size;
}
function toggleWatchlistOnly() {
  wlOnly = !wlOnly;
  render();
}
function parseCsv(text) {
  const rows = []; let row = [], cur = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { cur += '"'; i++; } else q = false; }
      else cur += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(cur); cur = ''; }
    else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[i + 1] === '\n') i++;
      row.push(cur); cur = '';
      if (row.some(x => x !== '')) rows.push(row);
      row = [];
    } else cur += c;
  }
  row.push(cur);
  if (row.some(x => x !== '')) rows.push(row);
  return rows;
}
function importWatchlist(input) {
  const f = input.files && input.files[0];
  input.value = '';
  if (!f) return;
  const rd = new FileReader();
  rd.onload = () => {
    const rows = parseCsv(String(rd.result || '').replace(/^﻿/, ''));
    const head = (rows[0] || []).map(h => h.trim().toLowerCase());
    const iN = head.indexOf('name'), iY = head.indexOf('year'), iU = head.indexOf('letterboxd uri');
    if (iN < 0) { alert('Fichier non reconnu : il faut le watchlist.csv exporté depuis Letterboxd (colonnes Date, Name, Year, Letterboxd URI).'); return; }
    wlList = rows.slice(1).map(r => ({
      name: (r[iN] || '').trim(),
      year: parseInt(r[iY]) || 0,
      uri: iU >= 0 ? (r[iU] || '').trim() : ''
    })).filter(w => w.name);
    try { localStorage.setItem('cv_letterboxd_watchlist', JSON.stringify(wlList)); } catch (e) {}
    buildWlIndex();
    renderWatchlistModal();
    render();
  };
  rd.readAsText(f);
}
function clearWatchlist() {
  if (!confirm('Retirer la watchlist importée de ce navigateur ?')) return;
  wlList = []; wlOnly = false;
  try { localStorage.removeItem('cv_letterboxd_watchlist'); } catch (e) {}
  buildWlIndex();
  renderWatchlistModal();
  render();
}
function openWatchlistModal() {
  renderWatchlistModal();
  document.getElementById('wl-modal').style.display = 'flex';
}
function renderWatchlistModal() {
  const body = document.getElementById('wl-body');
  const sub = document.getElementById('wl-sub');
  const clr = document.getElementById('wl-clear-btn');
  if (!body) return;
  const importBtn = `<button class="btn-footer" style="color:#00e0a6;border-color:rgba(0,224,166,0.25);align-self:flex-start" onclick="document.getElementById('wl-file').click()">⬆ Importer watchlist.csv</button>`;
  if (!wlList.length) {
    sub.textContent = 'Compare ta watchlist avec ta bibliothèque';
    clr.style.display = 'none';
    body.innerHTML = `<div class="wl-empty">1. Sur Letterboxd : <b>Settings → Import &amp; Export → Export your data</b>.<br>2. Dézippe le fichier reçu et prends <b>watchlist.csv</b>.<br>3. Importe-le ici. Il reste stocké dans ce navigateur uniquement.</div>${importBtn}`;
    return;
  }
  clr.style.display = '';
  const matched = wlMatchedSet();
  const common = [], missing = [];
  wlList.forEach((w, i) => (matched.has(i) ? common : missing).push(w));
  sub.textContent = `${wlList.length} films dans ta watchlist`;
  const row = (w, withLink) => `<div class="wl-row"><span>${escapeHtml(w.name)}<small>${w.year || ''}</small></span>${withLink && safeUrl(w.uri) ? `<a href="${safeUrl(w.uri)}" target="_blank" rel="noopener noreferrer">Letterboxd ↗</a>` : ''}</div>`;
  body.innerHTML = `
    <div class="wl-stats">
      <div class="wl-stat"><b>${common.length}</b>en commun</div>
      <div class="wl-stat"><b>${missing.length}</b>pas encore dans la bibliothèque</div>
      <div class="wl-stat"><b>${Math.round(common.length / wlList.length * 100)}%</b>de ta watchlist</div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;">${importBtn}
      <button class="btn-footer" onclick="document.getElementById('wl-modal').style.display='none';if(!wlOnly)toggleWatchlistOnly();">Voir les films en commun</button></div>
    <div class="wl-sec">En commun (${common.length})</div>
    ${common.map(w => row(w, false)).join('') || '<div class="wl-empty">Aucun film en commun.</div>'}
    <div class="wl-sec">Pas dans la bibliothèque (${missing.length})</div>
    ${missing.map(w => row(w, true)).join('') || '<div class="wl-empty">Tout ce qui est dans ta watchlist est déjà là 🎉</div>'}`;
}

function exportLetterboxd() {
  const rows = ['Title,Year,tmdbID,WatchedDate,Rating10,Rewatch,Tags,Notes'];
  movies.forEach(m => {
    const year   = m.release_date ? m.release_date.slice(0,4) : '';
    const tmdbId = m.tmdb_id || '';
    const title  = m.title.replace(/"/g, '""');
    const tags   = (m.tags || []).join('|');
    rows.push(`"${title}",${year},${tmdbId},,,,,"${tags}"`);
  });
  
  const blob = new Blob([rows.join('\n')], { type: 'text/csv' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'letterboxd-import.csv'; a.click();
}
function exportData() {
  const blob = new Blob([JSON.stringify(movies, null, 2)], { type: 'application/json' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'cinevault-backup.json'; a.click();
}
async function importData(event) {
  const file = event.target.files[0]; if (!file) return;
  const reader = new FileReader();
  reader.onload = async e => {
    try {
      const data = JSON.parse(e.target.result);
      if (!Array.isArray(data)) { alert('Fichier invalide.'); return; }
      const dupes    = data.filter(m => movies.some(ex => (m.tmdb_id && ex.tmdb_id && m.tmdb_id === ex.tmdb_id) || (m.title && ex.title && m.title.toLowerCase() === ex.title.toLowerCase())));
      const newItems = data.filter(m => !dupes.includes(m));
      let msg = `Importer ${newItems.length} film(s) ?`;
      if (dupes.length) msg += `\n(${dupes.length} doublon(s) ignoré(s) : ${dupes.slice(0,3).map(m => m.title).join(', ')}${dupes.length > 3 ? '...' : ''})`;
      if (!newItems.length) { alert('Aucun nouveau film — tout est déjà présent.'); event.target.value = ''; return; }
      if (!confirm(msg)) { event.target.value = ''; return; }

      ss('loading', `Import 0/${newItems.length}...`);
      let ok = 0, errors = 0;
      for (const m of newItems) {
        try {
          await addM(m);
          ok++;
        } catch(err) {
          errors++;
          console.warn('Import échoué pour:', m.title, err);
        }
        ss('loading', `Import ${ok}/${newItems.length}...`);
      }
      event.target.value = '';
      ss('ok', 'Synchronisé');
      render();
      if (errors > 0) {
        alert(`✅ ${ok} film(s) importé(s).\n⚠️ ${errors} film(s) n'ont pas pu être sauvegardés en base (voir console).`);
      } else {
        ss('ok', `${ok} film(s) importé(s)`);
      }
    } catch(err) { alert('Erreur de lecture du fichier.'); }
  };
  reader.readAsText(file);
}

// ══════════════════════════════════════════════════
//  SUPABASE CRUD
// ══════════════════════════════════════════════════
async function load() {
  ss('loading', 'Chargement...');
  try {
    let allRows = [];
    let offset = 0;
    const pageSize = 1000;
    while (true) {
      const r = await fetch(`${SU}/rest/v1/movies?select=*&order=created_at.asc&limit=${pageSize}&offset=${offset}`, { headers: H });
      if (!r.ok) throw new Error();
      const page = await r.json();
      allRows = allRows.concat(page);
      if (page.length < pageSize) break;
      offset += pageSize;
    }
    // Ligne de configuration (sélection « À la une ») : retirée de la liste des films
    const cfgRow = allRows.find(row => row.data && row.data.media_type === '_config');
    if (cfgRow) {
      _configRowId = cfgRow.id;
      _featuredPeople = new Set(cfgRow.data.featured_people || []);
      try { localStorage.setItem('cv_featured_people', JSON.stringify([..._featuredPeople])); } catch (e) {}
    }
    movies = allRows.filter(row => !(row.data && row.data.media_type === '_config')).map(row => ({ ...row.data, _id: row.id }));
    ss('ok', 'Synchronisé');
    document.getElementById('loading-screen').style.display = 'none';
    render();
    applyAdminMode();
  } catch(e) {
    ss('error', 'Erreur');
    document.getElementById('loading-screen').style.display = 'none';
    render();
  }
}
async function addM(m) {
  ss('loading', 'Enregistrement...');
  try {
    const r = await fetch(`${SU}/rest/v1/movies`, { method:'POST', headers:{...H,'Prefer':'return=representation'}, body: JSON.stringify({ data: m }) });
    if (!r.ok) throw new Error('Supabase error ' + r.status);
    m._id = (await r.json())[0].id;
    movies.push(m);
    ss('ok', 'Synchronisé');
  } catch(e) {
    ss('error', 'Erreur d\'enregistrement');
    throw e; // relancer pour que l'appelant puisse gérer
  }
}
async function updM(idx, m) {
  const id = movies[idx]._id;
  ss('loading', 'Mise à jour...');
  try {
    const payload = { ...m }; delete payload._id;
    const r = await fetch(`${SU}/rest/v1/movies?id=eq.${id}`, { method:'PATCH', headers:{...H,'Prefer':'return=representation'}, body: JSON.stringify({ data: payload }) });
    if (!r.ok) throw new Error();
    m._id = id; movies[idx] = m;
    ss('ok', 'Synchronisé');
    render();
  } catch(e) { ss('error', 'Erreur de mise à jour'); }
}

// Après une suppression, les positions des films dans la liste changent :
// on referme la page détail (réalisateur / saga / versions) et on reconstruit Collections
function refreshAfterDelete() {
  _versionsStore.clear();
  const detail = document.getElementById('sc-detail-page');
  if (detail && detail.style.display !== 'none' && detail.style.display !== '') {
    detail.style.display = 'none';
    if (_versionsOrigin) _versionsOrigin = false;
    else document.getElementById('sc-page').style.display = 'flex';
  }
  if (document.getElementById('sc-page').style.display === 'flex') buildSmartCollections();
}

async function delM(idx) {
  const id = movies[idx]._id;
  ss('loading', 'Suppression...');
  try {
    const r = await fetch(`${SU}/rest/v1/movies?id=eq.${id}`, { method:'DELETE', headers: H });
    if (!r.ok) throw new Error();
    movies.splice(idx, 1);
    ss('ok', 'Synchronisé');
    render(); closeModal(); refreshAfterDelete();
  } catch(e) { ss('error', 'Erreur de suppression'); }
}

// ── Wire MutationObserver on links-container ──────
_lcObs.observe(document.getElementById('links-container'), { childList: true, subtree: true, characterData: true });

// Also refresh picker when any link input changes
document.getElementById('links-container').addEventListener('input', () => {
  if (document.getElementById('collection-filmography-section').style.display !== 'none') {
    refreshCollectionLinkPicker();
  }
});

// ── Boot ─────────────────────
function escapeHtml(str) {
  return String(str == null ? '' : str).replace(/[&<>"']/g, m =>
    ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
}
// N'autorise que les liens http(s) / magnet dans les href (bloque javascript:, data:…)
function safeUrl(url) {
  const u = String(url || '').trim();
  return /^(https?:|magnet:)/i.test(u) ? escapeHtml(u) : '#';
}
// ══════════════════════════════════════════════════
//  ADMIN MODE
// ══════════════════════════════════════════════════
// Connexion via Supabase Auth (email + mot de passe). La session est gardée dans le navigateur
// et renouvelée automatiquement ; seul le compte ADMIN_UID peut écrire (règles RLS).
let isAdmin = false;
let _session = null;
let _refreshTimer = null;
const SESSION_KEY = 'cv_admin_session';

function setSession(sess) {
  _session = sess;
  clearTimeout(_refreshTimer);
  if (sess && sess.access_token && sess.user && sess.user.id === ADMIN_UID) {
    H['Authorization'] = 'Bearer ' + sess.access_token;
    isAdmin = true;
    try { localStorage.setItem(SESSION_KEY, JSON.stringify(sess)); } catch (e) {}
    // Renouvelle le jeton 2 minutes avant son expiration
    const msLeft = (sess.expires_at * 1000) - Date.now() - 120000;
    _refreshTimer = setTimeout(refreshSession, Math.max(msLeft, 5000));
  } else {
    delete H['Authorization'];
    isAdmin = false;
    try { localStorage.removeItem(SESSION_KEY); } catch (e) {}
  }
  applyAdminMode();
}

function normalizeSession(data) {
  if (!data || !data.access_token) return null;
  return {
    access_token: data.access_token,
    refresh_token: data.refresh_token,
    expires_at: data.expires_at || Math.floor(Date.now() / 1000) + (data.expires_in || 3600),
    user: data.user ? { id: data.user.id, email: data.user.email } : null
  };
}

async function signIn(email, password) {
  const r = await fetch(`${SU}/auth/v1/token?grant_type=password`, {
    method: 'POST', headers: { 'Content-Type': 'application/json', 'apikey': SK },
    body: JSON.stringify({ email, password })
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(data.error_description || data.msg || 'Identifiants incorrects');
  const sess = normalizeSession(data);
  if (!sess || !sess.user || sess.user.id !== ADMIN_UID) throw new Error("Ce compte n'est pas administrateur.");
  setSession(sess);
}

async function refreshSession() {
  const rt = _session && _session.refresh_token;
  if (!rt) return setSession(null);
  try {
    const r = await fetch(`${SU}/auth/v1/token?grant_type=refresh_token`, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'apikey': SK },
      body: JSON.stringify({ refresh_token: rt })
    });
    if (!r.ok) throw new Error('refresh ' + r.status);
    setSession(normalizeSession(await r.json()));
  } catch (e) {
    console.warn('Session admin expirée', e);
    setSession(null);
  }
}

async function signOut() {
  const token = _session && _session.access_token;
  setSession(null);
  if (token) {
    try { await fetch(`${SU}/auth/v1/logout`, { method: 'POST', headers: { 'apikey': SK, 'Authorization': 'Bearer ' + token } }); } catch (e) {}
  }
}

// Restaure la session au chargement (et la renouvelle si elle a expiré)
function restoreSession() {
  let sess = null;
  try { sess = JSON.parse(localStorage.getItem(SESSION_KEY) || 'null'); } catch (e) {}
  try { sessionStorage.removeItem('cv_admin'); } catch (e) {}   // ancien système
  if (!sess || !sess.user || sess.user.id !== ADMIN_UID) return;
  _session = sess;
  if (sess.expires_at * 1000 - Date.now() < 120000) refreshSession();
  else setSession(sess);
}
// Au retour sur l'onglet (ordinateur en veille…), on vérifie que le jeton est encore valable
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState === 'visible' && _session && _session.expires_at * 1000 - Date.now() < 120000) refreshSession();
});

// ── Fenêtre de connexion ──
function openLoginModal() {
  let m = document.getElementById('login-mod');
  if (!m) {
    m = document.createElement('div');
    m.className = 'mbg'; m.id = 'login-mod';
    m.innerHTML = `
      <form class="modal login-modal" onsubmit="submitLogin(event)" autocomplete="on">
        <div class="login-title">🔒 Connexion admin</div>
        <label class="login-label" for="login-email">Email</label>
        <input class="login-input" id="login-email" name="email" type="email" autocomplete="username" required>
        <label class="login-label" for="login-pwd">Mot de passe</label>
        <input class="login-input" id="login-pwd" name="password" type="password" autocomplete="current-password" required>
        <div class="login-error" id="login-error"></div>
        <div class="modal-actions" style="margin-top:1.2rem">
          <div></div>
          <div class="modal-actions-right">
            <button type="button" class="btn-cancel" onclick="closeLoginModal()">Annuler</button>
            <button type="submit" class="btn-save" id="login-submit">Se connecter</button>
          </div>
        </div>
      </form>`;
    m.addEventListener('click', e => { if (e.target === m) closeLoginModal(); });
    document.body.appendChild(m);
  }
  document.getElementById('login-error').textContent = '';
  document.getElementById('login-pwd').value = '';
  m.classList.add('open');
  setTimeout(() => {
    const em = document.getElementById('login-email');
    (em.value ? document.getElementById('login-pwd') : em).focus();
  }, 50);
}
function closeLoginModal() { document.getElementById('login-mod')?.classList.remove('open'); }

async function submitLogin(e) {
  e.preventDefault();
  const btn = document.getElementById('login-submit');
  const err = document.getElementById('login-error');
  btn.disabled = true; btn.textContent = 'Connexion…'; err.textContent = '';
  try {
    await signIn(document.getElementById('login-email').value.trim(), document.getElementById('login-pwd').value);
    closeLoginModal();
  } catch (ex) {
    err.textContent = /invalid/i.test(ex.message) ? 'Email ou mot de passe incorrect.' : ex.message;
  } finally {
    btn.disabled = false; btn.textContent = 'Se connecter';
  }
}

function checkAdmin() {
  if (isAdmin) return true;
  openLoginModal();
  return false;
}

function applyAdminMode() {
  document.body.classList.toggle('is-admin', !!isAdmin);
  document.querySelectorAll('.admin-only').forEach(el => {
    el.style.display = isAdmin ? '' : 'none';
  });
  const btn = document.getElementById('admin-lock-btn');
  if (btn) btn.innerHTML = isAdmin ? '🔓' : '🔒';
  // Affiche / masque les étoiles « À la une » si la page Collections est ouverte
  try { renderScPeopleCollections(); } catch (e) {}
}

function toggleAdmin() {
  if (isAdmin) {
    if (confirm('Se déconnecter du mode admin ?')) signOut();
  } else {
    openLoginModal();
  }
}

function toggleMobileMenu() {
  const drawer = document.getElementById('mobile-nav-drawer');
  const btn    = document.getElementById('mobile-menu-btn');
  drawer.classList.toggle('open');
  btn.textContent = drawer.classList.contains('open') ? '✕' : '☰';
}
function closeMobileMenu() {
  const drawer = document.getElementById('mobile-nav-drawer');
  const btn    = document.getElementById('mobile-menu-btn');
  drawer.classList.remove('open');
  btn.textContent = '☰';
}
// Afficher le bouton hamburger sur mobile
if (window.innerWidth <= 768) {
  document.getElementById('mobile-menu-btn').style.display = 'flex';
}
window.addEventListener('resize', () => {
  const btn = document.getElementById('mobile-menu-btn');
  if (btn) btn.style.display = window.innerWidth <= 768 ? 'flex' : 'none';
  if (window.innerWidth > 768) closeMobileMenu();
});

// ── Versions store ──────────────────────────────
const _versionsStore = new Map();
let _vKey = 0;
function storeVersions(indices) {
  const key = 'vk' + (++_vKey);
  _versionsStore.set(key, indices);
  return key;
}

let _versionsOrigin = false;
function openVersions(key) {
  const indices = typeof key === 'string' ? (_versionsStore.get(key) || []) : key;
  if (!indices.length) return;
  const versions = indices.map(i => movies[i]).filter(Boolean);
  if (versions.length === 1) { openDetail({stopPropagation:()=>{}}, indices[0]); return; }

  const m = versions[0];
  // Réutiliser sc-detail-page comme mini grille
  const page  = document.getElementById('sc-detail-page');
  const grid  = document.getElementById('sc-detail-grid');
  const title = document.getElementById('sc-detail-title');
  const poster = document.getElementById('sc-detail-poster');

  title.textContent = m.title + ' — ' + versions.length + ' versions';
  if (m.poster) { poster.src = m.poster; poster.style.display = ''; }
  else poster.style.display = 'none';

  grid.innerHTML = versions.map((v, i) => {
    const idx = indices[i];
    const ql  = QLABEL[v.quality] || v.quality || '?';
    const qi  = QICON[v.quality]  || '';
    return `<div class="sc-detail-card" onclick="openDetail(event,${idx})" style="cursor:pointer;">
      <div style="position:relative;aspect-ratio:2/3;border-radius:8px;overflow:hidden;background:#111;">
        ${v.poster ? `<img src="${v.poster}" style="width:100%;height:100%;object-fit:cover;">` : '<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:28px;">🎬</div>'}
        <div class="card-qbadge-corner ${v.quality}" style="position:absolute;">${qi}</div>
        <div class="card-overlay" style="opacity:1;background:linear-gradient(to top,rgba(0,0,0,0.9) 0%,transparent 60%);">
          <div class="cov-title">${ql}</div>
          <div class="cov-year">${v.release_date ? v.release_date.slice(0,4) : ''}</div>
        </div>
      </div>
    </div>`;
  }).join('');

  _versionsOrigin = true;
  page.style.display = 'flex';
}

async function syncPopularity() {
  const btn = document.getElementById('sync-pop-btn');
  const toSync = movies.filter(m => m.tmdb_id && (m.media_type === 'movie' || m.media_type === 'tv'));
  if (!toSync.length) { alert('Aucun film avec TMDB ID trouvé.'); return; }
  if (!confirm(`Mettre à jour la popularité de ${toSync.length} films depuis TMDB ?\n\nÇa prend quelques minutes.`)) return;

  btn.disabled = true;

  // Barre de progression
  const oldBar = document.getElementById('sync-pop-bar');
  if (oldBar) oldBar.remove();
  const bar = document.createElement('div');
  bar.id = 'sync-pop-bar';
  bar.style.cssText = 'position:fixed;bottom:0;left:0;right:0;background:#14181c;border-top:1px solid rgba(96,165,250,0.3);padding:10px 20px;display:flex;align-items:center;gap:14px;z-index:9999;font-size:12px;';
  bar.innerHTML = '<span style="color:#60a5fa;font-weight:700;">📈 Sync Popularité</span>'
    + '<div style="flex:1;height:4px;background:rgba(255,255,255,0.08);border-radius:3px;overflow:hidden;">'
    + '<div id="sync-pop-prog" style="height:100%;width:0%;background:#60a5fa;border-radius:3px;transition:width 0.3s;"></div>'
    + '</div>'
    + '<span id="sync-pop-status" style="color:rgba(255,255,255,0.4);min-width:100px;text-align:right;">0 / ' + toSync.length + '</span>'
    + '<span id="sync-pop-detail" style="color:rgba(255,255,255,0.25);max-width:220px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"></span>';
  document.body.appendChild(bar);

  const prog   = bar.querySelector('#sync-pop-prog');
  const status = bar.querySelector('#sync-pop-status');
  const detail = bar.querySelector('#sync-pop-detail');

  let done = 0, updated = 0;

  for (const m of toSync) {
    const idx = movies.indexOf(m);
    if (detail) detail.textContent = m.title;
    try {
      const type = m.media_type === 'tv' ? 'tv' : 'movie';
      const res = await fetch(`https://api.themoviedb.org/3/${type}/${m.tmdb_id}?api_key=${TK}`);
      const td = await res.json();
      if (td && td.popularity !== undefined) {
        const newM = { ...m, popularity: td.popularity, vote_average: td.vote_average || m.vote_average || 0 };
        movies[idx] = newM;
        await updMSilent(idx, newM);
        updated++;
      }
    } catch(e) {}
    done++;
    if (prog)   prog.style.width   = Math.round(done / toSync.length * 100) + '%';
    if (status) status.textContent = done + ' / ' + toSync.length;
    await new Promise(r => setTimeout(r, 100));
  }

  btn.disabled = false;
  btn.textContent = '📈 Sync Popularité';
  if (detail) detail.textContent = '✅ ' + updated + ' mis à jour';
  if (status) status.textContent = 'Terminé';
  render();
  setTimeout(() => { const b = document.getElementById('sync-pop-bar'); if (b) b.remove(); }, 5000);
}

async function updMSilent(idx, m) {
  const id = m._id || (movies[idx] && movies[idx]._id);
  if (!id) return false;
  try {
    const payload = { ...m };
    delete payload._id;
    const r = await fetch(`${SU}/rest/v1/movies?id=eq.${id}`, {
      method: 'PATCH',
      headers: { ...H, Prefer: 'return=minimal' },
      body: JSON.stringify({ data: payload })
    });
    if (!r.ok) { console.warn('updMSilent: Supabase ' + r.status, m.title); return false; }
    return true;
  } catch(e) { console.warn('updMSilent: réseau', m.title, e); return false; }
}

// Suppression côté serveur vérifiée : ne retire le film en local QUE si Supabase confirme
async function deleteMovieRemote(m) {
  if (m && m._id) {
    try {
      const r = await fetch(`${SU}/rest/v1/movies?id=eq.${m._id}`, { method: 'DELETE', headers: H });
      if (!r.ok) { console.warn('Suppression refusée (' + r.status + ')', m.title); return false; }
    } catch (e) { console.warn('Suppression : erreur réseau', m.title, e); return false; }
  }
  const idx = movies.indexOf(m);
  if (idx >= 0) movies.splice(idx, 1);
  refreshAfterDelete();
  return true;
}

restoreSession();
loadWatchlist();
applyAdminMode();
load();

// ── Show/hide films grid ──────────────────────────
let gridVisible = false;

function showAllFilms() {
  if (gridVisible) return;
  gridVisible = true;
  window._groupFilter = null;
  document.getElementById('home-view').style.display = 'none';
  document.getElementById('library-view').style.display = '';
  document.getElementById('back-bar').classList.add('visible');
  window.scrollTo({ top: 0 });
}

function hideAllFilms() {
  gridVisible = false;
  document.getElementById('library-view').style.display = 'none';
  document.getElementById('back-bar').classList.remove('visible');
}

function goHome() {
  filts.clear(); genreInc.clear(); genreExc.clear();
  mediaFilt = ''; activeYearFilter = ''; activeNoteFilter = ''; activeGenreDD = '';
  window._groupFilter = null;
  document.getElementById('sb').value = '';
  document.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
  const allChip = document.querySelector('.chip[data-q=""]');
  if (allChip) allChip.classList.add('active');
  ['annee','note','genre'].forEach(id => {
    const btn = document.getElementById('dd-' + id + '-btn');
    if (btn) btn.style.color = '';
    const menu = document.getElementById('dd-' + id);
    if (menu) menu.querySelectorAll('a').forEach((a,i) => a.classList.toggle('active', i===0));
  });
  hideAllFilms();
  document.getElementById('home-view').style.display = '';
  renderRecent();
  window.scrollTo({ top: 0 });
}

// ── Filter bar dropdowns ─────────────────────────
let activeYearFilter = '';
let activeNoteFilter = '';
let activeGenreDD    = '';

function toggleDD(id) {
  const menu = document.getElementById('dd-' + id);
  const btn  = document.getElementById('dd-' + id + '-btn');
  const isOpen = menu && menu.classList.contains('open');
  // close all
  document.querySelectorAll('.dd-menu').forEach(m => m.classList.remove('open'));
  document.querySelectorAll('.dd-btn').forEach(b => b.classList.remove('open'));
  if (!isOpen && menu) { menu.classList.add('open'); btn && btn.classList.add('open'); }
}
// Close on outside click
document.addEventListener('mousedown', e => {
  if (!e.target.closest('.dd-wrap')) {
    document.querySelectorAll('.dd-menu').forEach(m => m.classList.remove('open'));
    document.querySelectorAll('.dd-btn').forEach(b => b.classList.remove('open'));
  }
});

function applyYearFilter(val) {
  activeYearFilter = (activeYearFilter === val) ? '' : val; // toggle
  val = activeYearFilter;
  document.querySelectorAll('#dd-annee a').forEach(a => a.classList.remove('active'));
  if (!val) document.getElementById('dd-y-all').classList.add('active');
  const btn = document.getElementById('dd-annee-btn');
  if (btn) {
    btn.style.color = '';
    btn.childNodes[0].textContent = val ? yearLabel(val)+' ' : 'Année ';
    btn.classList.toggle('active-filter', !!val);
  }
  closeAllDD();
  if (val) showAllFilms();
  render();
}

function applyNoteFilter(val) {
  activeNoteFilter = (activeNoteFilter === val) ? '' : val; // toggle
  val = activeNoteFilter;
  document.querySelectorAll('#dd-note a').forEach(a => a.classList.remove('active'));
  if (!val) document.getElementById('dd-n-all').classList.add('active');
  const btn = document.getElementById('dd-note-btn');
  if (btn) {
    btn.style.color = '';
    btn.childNodes[0].textContent = val ? 'Note '+val+'+ ' : 'Note ';
    btn.classList.toggle('active-filter', !!val);
  }
  closeAllDD();
  if (val) showAllFilms();
  render();
}

function applyGenreDD(val) {
  activeGenreDD = (activeGenreDD === val) ? '' : val; // toggle
  val = activeGenreDD;
  if (val) { genreInc.clear(); genreExc.clear(); }
  document.querySelectorAll('#dd-genre a').forEach(a => a.classList.remove('active'));
  if (!val) { document.getElementById('dd-g-all').classList.add('active'); }
  else { document.querySelectorAll('#dd-genre a').forEach(a => { if(a.textContent.trim()===val) a.classList.add('active'); }); }
  const btn = document.getElementById('dd-genre-btn');
  if (btn) {
    btn.style.color = '';
    btn.childNodes[0].textContent = (val || 'Genre')+' ';
    btn.classList.toggle('active-filter', !!val);
  }
  closeAllDD();
  if (val) showAllFilms();
  render();
}

function closeAllDD() {
  document.querySelectorAll('.dd-menu').forEach(m => m.classList.remove('open'));
  document.querySelectorAll('.dd-btn').forEach(b => b.classList.remove('open'));
}

function yearLabel(v) {
  const map = {'era-classic':'Classic Era','era-golden':'Golden Age','era-modern':'Modern Era','2020s':'2020s','2010s':'2010s','2000s':'2000s','1990s':'1990s','1980s':'1980s','1970s':'1970s','1960s':'1960s','1950s':'1950s'};
  return map[v] || v;
}



function pickYear(v)  { applyYearFilter(v); }
function pickNote(v)  { applyNoteFilter(v); }
function pickGenre(v) { applyGenreDD(v); }

// ── Scroll → retour en haut ──────────────────────
window.addEventListener('scroll', () => {
  const btn = document.getElementById('back-to-top');
  if (btn) btn.classList.toggle('visible', window.scrollY > 300);
});

// ── Barre des genres actifs ──
function updateActiveGenreBar() {
  const bar = document.getElementById('active-genre-bar');
  if (!bar) return;
  bar.innerHTML = '';
  if (!genreInc.size && !genreExc.size) return;
  const clearBtn = document.createElement('button');
  clearBtn.className = 'genre-clear-all'; clearBtn.textContent = '✕ Effacer';
  clearBtn.onclick = () => { clearGenres(); updateActiveGenreBar(); };
  bar.appendChild(clearBtn);
  [...genreInc].forEach(g => {
    const chip = document.createElement('button');
    chip.className = 'genre-active-chip inc'; chip.textContent = '✓ ' + g;
    chip.onclick = () => { toggleGenre(g); updateActiveGenreBar(); };
    bar.appendChild(chip);
  });
  [...genreExc].forEach(g => {
    const chip = document.createElement('button');
    chip.className = 'genre-active-chip exc'; chip.textContent = '✕ ' + g;
    chip.onclick = () => { toggleGenre(g); updateActiveGenreBar(); };
    bar.appendChild(chip);
  });
}

// ══════════════════════════════════════════════════
//  GESTIONNAIRE DES LIENS EXPIRÉS (dead_links.json)
// ══════════════════════════════════════════════════
let _deadMoviesList = [];

function movieHasUrl(m, url) {
  url = (url || '').trim();
  if (!url) return false;
  return (m.link || '').trim() === url || (m.links || []).some(l => l && (l.url || '').trim() === url);
}

// Retrouve LE film concerné : par id Supabase, sinon par le lien mort lui-même
// (le titre seul ne suffit pas : plusieurs versions d'un même film peuvent coexister)
function findDeadMovie(item) {
  if (item.id) {
    const byId = movies.find(m => m._id === item.id);
    if (byId) return byId;
  }
  const withUrl = movies.filter(m => movieHasUrl(m, item.dead_url));
  if (withUrl.length === 1) return withUrl[0];
  if (withUrl.length > 1) {
    const exact = withUrl.filter(m => (item.tmdb_id && m.tmdb_id === item.tmdb_id) || m.title === item.title);
    if (exact.length === 1) return exact[0];
  }
  return null;
}

function editDeadMovie(idxInDeadList) {
  const item = _deadMoviesList[idxInDeadList];
  if (!item) return;
  document.getElementById('dead-links-modal').style.display = 'none';
  const found = findDeadMovie(item);
  const idx = found ? movies.indexOf(found) : -1;
  if (idx >= 0) {
    openEdit(null, idx);
  } else {
    alert("Film introuvable dans la bibliothèque.");
  }
}

// Fonction qui supprime le lien mort, ET supprime la fiche du film s'il ne lui reste plus aucun lien
async function cleanOrDeleteMovieLink(m, targetUrl) {
  // Récupérer tous les liens actuels du film
  const allUrls = [];
  if (m.links && Array.isArray(m.links)) {
    m.links.forEach(l => {
      if (l && l.url && l.url.trim()) allUrls.push({ name: l.name || '', url: l.url.trim() });
    });
  }
  if (m.link && m.link.trim() && !allUrls.some(l => l.url === m.link.trim())) {
    allUrls.push({ name: '', url: m.link.trim() });
  }

  // Filtrer pour enlever le lien mort
  const remainingLinks = allUrls.filter(l => l.url !== targetUrl);

  if (remainingLinks.length === 0) {
    // Plus aucun lien valide -> on supprime complètement la fiche du film de Supabase
    return (await deleteMovieRemote(m)) ? 'deleted_movie' : 'error';
  } else {
    // Il reste au moins un autre lien valide -> on garde le film et on met à jour ses liens
    const updatedMovie = {
      ...m,
      link: remainingLinks[0].url,
      links: remainingLinks
    };
    const idx = movies.indexOf(m);
    if (idx < 0) return 'error';
    if (!(await updMSilent(idx, updatedMovie))) return 'error';
    movies[idx] = updatedMovie;
    return 'kept_movie';
  }
}

async function removeSpecificDeadLink(idxInDeadList, btnEl) {
  const item = _deadMoviesList[idxInDeadList];
  if (!item) return;
  const targetUrl = (item.dead_url || '').trim();

  const matchingMovies = movies.filter(m => {
    const hasInMain = (m.link || '').trim() === targetUrl;
    const hasInArr  = (m.links || []).some(l => l && (l.url || '').trim() === targetUrl);
    return hasInMain || hasInArr;
  });

  const singleMovie = findDeadMovie(item);
  if (!singleMovie && matchingMovies.length === 0) {
    alert("Ce lien ou ce film a déjà été supprimé !");
    return;
  }

  let moviesToProcess = [singleMovie || matchingMovies[0]];

  if (matchingMovies.length > 1) {
    const cleanAll = confirm(
      "Ce lien expiré (" + targetUrl + ") est utilisé sur " + matchingMovies.length + " films.\n\n" +
      "• OK : Nettoyer les " + matchingMovies.length + " films d'un coup (supprime les films qui n'ont pas d'autre lien).\n" +
      "• Annuler : Traiter uniquement \"" + item.title + "\"."
    );
    if (cleanAll) moviesToProcess = matchingMovies;
    else if (!singleMovie) { alert("Impossible d'identifier avec certitude \"" + item.title + "\" parmi ces films. Utilise ✎ Remplacer pour le modifier à la main."); return; }
    else if (!confirm("Supprimer le lien expiré de \"" + item.title + "\" (et supprimer sa fiche s'il n'a aucun autre lien) ?")) return;
  } else {
    if (!confirm("Supprimer le lien expiré de \"" + item.title + "\" ?\n(Si ce film n'a aucun autre lien, sa fiche sera supprimée du site)")) return;
  }

  btnEl.textContent = "⏳...";
  btnEl.disabled = true;

  let failed = 0;
  for (const m of moviesToProcess) {
    if (!m) continue;
    if ((await cleanOrDeleteMovieLink(m, targetUrl)) === 'error') failed++;
  }

  render();
  if (failed) {
    btnEl.textContent = "⚠️ Erreur";
    btnEl.disabled = false;
    alert(`⚠️ ${failed} film(s) n'ont pas pu être mis à jour sur Supabase. Rien n'a été retiré pour eux, réessaie.`);
    return;
  }

  if (moviesToProcess.length > 1) {
    document.querySelectorAll('[data-dead-url="' + CSS.escape(targetUrl) + '"]').forEach(row => {
      row.style.opacity = '0.35';
      row.style.pointerEvents = 'none';
    });
  } else {
    const row = document.getElementById('dead-row-' + idxInDeadList);
    if (row) {
      row.style.opacity = '0.35';
      row.style.pointerEvents = 'none';
    }
  }

  btnEl.textContent = "✓ Fait";
  const countEl = document.getElementById('dead-links-count');
  const currentCount = parseInt(countEl.textContent) || 0;
  const nextCount = Math.max(0, currentCount - moviesToProcess.length);
  countEl.textContent = nextCount;
  if (nextCount === 0) document.getElementById('dead-links-widget').style.display = 'none';
}

async function removeAllDeadLinks(btnEl) {
  if (!_deadMoviesList || _deadMoviesList.length === 0) return;
  
  const confirm1 = confirm(
    "⚠️ ATTENTION : Vous allez nettoyer TOUS les liens expirés de cette liste.\n\n" +
    "• Si un film possède un autre lien valide, seul le lien mort sera retiré.\n" +
    "• Si un film n'a PLUS AUCUN lien valide, sa fiche sera SUPPRIMÉE du site.\n\n" +
    "Voulez-vous continuer ?"
  );
  if (!confirm1) return;

  const confirm2 = prompt("Pour confirmer, tapez le mot : SUPPRIMER");
  if (confirm2 !== "SUPPRIMER") {
    alert("Action annulée.");
    return;
  }

  btnEl.textContent = "⏳ Suppression...";
  btnEl.disabled = true;

  const deadUrls = [...new Set(_deadMoviesList.map(m => (m.dead_url || '').trim()).filter(Boolean))];
  let deletedMoviesCount = 0;
  let keptMoviesCount = 0;
  let errorCount = 0;

  for (const targetUrl of deadUrls) {
    const matchingMovies = movies.filter(m => {
      const hasInMain = (m.link || '').trim() === targetUrl;
      const hasInArr  = (m.links || []).some(l => l && (l.url || '').trim() === targetUrl);
      return hasInMain || hasInArr;
    });

    for (const m of matchingMovies) {
      const res = await cleanOrDeleteMovieLink(m, targetUrl);
      if (res === 'deleted_movie') deletedMoviesCount++;
      else if (res === 'kept_movie') keptMoviesCount++;
      else errorCount++;
    }
  }

  render();
  document.getElementById('dead-links-widget').style.display = 'none';
  document.getElementById('dead-links-modal').style.display = 'none';
  alert(`✅ Nettoyage terminé !\n• ${deletedMoviesCount} fiche(s) de film supprimée(s) (aucun autre lien)\n• ${keptMoviesCount} fiche(s) conservée(s) (avaient un autre lien valide)` + (errorCount ? `\n⚠️ ${errorCount} échec(s) Supabase : ces films n'ont pas été modifiés.` : ''));
}

fetch('./dead_links.json?t=' + Date.now())
  .then(res => res.ok ? res.json() : null)
  .then(data => {
    if (!data || !data.dead_movies || data.dead_movies.length === 0) return;
    _deadMoviesList = data.dead_movies;
    document.getElementById('dead-links-widget').style.display = 'inline-flex';
    document.getElementById('dead-links-count').textContent = data.affected_movies_count;
    document.getElementById('dead-links-date').textContent = "Dernière vérification : " + data.last_check + " (" + data.unique_links_checked + " liens testés)";
    
    const list = document.getElementById('dead-links-list');
    list.innerHTML = _deadMoviesList.map((m, idx) => `
      <div id="dead-row-${idx}" data-dead-url="${escapeHtml(m.dead_url)}" style="display:flex; align-items:center; gap:12px; background:#16161f; border:1px solid rgba(255,255,255,0.06); padding:10px; border-radius:10px; transition:opacity 0.2s;">
        <img src="${m.poster || ''}" style="width:42px; height:63px; object-fit:cover; border-radius:5px; flex-shrink:0;" onerror="this.style.display='none'">
        <div style="flex:1; min-width:0;">
          <div style="font-weight:700; font-size:13px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">
            ${escapeHtml(m.title)} <span style="background:rgba(255,255,255,0.08); font-size:10px; padding:2px 6px; border-radius:4px; margin-left:4px;">${m.quality || ''}</span>
          </div>
          <a href="${safeUrl(m.dead_url)}" target="_blank" rel="noopener noreferrer" style="color:#f87171; font-size:11px; word-break:break-all; display:block; margin-top:2px;">${escapeHtml(m.dead_url)}</a>
          <div style="color:#5e5e90; font-size:10px; margin-top:2px;">${escapeHtml(m.reason)}</div>
        </div>
        <div style="display:flex; gap:6px; flex-shrink:0;">
          <button onclick="editDeadMovie(${idx})" 
                  style="background:#7c6af5; color:#fff; border:none; padding:7px 11px; border-radius:7px; font-size:11px; font-weight:700; cursor:pointer;">
            ✎ Remplacer
          </button>
          <button onclick="removeSpecificDeadLink(${idx}, this)" 
                  title="Supprime le lien mort (et supprime le film s'il n'a plus d'autre lien)"
                  style="background:rgba(239,68,68,0.12); color:#f87171; border:1px solid rgba(239,68,68,0.3); padding:7px 11px; border-radius:7px; font-size:11px; font-weight:700; cursor:pointer;">
            🗑 Supprimer
          </button>
        </div>
      </div>
    `).join('');
  })
  .catch(() => {});

// ══════════════════════════════════════════════════
//  GESTIONNAIRE DES VRAIS DOUBLONS
// ══════════════════════════════════════════════════
let _trueDupesToDelete = [];

function getMovieLinksSignature(m) {
  const urls = new Set();
  if (m.link && m.link.trim()) urls.add(m.link.trim());
  if (Array.isArray(m.links)) {
    m.links.forEach(l => {
      if (l && l.url && l.url.trim()) urls.add(l.url.trim());
    });
  }
  return [...urls].sort().join('|');
}

function findTrueDuplicates() {
  const groups = new Map();
  movies.forEach((m) => {
    const poster = (m.poster || '').trim();
    const linksSig = getMovieLinksSignature(m);
    // On ignore les fiches sans affiche ou sans lien pour ne pas supprimer par erreur
    if (!poster || !linksSig) return;

    const key = poster + '::' + linksSig;
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(m);
  });

  const dupes = [];
  groups.forEach((list) => {
    if (list.length > 1) {
      // On trie pour garder la fiche la plus complète (celle qui a le plus de données/crédits)
      list.sort((a, b) => JSON.stringify(b).length - JSON.stringify(a).length);
      // Toutes les fiches après la première (index 0) sont des doublons à supprimer
      for (let i = 1; i < list.length; i++) {
        dupes.push({
          duplicate: list[i],
          kept: list[0],
          linksSig: getMovieLinksSignature(list[i])
        });
      }
    }
  });
  return dupes;
}

function openDupesModal() {
  _trueDupesToDelete = findTrueDuplicates();
  const listEl = document.getElementById('dupes-list');
  const subEl = document.getElementById('dupes-subtitle');
  const delBtn = document.getElementById('dupes-delete-all-btn');

  if (_trueDupesToDelete.length === 0) {
    subEl.textContent = "Aucun doublon trouvé dans ta bibliothèque !";
    delBtn.style.display = 'none';
    listEl.innerHTML = `<div style="text-align:center; padding:30px; color:#5e5e90; font-size:13px;">✅ Ta bibliothèque est 100 % propre : aucun film n'a à la fois la même affiche et le même lien.</div>`;
  } else {
    subEl.textContent = `${_trueDupesToDelete.length} doublon(s) trouvé(s) (1 exemplaire sera conservé pour chaque film)`;
    delBtn.style.display = 'inline-block';
    delBtn.textContent = `🗑 Supprimer les ${_trueDupesToDelete.length} doublon(s)`;
    delBtn.disabled = false;

    listEl.innerHTML = _trueDupesToDelete.map((item) => {
      const m = item.duplicate;
      const firstLink = item.linksSig.split('|')[0] || '';
      return `
        <div style="display:flex; align-items:center; gap:12px; background:#16161f; border:1px solid rgba(255,255,255,0.06); padding:10px; border-radius:10px;">
          <img src="${m.poster || ''}" style="width:42px; height:63px; object-fit:cover; border-radius:5px; flex-shrink:0;" onerror="this.style.display='none'">
          <div style="flex:1; min-width:0;">
            <div style="font-weight:700; font-size:13px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">
              ${escapeHtml(m.title || 'Sans titre')} <span style="background:rgba(255,255,255,0.08); font-size:10px; padding:2px 6px; border-radius:4px; margin-left:4px;">${m.quality || ''}</span>
            </div>
            <div style="color:#94a3b8; font-size:11px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; margin-top:2px;">${escapeHtml(firstLink)}</div>
            <div style="color:#4ade80; font-size:10px; margin-top:2px;">✓ L'original est conservé, cette copie sera supprimée</div>
          </div>
        </div>
      `;
    }).join('');
  }

  document.getElementById('dupes-modal').style.display = 'flex';
}

async function deleteAllTrueDupes(btnEl) {
  if (!_trueDupesToDelete || _trueDupesToDelete.length === 0) return;

  if (!confirm(`Supprimer définitivement ces ${_trueDupesToDelete.length} doublon(s) ?\n(L'exemplaire original de chaque film sera bien conservé)`)) return;

  btnEl.textContent = "⏳ Suppression...";
  btnEl.disabled = true;

  let ok = 0, failed = 0;
  for (const item of _trueDupesToDelete) {
    const m = item.duplicate;
    if (!m) continue;
    if (await deleteMovieRemote(m)) ok++; else failed++;
  }

  render();
  document.getElementById('dupes-modal').style.display = 'none';
  alert(`✅ ${ok} doublon(s) supprimé(s).` + (failed ? `\n⚠️ ${failed} suppression(s) refusée(s) par Supabase (doublons conservés).` : ''));
}

// ── Ergonomic Keyboard Shortcuts ──────────────────
document.addEventListener('keydown', e => {
  const tag = (document.activeElement && document.activeElement.tagName) || '';
  const isInput = ['INPUT', 'TEXTAREA', 'SELECT'].includes(tag);

  if ((e.key === '/' && !isInput) || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) {
    e.preventDefault();
    const sb = document.getElementById('sb');
    if (sb) { sb.focus(); sb.select(); }
  } else if (e.key === 'Escape') {
    closeAllDD();
    if (document.getElementById('dmod')?.classList.contains('open')) closeDet();
    else if (document.getElementById('rmod')?.classList.contains('open')) closeRnd();
    else if (document.getElementById('fmod')?.classList.contains('open')) closeFilmo();
    else if (document.getElementById('modal')?.classList.contains('open')) closeModal();
    else if (document.getElementById('dead-links-modal')?.style.display === 'flex') document.getElementById('dead-links-modal').style.display = 'none';
    else if (document.getElementById('dupes-modal')?.style.display === 'flex') document.getElementById('dupes-modal').style.display = 'none';
    else if (document.getElementById('sc-detail-page')?.style.display === 'flex') closeScDetail();
    else if (document.getElementById('sc-page')?.style.display === 'flex') closeSmartCollections();
  }
});
</script>
</body>
</html>
