# Useful references for your AI builder

Primary sources reviewed September 4, 2026. These are evidence for the guide's principles, not endorsements of a paid CRM or instructions to copy its default pipeline. Product documentation can change; verify your actual runtime before implementation.

## Sales process

1. [Pipedrive: What is a sales pipeline and how do you build one?](https://www.pipedrive.com/en/blog/sales-pipeline-fundamental-stages), by Spencer Smith, Team Lead US, Sales; page dated July 24, 2026. Supports explicit stage definitions, ownership and next actions, and adapting the process to the business. Applied as a short stage-design interview, not a universal vendor stage list. The article contains broad CRM and forecasting claims that this small local build does not rely on.
2. [Salesforce: Sales pipeline management](https://www.salesforce.com/sales/pipeline/management/). Supports mapping the real sales process and defining measurable exit criteria; cycle length depends on context. Applied as evidence-based transitions and review periods you define. No numerical conversion, coverage or response-time benchmarks were adopted.
3. [HubSpot: Set up and manage object pipelines](https://knowledge.hubspot.com/object-settings/set-up-and-customize-pipelines), page updated August 12, 2026. Documents conditional stage properties and distinguishes genuinely different processes from teams/products using the same stages. Applied as progressive required fields and one pipeline for today's chosen process. The guide does not depend on a HubSpot account, subscription or feature entitlement.
4. [Pipedrive: The Rotting feature](https://support.pipedrive.com/en/article/the-rotting-feature), by Breandan Flood; page updated September 3, 2026. Documents an inactivity timer based on updates and notes that future activity dates are treated separately. Our design deliberately distinguishes stage age, meaningful interaction age and action deadlines rather than copying the vendor's timer.

## Local data and safety

5. [MDN: Window.localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage), page modified July 28, 2026. Documents per-origin storage, private-session clearing and undefined behaviour for direct file URLs. This supports rejecting browser storage as the only business-data copy. A durable local store is our design choice, not a claim that browser storage never persists.
6. [SQLite: Online Backup API](https://sqlite.org/backup.html). Describes consistent backup snapshots and supported backup techniques. Applied if SQLite is chosen: use a supported backup method and test restoration instead of assuming a copied active file is sufficient.
7. [OWASP: CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection). Documents spreadsheet formula execution risks, application-dependent mitigation and save/reopen caveats. Applied as tested spreadsheet-view exports plus a separate full-fidelity structured backup; no claim of universal CSV sanitization.
8. [OWASP: Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html). Documents origin verification and protections for state-changing requests. Applied as explicit write-request safeguards when the tracker uses a local web server; a loopback listener alone is not treated as sufficient protection.

Adapt the suggested stages and review periods to your business. The sample data is fictional. No CRM account or paid service is required for your local tracker.
