/* Fake sign-up request. Fails when the email contains "fail". */

function fakeSignUp(email, password) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (email.includes("fail")) {
        reject(new Error("Something went wrong. Please try again."));
      } else {
        resolve({ ok: true });
      }
    }, 500);
  });
}

document.getElementById("signup-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  try {
    await fakeSignUp(email, password);
  } catch (error) {
    alert(error.message);
  }
});
