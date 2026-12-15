// The app's own short recordings (whatool-swift#537) stand in for the drawn animations: each plays muted, in a loop,
// only while it is on screen, and not at all under prefers-reduced-motion, where its poster (the first frame, or the last where the recording ends on its result) stays.
const videos = [...document.querySelectorAll('video[data-app-video]')];
const still = matchMedia('(prefers-reduced-motion: reduce)');
if (videos.length) {
  const play = (v) => { if (!still.matches) v.play().catch(() => {}); };
  const seen = new IntersectionObserver((es) => {
    for (const e of es) {
      const v = e.target;
      if (e.isIntersecting) { if (v.preload === 'none') v.preload = 'auto'; play(v); } else v.pause();
    }
  }, { threshold: 0.25 });
  videos.forEach((v) => { v.muted = true; seen.observe(v); });
  still.addEventListener('change', () => videos.forEach((v) => (still.matches ? v.pause() : null)));
}
