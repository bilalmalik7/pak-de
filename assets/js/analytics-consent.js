/* Optional Google Analytics: no Google tag is requested before opt-in. */
(function () {
  "use strict";
  if(window.__ddAnalyticsInitialized) return;
  window.__ddAnalyticsInitialized=true;
  var id = "G-K89FJV4Q7S", key = "dd_analytics_consent", loaded = false;
  function read() { try { return localStorage.getItem(key); } catch (_) { return null; } }
  function save(v) { try { localStorage.setItem(key, v); } catch (_) {} }
  window["ga-disable-" + id] = read() !== "yes";
  function externalReferrer() {
    try { var origin=new URL(document.referrer).origin; return origin===location.origin || origin==="null" ? "" : origin; } catch (_) { return ""; }
  }
  function start() {
    window["ga-disable-" + id] = false;
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", {analytics_storage:"granted",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    window.gtag("js", new Date());
    window.gtag("config", id, {send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false});
    window.gtag("event", "page_view", {page_location:location.origin+location.pathname,page_referrer:externalReferrer(),page_title:document.title});
    var script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
    document.head.appendChild(script);
  }
  function clearCookies() {
    document.cookie.split(";").forEach(function (part) {
      var name = part.split("=")[0].trim();
      if (/^_ga(?:_|$)/.test(name)) {
        ["", "; domain="+location.hostname, "; domain=.german-dreams.info"].forEach(function(domain) {
          document.cookie = name+"=; Max-Age=0; path=/"+domain;
        });
      }
    });
  }
  function init() {
    var de=document.documentElement.lang.toLowerCase().indexOf("de")===0;
    var panel = document.createElement("section");
    panel.setAttribute("aria-label",de?"Analyse-Cookie-Einstellungen":"Analytics cookie preferences");
    panel.style.cssText="position:fixed;bottom:60px;left:16px;right:16px;max-width:520px;z-index:2147483646;background:#fff;color:#17231e;padding:18px;border:1px solid #bbb;border-radius:12px;box-shadow:0 4px 24px #0003;font:15px/1.5 system-ui";
    var p = document.createElement("p");
    p.textContent = de?"Optionale Analyse: Mit deiner Einwilligung misst Google Analytics Besuche, damit wir diese Website verbessern können. Google kann Nutzungs- und Geräteinformationen verarbeiten. Du kannst jederzeit ablehnen oder deine Auswahl ändern.":"Optional analytics: with your permission, Google Analytics measures visits and helps us improve this website. Google may process usage and device information. You can reject or change your choice at any time.";
    panel.appendChild(p);
    var settings = document.createElement("button");
    settings.type="button"; settings.textContent=de?"Cookie-Einstellungen":"Cookie settings";
    settings.style.cssText="position:fixed;bottom:8px;left:8px;z-index:2147483645;background:#fff;color:#17231e;border:1px solid #aaa;border-radius:6px;padding:8px;font:13px system-ui;cursor:pointer";
    settings.onclick=function(){panel.hidden=false;};
    function choose(v) {
      save(v); panel.hidden=true;
      if(v==="yes") start();
      else {
        window["ga-disable-"+id]=true;
        if(loaded && window.gtag) window.gtag("consent","update",{analytics_storage:"denied"});
        clearCookies();
        if(loaded) location.reload();
      }
    }
    [[de?"Analyse ablehnen":"Reject analytics","no"],[de?"Analyse akzeptieren":"Accept analytics","yes"]].forEach(function(pair){
      var b=document.createElement("button"); b.type="button"; b.textContent=pair[0];
      b.style.cssText="background:#fff;color:#17231e;border:1px solid #777;border-radius:6px;padding:9px;margin:6px 8px 0 0;font:inherit;cursor:pointer";
      b.onclick=function(){choose(pair[1]);}; panel.appendChild(b);
    });
    document.body.appendChild(panel); document.body.appendChild(settings);
    panel.hidden=read()==="yes"||read()==="no";
    if(read()==="yes") start();
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init); else init();
})();
