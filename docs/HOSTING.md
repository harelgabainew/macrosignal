# Repository and OpenAI Sites hosting

The research repository is **https://github.com/harelgabainew/macrosignal**, confirmed public at the user's request on 9 December 2026. The `master` branch retains the original pre-test commit and subsequent validated implementation. The README includes the extra export/build steps needed after a Git clone; the submission ZIP already includes those generated files.

The website is published at **https://macrosignal.harel-gabai-7431.chatgpt.site** through OpenAI Sites, project `appgprj_6b1995fc82108191bdff5305733344e8`. The native deployment reported **succeeded** on 9 December 2026. Its audience is owner-only; sign in with the owning ChatGPT account. The exact version, deployment ID and source commit are recorded in `docs/site_deployment.json`.

The browser handoff could not open a tab because the browser access host was unavailable. Deployment is confirmed by the native Sites result; a fresh hosted browser session was not visually inspected. The unchanged application had already passed its desktop/mobile browser acceptance tests locally.

The dedicated hosting checkout is the sibling `macrosignal-site` directory. It contains the same React/TypeScript source, locked npm dependencies, static research evidence and validated production build. It has a separate Sites source repository; the main GitHub repository remains the complete scientific project. The host does not run Python models or call FRED at request time.

The tracked hosting manifest is:

```json
{
  "project_id": "appgprj_6b1995fc82108191bdff5305733344e8",
  "static": {"directory": "dist"}
}
```

To update the hosted application, use the Sites plugin's current instructions: open the existing Site and renew its repository credential, update the hosting checkout, build changed inputs, then use the Sites source helper to commit/push and package the exact build. Pass its verified commit and archive to the native private save-and-deploy operation. Preserve the Site ID and audience. Credentials are short-lived and must remain in session memory, supplied to the helper through hidden stdin; never put them in source files or Git configuration.

Publishing does not change the frozen scientific run. The Phase II application adds discoveries, metric and benchmark controls, a signal network and maturity-aware evidence to the same saved forecasts. The revised report and presentation describe those verified findings. The signed-in hosted version is supplementary to the independent account-free submission.
