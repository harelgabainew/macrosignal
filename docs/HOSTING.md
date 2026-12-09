# Repository and OpenAI Sites hosting

The research repository is **https://github.com/harelgabainew/macrosignal**, created as a private repository on 9 December 2026. The `master` branch retains the original pre-test commit and subsequent validated implementation. The README includes the extra export/build steps needed after a Git clone; the submission ZIP already includes those generated files.

The website uses OpenAI's Sites publishing workflow. It is registered as `MacroSignal`, project `appgprj_6b1995fc82108191bdff5305733344e8`. Its audience is owner-only by default. The first publication receipt is recorded in `docs/site_deployment.json` once the native deployment succeeds.

The dedicated hosting checkout is the sibling `macrosignal-site` directory. It contains the same React/TypeScript source, locked npm dependencies, static research evidence and validated production build. It has a separate Sites source repository; the main GitHub repository remains the complete scientific project. The host does not run Python models or call FRED at request time.

The tracked hosting manifest is:

```json
{
  "project_id": "appgprj_6b1995fc82108191bdff5305733344e8",
  "static": {"directory": "dist"}
}
```

To update the hosted application, use the Sites plugin's current instructions: open the existing Site and renew its repository credential, update the hosting checkout, build changed inputs, then use the Sites source helper to commit/push and package the exact build. Pass its verified commit and archive to the native private save-and-deploy operation. Preserve the Site ID and audience. Credentials are short-lived and must remain in session memory, supplied to the helper through hidden stdin; never put them in source files or Git configuration.

Publishing does not change the frozen scientific run. The original local report, presentation, metrics and forecasts remain the same. The signed-in hosted version and the independent offline demonstration use the same evidence bundle.
