/* Load external video frames only after an explicit visitor click. */
(function () {
  "use strict";
  var buttons = document.querySelectorAll("button[data-dd-video]");
  Array.prototype.forEach.call(buttons, function(button) {
    button.addEventListener("click", function() {
      var video = button.getAttribute("data-dd-video");
      if (!/^\d{10,25}$/.test(video)) return;
      var frame = document.createElement("iframe");
      frame.src = "https://www.tiktok.com/player/v1/" + video + "?autoplay=0&loop=0";
      frame.title = button.getAttribute("data-dd-title") || "DeutschDreams educational video";
      frame.className = "dd-iframe";
      frame.allow = "fullscreen; encrypted-media; picture-in-picture";
      frame.allowFullscreen = true;
      frame.referrerPolicy = "strict-origin-when-cross-origin";
      frame.tabIndex = 0;
      button.replaceWith(frame);
      frame.focus();
    }, { once: true });
  });
})();
