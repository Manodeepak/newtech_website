/* ==========================================================================
   NEWTECH AUTOCOMPONENTS PVT LTD - INTERACTIVE FRONTEND JS
   Enhanced Accessible & Responsive Mobile Drawer, Lightbox, & Stat Counters
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Toggle & Body Scroll Lock
  const mobileToggle = document.getElementById('mobileToggle');
  const navMenu = document.getElementById('navMenu');

  if (mobileToggle && navMenu) {
    mobileToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      const isActive = navMenu.classList.toggle('active');
      document.body.classList.toggle('nav-open', isActive);
      mobileToggle.setAttribute('aria-expanded', String(isActive));
      mobileToggle.innerHTML = isActive ? '✕' : '☰';
    });

    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
      if (navMenu.classList.contains('active') && !navMenu.contains(e.target) && !mobileToggle.contains(e.target)) {
        navMenu.classList.remove('active');
        document.body.classList.remove('nav-open');
        mobileToggle.setAttribute('aria-expanded', 'false');
        mobileToggle.innerHTML = '☰';
      }
    });

    // Close menu on Escape key press
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && navMenu.classList.contains('active')) {
        navMenu.classList.remove('active');
        document.body.classList.remove('nav-open');
        mobileToggle.setAttribute('aria-expanded', 'false');
        mobileToggle.innerHTML = '☰';
      }
    });
  }

  // 1.5. Mobile & Accessible Nav Dropdown Toggle
  const dropdownToggles = document.querySelectorAll('.nav-dropdown-toggle');
  dropdownToggles.forEach(toggle => {
    toggle.addEventListener('click', (e) => {
      e.preventDefault(); // Prevent jump if it's an anchor, or default button action
      
      // Close other open dropdowns for accordion effect on mobile
      const parent = toggle.closest('.nav-dropdown');
      const isExpanded = parent.classList.contains('is-active');
      
      document.querySelectorAll('.nav-dropdown').forEach(dropdown => {
        dropdown.classList.remove('is-active');
        const btn = dropdown.querySelector('.nav-dropdown-toggle');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      });

      if (!isExpanded) {
        parent.classList.add('is-active');
        toggle.setAttribute('aria-expanded', 'true');
      }
    });
  });

  // 2. Facility Lightbox Modal
  const galleryItems = document.querySelectorAll('.lightbox-trigger');
  const lightboxModal = document.getElementById('lightboxModal');
  const lightboxImg = document.getElementById('lightboxImg');
  const lightboxTitle = document.getElementById('lightboxTitle');
  const lightboxDesc = document.getElementById('lightboxDesc');
  const lightboxClose = document.getElementById('lightboxClose');

  function closeLightbox() {
    if (lightboxModal) {
      lightboxModal.classList.remove('active');
      document.body.classList.remove('modal-open');
    }
  }

  if (galleryItems.length && lightboxModal) {
    galleryItems.forEach(item => {
      item.addEventListener('click', (e) => {
        e.preventDefault();
        const imgSrc = item.dataset.img || item.getAttribute('href');
        const title = item.dataset.title || '';
        const desc = item.dataset.desc || '';

        if (lightboxImg) lightboxImg.src = imgSrc;
        if (lightboxTitle) lightboxTitle.textContent = title;
        if (lightboxDesc) lightboxDesc.textContent = desc;

        lightboxModal.classList.add('active');
        document.body.classList.add('modal-open');
      });
    });

    if (lightboxClose) {
      lightboxClose.addEventListener('click', closeLightbox);
    }

    lightboxModal.addEventListener('click', (e) => {
      if (e.target === lightboxModal) {
        closeLightbox();
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && lightboxModal.classList.contains('active')) {
        closeLightbox();
      }
    });
  }

  // 3. Counter Animation for Statistics
  const statNumbers = document.querySelectorAll('.stat-number');
  if (statNumbers.length && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries, obs) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const el = entry.target;
          const rawText = el.textContent;
          const match = rawText.match(/(\d+)/);
          if (match) {
            const targetVal = parseInt(match[1], 10);
            let current = 0;
            const step = Math.ceil(targetVal / 30);
            const timer = setInterval(() => {
              current += step;
              if (current >= targetVal) {
                current = targetVal;
                clearInterval(timer);
              }
              el.textContent = rawText.replace(/\d+/, current);
            }, 30);
          }
          obs.unobserve(el);
        }
      });
    }, { threshold: 0.4 });

    statNumbers.forEach(stat => observer.observe(stat));
  }
});
