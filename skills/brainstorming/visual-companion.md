# Visual companion

Use a preview only when helpful. Choose a path according to actual host capabilities, not the operating system name or assumed tool support.

## Primary path — host-native

Use a supported, authorized host-native visual preview first. Verify that the actual host provides the capability and that the content, access boundary and data handling are appropriate for the task. Use synthetic or authorized non-sensitive content. Do not launch a local server or publish project data externally for this path. If opening a separate view, offer a real supported control in the developer's language and require deliberate developer action. Do not invent a button or claim a rendering or interaction succeeded without evidence.

## Default fallback — text

If the host-native path is unavailable, unsuitable or unverified, provide a meaningful text comparison of the layouts, components, interactions and tradeoffs. Do not treat missing visual tools as a blocker for design discussion. Do not automatically start the local companion, install software, expose ports or require the developer to change environment. State any material visualization limitation. Ask for a local preview only if it would add material value and the developer has not already made that choice.

## Optional secondary path — local companion

The local companion is for reviewed static design HTML, not arbitrary untrusted pages or a JavaScript application runtime. Use it only if explicitly authorized by the developer and all the following gates are verified for the applicable environment and exact candidate:

- Node and POSIX private-file support, an authorized canonical private directory (0700), and a single reviewed preview.html (0600). Project-local or temporary locations are allowed. Windows without verified equivalent support, shared or unknown filesystem ownership and unsupported runtimes do not qualify. Never weaken the server guards or require a platform change.
- Passing targeted runtime and input-policy regression tests, real browser rendering and negative isolation tests, including no unauthorized navigation or outbound requests, in an authorized environment. Do not bypass browser policy.
- Verified authorized session access, protection of the local URL and a reachable loopback origin without external exposure. OS UID and a bearer URL alone do not establish conversation identity or isolation from other same-UID agents. If the host cannot establish the required access boundary, do not use the local companion.
- Verified host opening mechanism: a real host-native conversation button labelled in the developer's language, or, if unsupported, one authorized clickable local URL. Opening requires deliberate developer action; do not claim an untested mechanism works.

If any gate is unknown, blocked or unsupported, do not launch or expose the local companion for design use; use the primary path or default text fallback instead. Isolated synthetic acceptance testing is separate from design use and requires an authorized environment. The current local companion's browser, session access and opening-mechanism acceptance remain pending; it is disabled for design use until these gates are verified. A passing fallback does not certify the local companion.

## Local content and lifecycle (only after the gates)

Do not include external URLs, navigation, remote fonts or assets, secrets or unrelated data. Embed needed images as base64 PNG, JPEG, GIF or WebP data URIs. The server enforces a deliberately restricted static HTML grammar: use balanced explicit tags, quoted attribute values, plain text or character references, inline CSS, and supported native controls. Represent links without href or target; no forms, scripts, event handlers, navigation metadata, SVG/MathML markup, HTML comments or unsupported syntax. Refused content returns 400; correct the static design rather than bypassing the guard. The frame provides the bundled local avatar; put design-specific CSS in the preview itself. Native HTML controls can be used locally; report choices in conversation.

Run scripts/start-server.sh --directory ABSOLUTE_CANONICAL_DIRECTORY in a foreground terminal only after the gates and authorization. Treat the returned URL as a session secret; do not publish or send it to unrelated parties. No automatic browser launch, tracking, data export or project writes. Reload the page to view an updated preview. CSP and sandbox are defense in depth, not a sanitizer; do not render unreviewed HTML. Stop using the verified foreground terminal or host process handle, not a PID read from disk. A 30-minute timer bounds the session. Preserve files and evidence; cleanup is separately authorized.

This redesign removes automatic click forwarding, WebSocket live reload and arbitrary script execution. Interactive application testing requires an authorized suitable environment.
