/* Submit behaviour for the sign-in form in signin.html.
 *
 * Works in a browser (loaded with <script src="signin.js">) and in
 * Node, where check_signin.js loads it with a small DOM stub.
 * Errors and status are shown inline, never in a pop-up dialog.
 */

(function (root) {
  "use strict";

  function showError(doc, field, message) {
    var errorEl = doc.getElementById(field + "-error");
    if (!errorEl) return;
    errorEl.textContent = message;
    errorEl.hidden = false;
  }

  function clearErrors(doc) {
    ["email", "password"].forEach(function (field) {
      var errorEl = doc.getElementById(field + "-error");
      if (errorEl) {
        errorEl.textContent = "";
        errorEl.hidden = true;
      }
    });
  }

  function setStatus(doc, message) {
    var statusEl = doc.getElementById("form-status");
    if (statusEl) statusEl.textContent = message;
  }

  function validate(doc) {
    var email = doc.getElementById("email");
    var password = doc.getElementById("password");
    var problems = [];
    if (!email || !email.value || email.value.indexOf("@") === -1) {
      problems.push(["email", "Enter a valid email address."]);
    }
    if (!password || !password.value) {
      problems.push(["password", "Enter your password."]);
    }
    return problems;
  }

  // Wire the form up. `request` sends the credentials; in the
  // browser it defaults to a fetch() POST. It must return a promise
  // that resolves on success and rejects on failure.
  function setupSigninForm(doc, request) {
    var form = doc.getElementById("signin-form");
    var button = doc.getElementById("submit-btn");
    var send = request || function (email, password) {
      return fetch("/signin", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email, password: password })
      }).then(function (response) {
        if (!response.ok) throw new Error("Sign-in failed.");
      });
    };

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      clearErrors(doc);
      setStatus(doc, "");
      var problems = validate(doc);
      if (problems.length > 0) {
        problems.forEach(function (problem) {
          showError(doc, problem[0], problem[1]);
        });
        setStatus(doc, "Check the errors above and try again.");
        return;
      }
      button.disabled = true;
      button.textContent = "Signing in\u2026";
      setStatus(doc, "Signing in\u2026");
      var email = doc.getElementById("email").value;
      var password = doc.getElementById("password").value;
      send(email, password).then(function () {
        setStatus(doc, "Signed in. Welcome back.");
        button.disabled = false;
        button.textContent = "Sign in";
      }).catch(function () {
        showError(doc, "password",
          "That email and password did not match. Try again.");
        setStatus(doc, "Sign-in failed. Check the errors above and try again.");
        button.disabled = false;
        button.textContent = "Sign in";
      });
    });

    return form;
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { setupSigninForm: setupSigninForm };
  } else if (typeof document !== "undefined") {
    document.addEventListener("DOMContentLoaded", function () {
      setupSigninForm(document);
    });
  }
})(typeof globalThis !== "undefined" ? globalThis : this);
