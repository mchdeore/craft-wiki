// The CRAFT site. Docs pages list their own sections. Home page: play feature clips only while they are on screen.
// Clips are preload="none" with their poster always shown. With reduced
// motion, nothing autoplays; a play button starts and stops each clip.
(function () {
  var topbar = document.querySelector(".topbar");
  function onScroll() { if (topbar) topbar.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // "On this page": the docs page's own sections, when there are at least three.
  var toc = document.querySelector(".docs-toc");
  var heads = document.querySelectorAll(".prose h2[id]");
  if (toc && heads.length > 2) {
    Array.prototype.forEach.call(heads, function (head) {
      var item = document.createElement("li"), link = document.createElement("a");
      link.href = "#" + head.id;
      link.textContent = head.textContent;
      item.appendChild(link);
      toc.querySelector("ul").appendChild(item);
    });
    toc.hidden = false;
  }

  // A docs picture opens at its full size.
  Array.prototype.forEach.call(document.querySelectorAll(".prose img"), function (img) {
    var link = document.createElement("a");
    link.href = img.src;
    link.title = "Open the full-size picture";
    img.parentNode.insertBefore(link, img);
    link.appendChild(img);
  });

  Array.prototype.forEach.call(document.querySelectorAll(".film.has-play"), function (box) {
    var v = box.querySelector("video");
    var b = box.querySelector(".film-play");
    if (!v || !b) return;
    // One play affordance: hide the native controls until the film starts.
    v.removeAttribute("controls");
    function started() { box.classList.add("started"); v.setAttribute("controls", ""); }
    v.addEventListener("play", started);
    b.addEventListener("click", function () {
      started();
      var p = v.play();
      if (p && p.catch) p.catch(function () {});
    });
  });

  // Product demo chapters: seek the demo film to a scene and play it.
  var demo = document.getElementById("demo-video");
  if (demo) {
    Array.prototype.forEach.call(document.querySelectorAll(".chap[data-seek]"), function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        var t = parseFloat(a.getAttribute("data-seek")) || 0;
        function go() {
          try { demo.currentTime = t; } catch (err) {}
          var p = demo.play();
          if (p && p.catch) p.catch(function () {});
        }
        if (demo.readyState >= 1) go();
        else {
          demo.addEventListener("loadedmetadata", go, { once: true });
          demo.preload = "metadata";
          demo.load();
        }
        demo.scrollIntoView({ behavior: "smooth", block: "center" });
      });
    });
  }

  var clips = Array.prototype.slice.call(document.querySelectorAll("video.clip"));
  if (!clips.length) return;

  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canObserve = "IntersectionObserver" in window;
  if (reduce || !canObserve) document.documentElement.classList.add("no-autoplay");

  function load(v) {
    if (!v.getAttribute("src") && v.dataset.src) v.setAttribute("src", v.dataset.src);
  }
  function play(v) {
    load(v);
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
    v.parentNode.classList.add("playing");
  }
  function pause(v) {
    if (!v.paused) v.pause();
    v.parentNode.classList.remove("playing");
  }

  clips.forEach(function (v) {
    // Reveal the video under its poster image once it has a frame to show.
    v.addEventListener("playing", function () { v.parentNode.classList.add("started"); });
    var btn = v.parentNode.querySelector(".clip-play");
    if (btn) btn.addEventListener("click", function () { v.paused ? play(v) : pause(v); });
  });

  if (reduce || !canObserve) return;

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting && e.intersectionRatio >= 0.5) play(e.target);
      else pause(e.target);
    });
  }, { threshold: [0, 0.5, 1] });
  clips.forEach(function (v) { io.observe(v); });

  document.addEventListener("visibilitychange", function () {
    if (document.hidden) clips.forEach(pause);
    else clips.forEach(function (v) { io.unobserve(v); io.observe(v); });
  });
})();
