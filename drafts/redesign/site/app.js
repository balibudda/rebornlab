// Меню, шапка, карусель кейсов
(() => {
  const hdr = document.querySelector('.hdr')
  const onScroll = () => hdr.classList.toggle('sc', scrollY > 8)
  addEventListener('scroll', onScroll, { passive: true }); onScroll()

  const b = document.getElementById('burger'), m = document.getElementById('mnav')
  const close = () => { m.hidden = true; b.setAttribute('aria-expanded', 'false'); document.body.style.overflow = '' }
  b.addEventListener('click', () => {
    const open = m.hidden
    m.hidden = !open; b.setAttribute('aria-expanded', String(open)); document.body.style.overflow = open ? 'hidden' : ''
  })
  m.addEventListener('click', e => { if (e.target.closest('a')) close() })
  addEventListener('resize', () => { if (innerWidth > 1180) close() })

  // 12.12: точек под каруселью больше нет — без них скрипт падал и не доходил до «Ещё услуги»
  const t = document.getElementById('track'), dots = document.getElementById('dots')
  if (!t) return
  const cards = [...t.children]
  if (dots) cards.forEach(() => dots.appendChild(document.createElement('i')))
  const step = () => cards[0].getBoundingClientRect().width + parseFloat(getComputedStyle(t).columnGap || 20)
  const pv = document.getElementById('prev'), nx = document.getElementById('next')
  if (pv) pv.onclick = () => t.scrollBy({ left: -step(), behavior: 'smooth' })
  if (nx) nx.onclick = () => {
    const end = t.scrollLeft + t.clientWidth >= t.scrollWidth - 4
    end ? t.scrollTo({ left: 0, behavior: 'smooth' }) : t.scrollBy({ left: step(), behavior: 'smooth' })
  }
  const mark = () => {
    const i = Math.round(t.scrollLeft / step())
    if (dots) [...dots.children].forEach((d, k) => d.classList.toggle('on', k === i))
  }
  t.addEventListener('scroll', mark, { passive: true }); mark()

  // дуги карты рисуются, когда карта видна
  const arcs = document.querySelector('.arcs')
  if (arcs && 'IntersectionObserver' in window) {
    arcs.style.animationPlayState = 'paused'
    arcs.querySelectorAll('path').forEach(p => p.style.animationPlayState = 'paused')
    new IntersectionObserver((es, o) => es.forEach(e => {
      if (e.isIntersecting) { arcs.querySelectorAll('path').forEach(p => p.style.animationPlayState = 'running'); o.disconnect() }
    }), { threshold: .3 }).observe(arcs)
  }
})()

// «Ещё услуги»: открыть/закрыть, вне — закрыть, Esc
;(() => {
  const b = document.getElementById('moreBtn'), p = document.getElementById('morePop')
  if (!b) return
  const set = o => { p.hidden = !o; b.setAttribute('aria-expanded', String(o)) }
  b.addEventListener('click', e => { e.stopPropagation(); set(p.hidden) })
  document.addEventListener('click', e => { if (!p.hidden && !p.contains(e.target)) set(false) })
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !p.hidden) { set(false); b.focus() } })
})()
