// Contact form: sends JSON to /api/lead and shows the result without leaving the page.
(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;
  var status = document.getElementById("contact-status");
  var btn = document.getElementById("contact-submit");
  var topicInput = document.getElementById("f-topic");
  var topicLine = document.getElementById("topic-line");
  var topicText = document.getElementById("topic-text");
  var defaultTopic = topicInput.value;

  var MESSAGES = {
    missing_fields: "Please add your name and a valid email.",
    bad_email: "That email address does not look right.",
    bad_website: "That website address does not look right.",
    bad_phone: "That phone number does not look right.",
    verification_failed: "The spam check did not pass. Please try again.",
    rate_limited: "Too many messages from this connection. Please try again later.",
    too_large: "That message is too long. Please shorten it.",
    forbidden: "Something went wrong. Please refresh the page and try again.",
    network: "Could not reach the server. Please check your connection and try again."
  };

  function setTopic(t) {
    t = (t || "").replace(/\s+/g, " ").trim().slice(0, 120) || defaultTopic;
    topicInput.value = t;
    var show = t !== defaultTopic;
    topicLine.hidden = !show;
    topicText.textContent = show ? t : "";
  }
  function say(msg, kind) {
    status.className = "form-status" + (kind ? " is-" + kind : "");
    status.textContent = msg;
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-topic]");
    if (!a) return;
    setTopic(a.getAttribute("data-topic"));
    var f = document.getElementById("f-name");
    setTimeout(function () { if (f) f.focus({ preventScroll: true }); }, 400);
  });
  try {
    var q = new URLSearchParams(location.search).get("topic");
    if (q) setTopic(q);
  } catch (err) {}

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.getAttribute("data-busy") === "1") return;
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = typeof v === "string" ? v : ""; });
    data.page = location.pathname;
    data.turnstile = data["cf-turnstile-response"] || "";
    delete data["cf-turnstile-response"];
    if (!data.name.trim() || !data.email.trim()) { say(MESSAGES.missing_fields, "error"); return; }
    if (!data.turnstile) { say("Please wait a moment for the spam check to finish, then press Send again.", "error"); return; }
    form.setAttribute("data-busy", "1");
    btn.disabled = true;
    say("Sending...", "");
    fetch("/api/lead", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(data)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { return { status: r.status, body: j }; });
    }).then(function (res) {
      if (res.body && res.body.ok) {
        form.reset();
        setTopic(defaultTopic);
        say("Thanks, I'll reply soon.", "ok");
        status.focus();
      } else {
        say(MESSAGES[res.body && res.body.error] || "Something went wrong. Please try again in a moment.", "error");
      }
    }).catch(function () {
      say(MESSAGES.network, "error");
    }).then(function () {
      form.removeAttribute("data-busy");
      btn.disabled = false;
      if (window.turnstile) { try { window.turnstile.reset(); } catch (err) {} }
    });
  });
})();
