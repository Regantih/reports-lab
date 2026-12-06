
(function () {
  'use strict';

  // Chapter order mirrors template.py CHAPTERS list
  const CHAPTER_ORDER = (window.__CHAPTERS_META__ || []).map(c => ({num:c.num, slug:c.slug, title:c.title}));

  const TYPE_ICONS = {question:'❓', analogy:'💡', stuck:'😤', 'got-it':'✅'};
  const TYPE_LABELS = {question:'Question', analogy:'Analogy', stuck:'Stuck-on', 'got-it':'Got-it'};

  let allNotes = {};  // slug → notes[]
  let activeFilter = 'all';

  function loadAll() {
    const result = {};
    CHAPTER_ORDER.forEach(ch => {
      const key = `fml.notes.${ch.slug}`;
      try {
        const raw = localStorage.getItem(key);
        if (raw) result[ch.slug] = JSON.parse(raw);
      } catch (_) {}
    });
    return result;
  }

  function escHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function render() {
    const content = document.getElementById('notes-content');
    const countEl = document.getElementById('notes-count');
    allNotes = loadAll();

    // Gather chapters that have matching notes
    const chapters = [];
    let totalVisible = 0;

    CHAPTER_ORDER.forEach(ch => {
      const chNotes = (allNotes[ch.slug] || []).filter(n =>
        activeFilter === 'all' || n.type === activeFilter
      );
      if (chNotes.length > 0) {
        chapters.push({ ch, notes: chNotes });
        totalVisible += chNotes.length;
      }
    });

    countEl.textContent = totalVisible
      ? `${totalVisible} note${totalVisible !== 1 ? 's' : ''}`
      : '';

    if (totalVisible === 0) {
      const totalAll = Object.values(allNotes).reduce((s, a) => s + a.length, 0);
      content.innerHTML = emptyStateHtml(totalAll, activeFilter);
      return;
    }

    const html = chapters.map(({ ch, notes }) => {
      const noteCards = notes.map(note => noteCardHtml(ch, note)).join('');
      return `<section class="notes-chapter">
        <div class="notes-chapter__heading">
          <span class="notes-chapter__num">Ch ${ch.num}</span>
          <h2 class="notes-chapter__title">${escHtml(ch.title)}</h2>
          <a class="notes-chapter__link" href="${ch.slug}.html">Read chapter →</a>
        </div>
        <div class="notes-list">${noteCards}</div>
      </section>`;
    }).join('');

    content.innerHTML = html;
  }

  function noteCardHtml(ch, note) {
    const icon = TYPE_ICONS[note.type] || '📝';
    const label = TYPE_LABELS[note.type] || note.type;
    const href = `${ch.slug}.html#${note.paraId}`;
    return `<a class="note-card" data-type="${escHtml(note.type)}" href="${escHtml(href)}">
      <span class="note-card__icon">${icon}</span>
      <div class="note-card__body">
        <div class="note-card__type">${escHtml(label)}</div>
        <p class="note-card__text">${escHtml(note.body)}</p>
        <div class="note-card__para">${escHtml(note.paraId)}</div>
      </div>
      <span class="note-card__jump">→</span>
    </a>`;
  }

  function emptyStateHtml(totalAll, filter) {
    if (totalAll === 0) {
      return `<div class="notes-empty">
        <div class="notes-empty__icon">✎</div>
        <p class="notes-empty__title">No notes yet</p>
        <p class="notes-empty__text">Hover any paragraph in a chapter and click ✎ to add your first margin note.</p>
        <a class="notes-empty__cta" href="01-quartz.html">Start Chapter 1 →</a>
      </div>`;
    }
    return `<div class="notes-empty">
      <div class="notes-empty__icon">🔍</div>
      <p class="notes-empty__title">No ${filter} notes</p>
      <p class="notes-empty__text">You have ${totalAll} note${totalAll !== 1 ? 's' : ''} across your chapters, but none of type "${filter}".</p>
    </div>`;
  }

  // ── Filter buttons ─────────────────────────────────────────────────────────
  document.querySelectorAll('.notes-filter').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.notes-filter').forEach(b => b.classList.remove('notes-filter--active'));
      btn.classList.add('notes-filter--active');
      activeFilter = btn.dataset.filter;
      render();
    });
  });

  // ── Markdown export ────────────────────────────────────────────────────────
  document.getElementById('notes-export-btn').addEventListener('click', () => {
    const all = loadAll();
    const lines = ['# My Margin Notes — Finance Modeling Course Library', ''];

    CHAPTER_ORDER.forEach(ch => {
      const notes = all[ch.slug] || [];
      if (!notes.length) return;

      lines.push(`## Chapter ${ch.num}: ${ch.title}`);
      lines.push('');

      const byType = {};
      notes.forEach(n => {
        (byType[n.type] = byType[n.type] || []).push(n);
      });

      Object.entries(byType).forEach(([type, typeNotes]) => {
        const label = TYPE_LABELS[type] || type;
        lines.push(`### ${TYPE_ICONS[type] || ''} ${label}`);
        lines.push('');
        typeNotes.forEach(n => {
          lines.push(`- **${label}** (${n.paraId})`);
          lines.push(`  > ${n.body.replace(/\n/g, '\n  > ')}`);
          lines.push('');
        });
      });
    });

    const md = lines.join('\n');
    const blob = new Blob([md], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'finance-modeling-course-library-notes.md';
    a.click();
    URL.revokeObjectURL(url);
  });

  // ── Initial render ──────────────────────────────────────────────────────────
  render();
})();
