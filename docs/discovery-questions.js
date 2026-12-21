'use strict';
(() => {
  const panels = [...document.querySelectorAll('[data-path]')];
  const choices = [...document.querySelectorAll('[data-target]')];
  const update = p => {
    const fields = [...p.querySelectorAll('textarea')];
    const n = fields.filter(f => f.value.trim()).length;
    p.querySelector('progress').value = n;
    p.querySelector('[data-progress]').textContent = n + ' of ' + fields.length + ' reflections completed';
  };
  const show = name => {
    if (!panels.some(p => p.dataset.path === name)) name = panels[0].dataset.path;
    panels.forEach(p => {p.hidden = p.dataset.path !== name;});
    choices.forEach(c => {if(c.dataset.target === name)c.setAttribute('aria-current','true');else c.removeAttribute('aria-current');});
  };
  panels.forEach(p => {
    p.querySelectorAll('textarea').forEach(f => f.addEventListener('input', () => update(p)));
    p.querySelector('[data-clear]').addEventListener('click', () => {p.querySelectorAll('textarea').forEach(f => f.value='');update(p);});
    update(p);
  });
  const route = () => {const k = location.hash.slice(1);if(panels.some(p=>p.dataset.path===k))show(k);else if(!panels.some(p=>!p.hidden))show(panels[0].dataset.path);};
  show(location.hash.slice(1)); window.addEventListener('hashchange',route);
})();
