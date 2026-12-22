(function () {
  // A word in the page's language, from window.UI_TEXT (base_build.html), or the English one.
  function uiWord(key, english) {
    return (window.UI_TEXT && window.UI_TEXT[key]) || english;
  }

  function attrWord(key, english) {
    return String(uiWord(key, english)).replace(/[&<>"]/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch];
    });
  }

  const galleryItems = [];
  let currentIndex = 0;
  let opener = null;

  const lightbox = document.createElement("div");
  lightbox.id = "imgLightbox";
  lightbox.setAttribute("role", "dialog");
  lightbox.setAttribute("aria-modal", "true");
  lightbox.setAttribute("aria-label", uiWord("lightbox_label", "Enlarged picture"));
  lightbox.innerHTML =
    '<button class="nav prev" type="button" aria-label="' + attrWord("lightbox_prev", "Previous image") + '">&#10094;</button>' +
    "<figure>" +
    '<img alt="">' +
    "<figcaption></figcaption>" +
    "</figure>" +
    '<button class="nav next" type="button" aria-label="' + attrWord("lightbox_next", "Next image") + '">&#10095;</button>' +
    '<button class="close" type="button" aria-label="' + attrWord("close", "Close") + '">&times;</button>';
  let isSwiping = false;
  let touchStartX = 0;

  lightbox.addEventListener("click", function () {
    if (isSwiping) {
      isSwiping = false;
      return;
    }
    closeLightbox();
  });

  function closeLightbox() {
    if (!lightbox.classList.contains("show")) return;
    lightbox.classList.remove("show");
    if (opener) opener.focus({ preventScroll: true });
  }

  lightbox.addEventListener(
    "touchstart",
    function (e) {
      touchStartX = e.touches[0].clientX;
      isSwiping = false;
    },
    { passive: true }
  );

  lightbox.addEventListener(
    "touchmove",
    function (e) {
      if (Math.abs(e.touches[0].clientX - touchStartX) > 30) {
        isSwiping = true;
      }
    },
    { passive: true }
  );

  lightbox.addEventListener("touchend", function (e) {
    if (!isSwiping) return;
    const diff = e.changedTouches[0].clientX - touchStartX;
    if (diff > 0) {
      showLightbox(currentIndex - 1);
    } else {
      showLightbox(currentIndex + 1);
    }
  });
  document.body.appendChild(lightbox);

  const prevBtn = lightbox.querySelector(".prev");
  const nextBtn = lightbox.querySelector(".next");
  prevBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    showLightbox(currentIndex - 1);
  });
  nextBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    showLightbox(currentIndex + 1);
  });

  document.addEventListener("keydown", function (e) {
    if (!lightbox.classList.contains("show")) return;
    if (e.key === "ArrowLeft") showLightbox(currentIndex - 1);
    else if (e.key === "ArrowRight") showLightbox(currentIndex + 1);
    else if (e.key === "Escape") closeLightbox();
    else if (e.key === "Tab") {
      // The page behind is covered: the Tab key stays among the three buttons.
      const buttons = Array.from(lightbox.querySelectorAll("button"));
      const at = buttons.indexOf(document.activeElement);
      const step = e.shiftKey ? -1 : 1;
      e.preventDefault();
      buttons[(at + step + buttons.length) % buttons.length].focus();
    }
  });

  // A picture smaller than the window is drawn larger, up to twice its own size, so that the
  // enlarged view is never smaller than the picture on the page.
  const large = lightbox.querySelector("img");
  function fitLarge() {
    if (!large.naturalWidth) return;
    const scale = Math.min(
      (window.innerWidth * 0.9) / large.naturalWidth,
      (window.innerHeight * 0.82) / large.naturalHeight,
      2
    );
    large.style.width = scale > 1 ? Math.round(large.naturalWidth * scale) + "px" : "";
  }
  large.addEventListener("load", fitLarge);
  window.addEventListener("resize", function () {
    if (lightbox.classList.contains("show")) fitLarge();
  });

  function showLightbox(index) {
    if (!galleryItems.length) return;
    if (index < 0) index = galleryItems.length - 1;
    if (index >= galleryItems.length) index = 0;
    currentIndex = index;
    const item = galleryItems[currentIndex];
    const picture = shownImage(item.images);
    large.style.width = "";
    large.src = picture.dataset.full || picture.src;
    if (large.complete) fitLarge();
    large.alt = item.caption || "";
    lightbox.querySelector("figcaption").textContent = item.caption || "";
    lightbox.classList.add("show");
  }

  // A picture with a dark twin comes as two images, one of them hidden by the theme.
  function shownImage(images) {
    return (
      images.find(function (img) {
        return img.getClientRects().length > 0;
      }) || images[0]
    );
  }

  function initGallery() {
    let idx = 0;
    document.querySelectorAll(".project-content .thumb").forEach(function (button) {
      const fig = button.closest("figure");
      const images = Array.from(button.querySelectorAll("img"));
      const capEl = fig.querySelector("figcaption");
      const i = idx;
      galleryItems.push({
        images: images,
        caption: capEl ? capEl.textContent.trim() : "",
      });
      button.addEventListener("click", function () {
        opener = button;
        showLightbox(i);
        lightbox.querySelector(".close").focus();
      });
      idx += 1;
    });
  }

  // One place photographed again and again: the pictures lie on top of each other, and a slider shows the
  // first 1, 2, 3... of them. It plays once when it comes into view, unless the reader wants no motion.
  function initPlayers() {
    document.querySelectorAll("[data-play]").forEach(function (row) {
      const set = row.querySelector(".picture-row-set");
      const shots = Array.from(row.querySelectorAll(".shot"));
      const labels = shots.map(function (shot) {
        return shot.querySelector("figcaption").textContent;
      });
      const first = shots[0].querySelector("img");
      const last = shots.length;
      const bar = document.createElement("div");
      let timer = 0;

      bar.className = "player-bar";
      bar.innerHTML =
        '<button type="button" class="player-button">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="player-go" d="M7 4.5v15l12.5-7.5z"/>' +
        '<path class="player-hold" d="M6.5 5h4v14h-4zM13.5 5h4v14h-4z"/></svg></button>' +
        '<input type="range" min="1" max="' + last + '" step="1" value="1">' +
        "<p></p>";
      const button = bar.querySelector("button");
      const slider = bar.querySelector("input");
      const words = bar.querySelector("p");
      slider.setAttribute("aria-label", row.dataset.play);

      function show(n) {
        shots.forEach(function (shot, i) {
          shot.classList.toggle("is-on", i < n);
          shot.setAttribute("aria-hidden", i === n - 1 ? "false" : "true");
        });
        slider.value = n;
        slider.setAttribute("aria-valuetext", labels[n - 1]);
        words.textContent = labels[n - 1];
      }

      function stop() {
        window.clearInterval(timer);
        timer = 0;
        row.classList.remove("is-playing");
        button.setAttribute("aria-label", uiWord("play", "Play"));
      }

      function play() {
        if (Number(slider.value) === last) show(1);
        row.classList.add("is-playing");
        button.setAttribute("aria-label", uiWord("pause", "Pause"));
        timer = window.setInterval(function () {
          show(Number(slider.value) + 1);
          if (Number(slider.value) === last) stop();
        }, 650);
      }

      set.style.aspectRatio = first.getAttribute("width") + " / " + first.getAttribute("height");
      row.classList.add("is-player");
      set.after(bar);
      show(1);
      stop();

      let touched = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      button.addEventListener("click", function () {
        touched = true;
        if (timer) stop();
        else play();
      });
      slider.addEventListener("input", function () {
        touched = true;
        stop();
        show(Number(slider.value));
      });

      const seen = new IntersectionObserver(
        function (entries) {
          if (!entries[0].isIntersecting) return;
          seen.disconnect();
          const ready = shots.map(function (shot) {
            const img = shot.querySelector("img");
            img.loading = "eager";
            return img.decode().catch(function () {});
          });
          Promise.all(ready).then(function () {
            if (!touched) play();
          });
        },
        { threshold: 0.7 }
      );
      seen.observe(set);
    });
  }

  // A film may come in several sizes (data-srcset, widths in pixels), smallest first. `side` is the short side,
  // the number readers know: 720, 1080, 2160.
  function filmRungs(film) {
    const shape = Math.min(film.width, film.height) / film.width || 1;
    return (film.dataset.srcset || "")
      .split(",")
      .map(function (part) {
        const bits = part.trim().split(/\s+/);
        const width = parseInt(bits[1], 10);
        return { src: bits[0], width: width, side: Math.round(width * shape) };
      })
      .filter(function (rung) {
        return rung.src && rung.width;
      })
      .sort(function (a, b) {
        return a.width - b.width;
      });
  }

  // The reader's pick of quality: "auto", or a short side in pixels. It holds for every film until the tab closes.
  const FILM_QUALITY = "filmQuality";
  let filmQuality = "auto";
  try {
    filmQuality = parseInt(sessionStorage.getItem(FILM_QUALITY), 10) || "auto";
  } catch (error) {}

  // A short silent film plays, looping, while it is in view and stops when it leaves. A reader who wants no
  // motion gets the poster and the controls; one who pauses or plays it has the say from then on.
  // On "Auto" the page loads the copy that is sharp in the player, before any of it is fetched: a phone or an
  // ordinary screen gets the small one, a fine screen the large one. Full screen moves to the copy that is sharp
  // on the whole screen and keeps the place. A reader who asked the browser to save data keeps the smallest.
  // The buttons under the film pick one copy instead, in full screen too.
  function initFilms() {
    const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const frugal = Boolean(navigator.connection && navigator.connection.saveData);
    const films = Array.from(document.querySelectorAll("video[data-film]"));

    films.forEach(function (film) {
      const rungs = filmRungs(film);
      const poster = film.poster;
      const buttons = [];
      let wanted = "";
      let touched = false;
      let swap = null;

      function quietly(action) {
        wanted = action;
        const done = film[action]();
        if (done && done.catch) done.catch(function () {});
      }

      // The frame on screen, held as the poster while another copy loads, so the picture does not blink.
      function holdFrame() {
        const canvas = document.createElement("canvas");
        canvas.width = Math.min(film.videoWidth, 1920);
        canvas.height = Math.round((canvas.width * film.videoHeight) / film.videoWidth);
        try {
          canvas.getContext("2d").drawImage(film, 0, 0, canvas.width, canvas.height);
          film.poster = canvas.toDataURL("image/jpeg", 0.85);
        } catch (error) {}
      }

      function load(rung) {
        if (!rung || film.getAttribute("src") === rung.src) return;
        if (film.readyState === 0 && film.paused && !swap) {
          film.src = rung.src;
          return;
        }
        // A second change before the first has loaded keeps the place and the play state of the first.
        if (!swap) {
          swap = { place: film.currentTime, resume: !film.paused };
          if (film.readyState >= 2) holdFrame();
        }
        film.preload = "auto";
        film.src = rung.src;
      }

      film.addEventListener("loadedmetadata", function () {
        if (!swap) return;
        const from = swap;
        swap = null;
        if (from.place) film.currentTime = from.place;
        else film.poster = poster;
        if (from.resume) quietly("play");
      });
      film.addEventListener("seeked", function () {
        if (!swap && film.poster !== poster) film.poster = poster;
      });

      function sharpAt(need) {
        if (frugal) return rungs[0];
        return (
          rungs.find(function (rung) {
            return rung.width >= need * 0.9;
          }) || rungs[rungs.length - 1]
        );
      }

      // The largest copy within the reader's pick: 4K gives 1080p where a film has no 4K.
      function picked() {
        const within = rungs.filter(function (rung) {
          return rung.side <= filmQuality;
        });
        return within[within.length - 1] || rungs[0];
      }

      film.fitPage = function () {
        if (filmQuality !== "auto") load(picked());
        else if (film.clientWidth) load(sharpAt(film.clientWidth * Math.min(window.devicePixelRatio || 1, 2)));
        film.showQuality();
      };

      film.fitScreen = function () {
        const width = film.videoWidth || film.width;
        const height = film.videoHeight || film.height;
        if (filmQuality !== "auto" || !width || !height) return;
        const scale = Math.min(screen.width / width, screen.height / height);
        load(sharpAt(width * scale * (window.devicePixelRatio || 1)));
        film.showQuality();
      };

      function qualityName(side) {
        return side >= 2160 ? "4K" : side + "p";
      }

      film.showQuality = function () {
        const now = rungs.find(function (rung) {
          return rung.src === film.getAttribute("src");
        });
        buttons.forEach(function (button) {
          const on = button.value === String(filmQuality === "auto" || !now ? filmQuality : now.side);
          button.setAttribute("aria-pressed", String(on));
          if (button.value !== "auto") return;
          const auto = uiWord("film_auto", "Auto");
          button.textContent = on && now ? auto + " (" + qualityName(now.side) + ")" : auto;
        });
      };

      if (rungs.length > 1) {
        const bar = document.createElement("div");
        bar.className = "film-quality" + (film.classList.contains("film-wide") ? " film-wide" : " film-tall");
        bar.setAttribute("role", "group");
        bar.setAttribute("aria-label", uiWord("film_quality", "Quality"));
        const label = document.createElement("span");
        label.textContent = uiWord("film_quality", "Quality");
        label.setAttribute("aria-hidden", "true");
        bar.append(label);
        ["auto"]
          .concat(
            rungs.map(function (rung) {
              return rung.side;
            })
          )
          .forEach(function (value) {
            const button = document.createElement("button");
            button.type = "button";
            button.value = value;
            if (value !== "auto") button.textContent = qualityName(value);
            button.addEventListener("click", function () {
              filmQuality = value;
              try {
                sessionStorage.setItem(FILM_QUALITY, value);
              } catch (error) {}
              // A film that has not loaded yet only notes the pick; one that has takes it when it is next seen.
              films.forEach(function (other) {
                if (other === film || other.readyState === 0) other.fitPage();
                else other.showQuality();
              });
            });
            buttons.push(button);
            bar.append(button);
          });
        film.after(bar);
      }

      film.fitPage();
      if (still) return;

      film.addEventListener("play", function () {
        if (!swap && wanted !== "play") touched = true;
      });
      film.addEventListener("pause", function () {
        if (!swap && wanted !== "pause") touched = true;
      });

      new IntersectionObserver(
        function (entries) {
          if (entries[0].isIntersecting && (film.readyState === 0 || filmQuality !== "auto")) film.fitPage();
          if (touched) return;
          if (entries[0].isIntersecting) {
            film.preload = "auto";
            quietly("play");
          } else if (!film.paused) {
            quietly("pause");
          }
        },
        { threshold: 0.5 }
      ).observe(film);
    });

    function onFullScreen() {
      const shown = document.fullscreenElement || document.webkitFullscreenElement;
      if (shown && shown.fitScreen) shown.fitScreen();
    }
    if (films.length) {
      document.addEventListener("fullscreenchange", onFullScreen);
      document.addEventListener("webkitfullscreenchange", onFullScreen);
    }
  }

  function renderMath() {
    if (!window.renderMathInElement) return;
    const root = document.getElementById("projectContainer");
    if (!root) return;
    renderMathInElement(root, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "\\[", right: "\\]", display: true },
        { left: "$", right: "$", display: false },
        { left: "\\(", right: "\\)", display: false },
      ],
      throwOnError: false,
    });
    renderMathInElement(root, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false },
      ],
      throwOnError: false,
      macros: {
        "\\E": "\\times 10^{#1}",
        "\\unit": "\\,\\mathrm{#1}",
        "\\qty": "{#1}\\,\\mathrm{#2}",
        "\\He": "\\mathrm{He}^{+}",
        "\\K": "\\mathrm{K}",
        "\\eV": "\\mathrm{eV}",
      },
    });
  }

  function initOutline() {
    const links = Array.from(document.querySelectorAll(".rail-outline a"));
    if (!links.length) return;
    const byTarget = new Map();
    links.forEach(function (a) {
      const href = a.getAttribute("href") || "";
      const hash = href.indexOf("#");
      if (hash < 0) return;
      const id = decodeURIComponent(href.slice(hash + 1));
      const el = document.getElementById(id);
      if (!el) return;
      if (!byTarget.has(el)) byTarget.set(el, []);
      byTarget.get(el).push(a);
    });
    if (!byTarget.size) return;
    const observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          links.forEach(function (l) {
            l.classList.remove("is-active");
          });
          const activeLinks = byTarget.get(entry.target) || [];
          activeLinks.forEach(function (a) {
            a.classList.add("is-active");
          });
        });
      },
      { rootMargin: "-80px 0px -70% 0px", threshold: 0 }
    );
    byTarget.forEach(function (_links, el) {
      observer.observe(el);
    });
  }

  function initProjectDrawer() {
    const drawer = document.getElementById("projectDetailsDrawer");
    const openButton = document.querySelector("[data-project-drawer-open]");
    if (!drawer || !openButton) return;

    const closeButtons = Array.from(
      drawer.querySelectorAll("[data-project-drawer-close]")
    );
    const sheet = drawer.querySelector(".project-drawer-sheet");

    function openDrawer() {
      drawer.classList.add("is-open");
      drawer.setAttribute("aria-hidden", "false");
      openButton.setAttribute("aria-expanded", "true");
      document.body.classList.add("project-drawer-open");
      if (sheet) sheet.focus({ preventScroll: true });
    }

    function closeDrawer() {
      drawer.classList.remove("is-open");
      drawer.setAttribute("aria-hidden", "true");
      openButton.setAttribute("aria-expanded", "false");
      document.body.classList.remove("project-drawer-open");
      openButton.focus({ preventScroll: true });
    }

    openButton.addEventListener("click", openDrawer);
    closeButtons.forEach(function (button) {
      button.addEventListener("click", closeDrawer);
    });
    drawer.querySelectorAll("a[href*='#']").forEach(function (link) {
      link.addEventListener("click", closeDrawer);
    });
    // The page behind is covered, so the Tab key stays in the sheet, as in the picture viewer.
    function stops() {
      return Array.from(
        sheet.querySelectorAll("a[href], button:not([disabled]), input, summary, [tabindex]:not([tabindex='-1'])")
      ).filter(function (el) {
        return el.getClientRects().length > 0;
      });
    }

    document.addEventListener("keydown", function (e) {
      if (!drawer.classList.contains("is-open")) return;
      if (e.key === "Escape") {
        closeDrawer();
      } else if (e.key === "Tab" && sheet) {
        const all = stops();
        if (!all.length) return;
        const at = all.indexOf(document.activeElement);
        const step = e.shiftKey ? -1 : 1;
        e.preventDefault();
        all[at === -1 ? (e.shiftKey ? all.length - 1 : 0) : (at + step + all.length) % all.length].focus();
      }
    });
  }

  // In a short window the rail scrolls: start it where the open project shows.
  function showInRail() {
    const rail = document.getElementById("page-rail");
    const here = rail && rail.querySelector('[aria-current="page"]');
    if (!here) return;
    const below = here.getBoundingClientRect().bottom - rail.getBoundingClientRect().bottom;
    if (below > 0) rail.scrollTop += below + 60;
  }

  document.addEventListener("DOMContentLoaded", function () {
    showInRail();
    initGallery();
    initPlayers();
    initFilms();
    renderMath();
    initOutline();
    initProjectDrawer();
  });
})();
