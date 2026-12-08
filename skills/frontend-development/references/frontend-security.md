# Frontend security

The full frontend security rules behind Step 8 of the frontend-development skill.

- Never trust the client. Anything the browser sends can be changed
  by the caller, so the server must validate and authorise every
  request.
- Escape user content when it is rendered. Do not insert untrusted
  text as HTML. If the framework escapes by default, do not switch
  escaping off without a reason you can state.
- Do not put secrets, API keys, or passwords in frontend code, in
  bundled files, or in the page. Anything shipped to the browser is
  public.
- Links to other sites open with `rel="noopener"` when they use
  `target="_blank"`.
- Forms that change data use the method the server expects (usually
  POST), and respect whatever CSRF protection the project uses.
- For a deeper check, use
  [the security-audit skill](../../security-audit/SKILL.md).
