/* Node check for the sign-in form example (signin.html + signin.js).
 *
 * Part 1 reads both files as text and asserts the claimed structure
 * and behaviour are present. Part 2 drives the form's real submit
 * flow with a minimal DOM stub, so the disabled-button and
 * inline-message behaviour is executed, not just read.
 *
 * Run from this folder: /usr/bin/node check_signin.js
 */

"use strict";

const fs = require("fs");
const path = require("path");
const { setupSigninForm } = require("./signin.js");

const html = fs.readFileSync(path.join(__dirname, "signin.html"), "utf-8");
const js = fs.readFileSync(path.join(__dirname, "signin.js"), "utf-8");

const CHECKS = [];

function check(name, ok) {
  CHECKS.push([name, !!ok]);
  console.log((ok ? "PASS" : "FAIL") + "  " + name);
}

// ---- Part 1: the files as text ----

function labelFor(id) {
  return new RegExp('<label[^>]*for="' + id + '"').test(html);
}
function inputWithId(id) {
  return new RegExp('<input[^>]*id="' + id + '"').test(html);
}

check("every input has a matching label",
  ["email", "password"].every(function (id) {
    return labelFor(id) && inputWithId(id);
  }));
check("error elements use role=alert",
  (html.match(/role="alert"/g) || []).length === 2);
check("a polite live region reports form status",
  html.includes('aria-live="polite"'));
check("the form loads signin.js",
  html.includes('<script src="signin.js">'));
check("the submit script never uses alert()",
  !js.includes("alert("));
check("the submit script disables the button during the request",
  js.includes("button.disabled = true"));
check("the submit script changes the button text during the request",
  js.includes('button.textContent = "Signing in'));
check("the submit script shows errors inline",
  js.includes('-error")'));

// ---- Part 2: drive the submit flow with a minimal DOM stub ----

function makeElement() {
  return {
    value: "",
    textContent: "",
    hidden: true,
    disabled: false,
    _listeners: {},
    addEventListener: function (type, fn) { this._listeners[type] = fn; },
  };
}

function makeDocument() {
  const elements = {
    "signin-form": makeElement(),
    email: makeElement(),
    password: makeElement(),
    "email-error": makeElement(),
    "password-error": makeElement(),
    "form-status": makeElement(),
    "submit-btn": makeElement(),
  };
  elements["submit-btn"].textContent = "Sign in";
  return {
    _elements: elements,
    getElementById: function (id) { return elements[id] || null; },
    addEventListener: function () {},
  };
}

function submit(doc) {
  doc.getElementById("signin-form")._listeners.submit({
    preventDefault: function () {},
  });
}

function flush() {
  return new Promise(function (resolve) { setTimeout(resolve, 0); });
}

async function runFlowChecks() {
  // Valid submit, request succeeds.
  let doc = makeDocument();
  let button = doc.getElementById("submit-btn");
  setupSigninForm(doc, function () { return Promise.resolve(); });
  doc.getElementById("email").value = "ada@example.com";
  doc.getElementById("password").value = "correct horse";
  submit(doc);
  check("valid submit disables the button and changes its text during the request",
    button.disabled === true && button.textContent.indexOf("Signing in") === 0);
  await flush();
  await flush();
  check("successful submit sets a status message and restores the button",
    doc.getElementById("form-status").textContent.indexOf("Signed in") === 0 &&
    button.disabled === false && button.textContent === "Sign in");

  // Invalid submit: empty fields, so nothing is sent.
  doc = makeDocument();
  button = doc.getElementById("submit-btn");
  let requested = false;
  setupSigninForm(doc, function () {
    requested = true;
    return Promise.resolve();
  });
  submit(doc);
  await flush();
  check("invalid submit shows an inline error and never sends the request",
    doc.getElementById("email-error").textContent.length > 0 &&
    doc.getElementById("email-error").hidden === false && requested === false);
  check("invalid submit leaves the button enabled",
    button.disabled === false && button.textContent === "Sign in");

  // Valid submit, request fails.
  doc = makeDocument();
  button = doc.getElementById("submit-btn");
  setupSigninForm(doc, function () {
    return Promise.reject(new Error("bad credentials"));
  });
  doc.getElementById("email").value = "ada@example.com";
  doc.getElementById("password").value = "wrong";
  submit(doc);
  check("failed submit disables the button during the request",
    button.disabled === true);
  await flush();
  await flush();
  check("failed submit shows an inline error and restores the button",
    doc.getElementById("password-error").textContent.length > 0 &&
    doc.getElementById("password-error").hidden === false &&
    button.disabled === false && button.textContent === "Sign in");
}

runFlowChecks().then(function () {
  const passed = CHECKS.filter(function (c) { return c[1]; }).length;
  console.log("checks passed: " + passed + "/" + CHECKS.length);
  if (passed !== CHECKS.length) process.exitCode = 1;
});
