# Repository and OpenAI Sites hosting

The owner-only Site now serves the final-refinement frontend matching research commit `f5ba6ea48da1aa98a347d45f612c78cba554af2e`. Publication succeeded on 10 December 2026 (Asia/Jerusalem); the exact hosting build passed all 17 browser tests, and all 6,426 encoded factor-file hashes were reverified. Current deployment identifiers are in `site_deployment.json`. The v2.1.0 submission archive remains unchanged; its readiness text records the hosting state at that earlier submission snapshot. Use that archive for an account-free demonstration.

The research repository is **https://github.com/harelgabainew/macrosignal**, confirmed public at the user's request on 9 December 2026. The `master` branch retains the original pre-test commit and subsequent validated implementation. The README includes the extra export/build steps needed after a Git clone; the submission ZIP already includes those generated files.

The website is published at **https://macrosignal.harel-gabai-7431.chatgpt.site** through OpenAI Sites, project `appgprj_6b1995fc82108191bdff5305733344e8`. The native deployment reported **succeeded** on 9 December 2026. Its audience is owner-only; sign in with the owning ChatGPT account. The exact version, deployment ID and source commit are recorded in `docs/site_deployment.json`.

The browser handoff could not open a tab because the browser access host was unavailable. Deployment is confirmed by the native Sites result; a fresh hosted browser session was not visually inspected. The unchanged application had already passed its desktop/mobile browser acceptance tests locally.

The dedicated hosting checkout is the sibling `macrosignal-site` directory. It contains the same React/TypeScript source, locked npm dependencies, static research evidence and validated production build. It has a separate Sites source repository; the main GitHub repository remains the complete scientific project. The host does not run Python models or call FRED at request time.

The expanded hosting archive limit requires a lossless transport encoding for factor histories. After building, run `python scripts/compact_site_factors.py --source public/data/factors --target dist/data/factors --receipt hosting_encoding.json` in the hosting checkout. Repeated `{month, score}` keys become array positions. All dates, values, metadata and weights are retained exactly; 6,426 files and 3,483,447 history rows were round-trip verified. The app accepts both formats. The offline submission retains the original JSON objects. See `phase2_hosted_encoding_validation.json`; no rounding, refitting or sampling is involved.

The tracked hosting manifest is:

```json
{
  "project_id": "appgprj_6b1995fc82108191bdff5305733344e8",
  "static": {"directory": "dist"}
}
```

To update the hosted application, use the Sites plugin's current instructions: open the existing Site and renew its repository credential, update the hosting checkout, build changed inputs, then use the Sites source helper to commit/push and package the exact build. Pass its verified commit and archive to the native private save-and-deploy operation. Preserve the Site ID and audience. Credentials are short-lived and must remain in session memory, supplied to the helper through hidden stdin; never put them in source files or Git configuration.

Publishing does not change the frozen scientific run. The Phase II application adds discoveries, metric and benchmark controls, a signal network and maturity-aware evidence to the same saved forecasts. The revised report and presentation describe those verified findings. The signed-in hosted version is supplementary to the independent account-free submission.
