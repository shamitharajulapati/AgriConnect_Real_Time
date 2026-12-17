## APPENDICES

### Appendix A: REPORT PLAGIARISM

Insert the official similarity result for the final AgriConnect report here, once the institution has generated and approved it. This placeholder is not presented as a completed check.

*Official plagiarism/similarity report to be inserted here.*

*Figure A.1: Space reserved for the genuine AgriConnect report similarity result.*

### Appendix B: PROJECT TEAM AND CLIENT PHOTOGRAPH

The photograph below shows the AgriConnect student team with the client, Paladugu Amarbabu, Society Bank President, Pedaparupudi, Gudivada. The image is supplied by the project team.

*Figure B.1: AgriConnect project team with the client.*

### Appendix C: CLIENT SATISFACTION REPORT

The Certificate of Satisfaction issued by the client for this EPICS project is reproduced below.

* **Certificate of Satisfaction**
  * **Student Names:** Rajulapati Shamitha (24EU04178), Veeramachineni Venkata Navya Sree (24EU04192), Dasari Sri Himaja (24EU04143)
  * **Project Title:** Agriconnect-Real time Market Intelligence & Direct Market Access System for Farmers
  * **Period:** 16/06/2026 to 12/11/2026
  * **Authorized Signatory:** Paladugu Amarbabu, Society Bank President, Pedaparupudi, Gudivada.

*Figure C.1: Certificate of Satisfaction issued by the client for the AgriConnect EPICS project.*

### Appendix D: USER GUIDE AND DEMONSTRATION WORKFLOW

#### D.1 Purpose of This Guide

This appendix gives a repeatable guide for exploring the implemented prototype. Menu names can differ slightly between builds, and the exact data shown depends on the configured Supabase project and the records available at demonstration time. The guide keeps screen operation separate from whether the backend is correctly configured. A tester should record the build, platform, account role, network condition, and observed result while following these steps.

#### D.2 Prepare the Demonstration Environment

Before the walkthrough, confirm that the Flutter project builds, the selected backend endpoints are reachable, the Supabase URL and public client key are configured for the target environment, and the required database policies are installed. The Flask service must be running at a URL reachable from the emulator or test phone. If demonstrating market synchronization, the server-side data.gov.in key and Supabase write credential must be configured outside the mobile build. Confirm that the Android emulator has network access and that the display viewport is phone-sized. For web sign-in, confirm the web OAuth client and redirect address; for Android sign-in, confirm the package identifier and signing certificate fingerprint for the build under test. Use a dedicated demonstration account and non-sensitive records. Do not place service-role credentials, API secrets, or private user data on screen. If the available database holds only a small snapshot, describe the displayed values as stored observations and leave their observation dates unchanged. Demonstrate a chart as a dated trend only when the underlying rows provide more than one meaningful observation date.

#### D.3 Dashboard Walkthrough

Open the application and complete the configured sign-in flow. Once the session is established, inspect the dashboard shortcuts and use one to open the market module. Confirm that the selected language and profile preferences appear as expected. Return to the dashboard using the persistent navigation control. The dashboard is an entry and summary surface; it is not an independent source of prices. If a summary card conflicts with the detailed module, record the selected filters and compare the returned database rows.

#### D.4 Market Price Walkthrough

Open Market Prices. Select a commodity such as Rice, Cotton, or Maize, then choose a state or district when the control is available. Review each card's commodity, market/APMC, geography, modal value, minimum, maximum, and unit. Compare a displayed card with its source row in Supabase. If the screen displays source date information, treat it as the provider's observation date, not the time the screen was opened. Change one filter at a time to confirm which selection caused the result set to change. Return to All and check that the screen restores the broader query. When the selection produces no record, note the filter combination and expected empty state rather than reading it as a price of zero.

#### D.5 Price Estimate Walkthrough

Open AI Price Prediction, select a commodity and horizon, and request the estimate. Record the selected filters and response status. The active service groups recent modal-price observations by date and projects a capped linear trend when more than one date exists. With only one date, a flat reference estimate is possible; it is not evidence of a learned future trend. Compare output values with a manual calculation or a fixed-input service test. Check whether the confidence badge and interval are described as heuristic. Do not compare the chart with a future observation until that observation is later available and held out from the calculation.

#### D.6 Crop Recommendation Walkthrough

Open Crop Recommendation and enter the farm location and the available soil, season, rainfall, and temperature selections. Request the ranking. Confirm that the displayed crops and scores update after changing one input. Open the explanation, if available, and check which factors contribute. A 100 percent match means the configured conditions all matched the rule profile; it does not mean that crop success is certain. Ask the participant whether they understand this distinction. Treat the screen as preliminary screening rather than a field prescription.

#### D.7 Profit Advisor Walkthrough

Select a supported crop and inspect the current reference price, projected price, and recommendation. Check the forecast endpoint response and the threshold rules behind the advice. Explain that the displayed percentage represents a projected price change and subtracts no farm, storage, transport, or market costs. A real selling decision also depends on an actual offer and the farmer's circumstances. Record any mismatch between the selected crop, price reference, and forecast result.

#### D.8 Activity, Analytics, Alerts, and Communication

Open the activity or demand screen and inspect its commodity selector and regional distribution. Treat counts as market-record coverage or activity unless a verified buyer-order dataset is integrated. In analytics, note the filter and denominator behind each chart. In alerts, create or inspect an alert, change the threshold, and test the boundary with a known price record. Confirm whether alerts are merely evaluated in the app or actually delivered through a configured notification service. For listing and chat, verify that the intended participant can access the conversation and that an unrelated account cannot. Do not describe a listing as verified unless the corresponding verification process exists.

#### D.9 Demonstration Record

| Field | Record during each demo |
| :--- | :--- |
| Date and build | Build/version, commit or package version, date of walkthrough. |
| Platform | Phone model or emulator/browser and operating-system version. |
| Backend environment | Test or production Supabase project; API service endpoint label, never secret values. |
| Account role | Farmer, buyer, or evaluator test role; use anonymized account reference. |
| Network | Wi-Fi/mobile/offline condition and any observed latency. |
| Data context | Commodity, region, source observation date range and record count. |
| Result | Task completed, error, confusing wording, and evidence reference. |

*Table D.1: Demonstration record template.*

### Appendix E: DATA DICTIONARY AND SERVICE CONTRACTS

#### E.1 External Market Record

The Agmarknet resource is the external input, and its provider fields are mapped into an internal market observation. Check the exact database schema against the current Supabase migration before submission; the table below describes the logical fields the app uses and the validation expected at the boundary.

| Logical field | Meaning | Validation or display rule |
| :--- | :--- | :--- |
| Record key | Stable identity of observation | Deterministic for the selected source granularity; repeated sync must be idempotent. |
| Commodity | Crop/product name | Map known aliases consistently; do not merge distinct products accidentally. |
| Market/APMC | Market name | Preserve provider spelling or store normalized and source labels separately. |
| State and district | Administrative location | Normalize whitespace and support filters using a consistent vocabulary. |
| Observation date | Date reported by the source | Parse explicitly; do not replace with import or refresh timestamp. |
| Minimum price | Low end of reported range | Numeric and displayed in a consistent currency/unit. |
| Modal price | Most frequently reported price | Used as the central price input in current estimate aggregation. |
| Maximum price | High end of reported range | Numeric and displayed in the same unit as min/modal. |
| Unit | Quantity basis, commonly quintal | Must accompany all price comparisons. |
| Source metadata | Provider and resource context | Retain enough provenance to identify where a record came from. |

*Table E.1: Logical market-record data dictionary.*

#### E.2 Application Tables and Their Roles

The application uses relational tables for separate responsibilities. A table's presence does not mean the app holds a separate external dataset for it. Column names and nullability may change; the migration files in the repository and the current Supabase schema are authoritative for exact physical names.

| Table or entity | Purpose | Important integrity/access considerations |
| :--- | :--- | :--- |
| market_prices | Imported market observations | Stable key, commodity/location/date, numeric price fields and source provenance. |
| farmers | Farmer account/profile information | Link to authenticated user; restrict private reads and updates to owner. |
| alerts | User-defined crop/price thresholds | Store owner, commodity, threshold, active/trigger state and evaluation identity. |
| buyer_listings | Offer or produce listing | Owner, crop, quantity/unit, location, asking terms and status; do not imply verification. |
| chat_rooms | Conversation membership/context | Restrict room access to members; define participant relationships. |
| messages | Individual chat messages | Associate with room and sender; enforce membership and timestamp ordering. |
| price_predictions | Prediction request/output records | Store selection, horizon, result metadata and generation time if persistence is enabled. |

*Table E.2: AgriConnect application entities and safeguards.*

#### E.3 Service Boundaries and Payload Expectations

The Flutter client communicates with Supabase for authenticated data access and with the calculation service for estimate or recommendation requests. The Node/Express service communicates with the external data provider and writes validated records to Supabase. A service contract should define request fields, required and optional values, response shape, units, timeouts, and error codes. The exact endpoint paths and JSON fields must be verified against the running backend before they are copied into a deployment guide; this report does not invent paths or secrets.

A price-estimate request logically needs a commodity, optional geography, and a horizon. A successful response should provide a reference price, ordered projected points, range values where calculated, and source and history metadata. An invalid request should return a client error; a missing data series should return an explicit no-data condition; an unavailable database or provider should return a service failure. Crop ranking needs the user's selected profile inputs and returns ordered crop profiles with score and explanatory fields. Profit Advisor consumes a valid reference price and estimate series, then returns the configured advice and percentage change. Each caller should validate data types before rendering and tell a network error apart from an empty result.

#### E.4 Field Ownership and Provenance

Provider-owned fields should be treated as source observations. Application-generated fields such as import time, prediction creation time, alert state, or message creation time describe application events. These time concepts should never be collapsed into a single generic "date". A robust schema can keep both the source observation date and the ingestion timestamp, plus update metadata where necessary. The UI can then show a freshness context without rewriting historical source data. Data provenance matters for troubleshooting duplicate records, stale results, and apparent shifts between refreshes.

### Appendix F: TECHNOLOGY CONFIGURATION AND OPERATIONS

#### F.1 Flutter and Dart Client

Flutter is the cross-platform UI framework used to compose the mobile screens from widgets. Dart is the language for feature logic, data models, and service integration. The widget tree represents controls and cards; feature services translate API and database responses; routing connects screens; Riverpod coordinates state and injected dependencies. This separation helps the team test filtering and response mapping independently from drawing. On a laptop, an Android emulator presents the phone-first interface, while the same code can have a web build where supported plugins and OAuth settings are compatible.

The mobile app should contain only public client configuration, such as the Supabase project URL and the anon/public key intended for policy-protected client usage. It must not include the Supabase service-role key, Agmarknet API key, or server secret. Network calls need a base URL appropriate to the selected environment; emulator localhost is not necessarily the host machine's localhost. Platform plugins should be tested on the specific build target because availability differs across Android, browser, and desktop.

#### F.2 Supabase Auth and PostgreSQL

Supabase Auth creates and refreshes user sessions. The PostgreSQL database stores typed market and application records. Row-level security policies decide whether a session can select, insert, update, or delete each row. The public client key identifies the project but does not by itself protect data. Policies should derive ownership from the authenticated user and restrict chat access by room membership. Database indexes should support common filters such as commodity, state, district, and observation date. Constraints can prevent invalid prices and duplicate logical observations when they are aligned to source semantics.

Schema updates should be tracked as migrations or reviewed SQL changes. Before changing policies, test with at least two accounts: the owner and a non-owner. Check anonymous access, signed-in access, and privileged server writes separately. Backups and retention settings are operational decisions for a deployed service. Supabase Realtime should only be described as active for tables and screens that explicitly subscribe and have the necessary publication and policies configured.

#### F.3 Node.js and Express Market Synchronization

Node.js executes JavaScript server-side, and Express maps HTTP routes to middleware and handlers. In AgriConnect, the server-side path can request Agmarknet records, validate the provider response, map fields, and batch upserts into Supabase. Server-side placement keeps the external API key and privileged write credential out of the mobile package. A reliable sync job should support pagination, limited request sizes, timeouts, retry with backoff, provider rate limits, and structured run summaries. The project should record received, accepted, rejected, inserted, updated, and failed counts.

The sync should be repeatable: importing the same provider record twice should update or retain the same logical row instead of creating duplicates. Validation should handle changing provider field formats, missing values, date parsing, decimal price values, and API error envelopes. Logs must omit secrets and personal data. A successful provider response is not the same as a successful database write; monitor both stages.

#### F.4 Python and Flask Calculation Service

Python provides the numerical and data-processing environment for the estimate and advisory functions. Flask exposes HTTP routes to the client or other services. The active price calculation reads stored Supabase rows, groups modal price observations by date, fits a first-degree trend when sufficient dates exist, caps the proportional slope, projects the requested horizon, and creates a heuristic range. Crop ranking applies configured weighted rules. Profit Advisor applies threshold logic to price changes. These operations are ordinary deterministic calculations; their presence does not imply a trained online machine-learning model.

The repository's offline ARIMA training script is a separate experiment. It creates or processes training inputs and produces saved artifacts, but the active runtime price endpoint does not load those artifacts. Keeping the distinction explicit avoids claiming that the app forecasts using ARIMA when its runtime path uses a capped linear trend. A later model deployment should define versioning, training-data provenance, inference validation, model rollback, and monitoring of forecast errors.

#### F.5 Python Numeric Tools, HTTP, and Charts

Numeric libraries can support regression and metric calculations in Python. HTTP libraries connect the Flutter client and backend services. Chart packages turn ordered values into visual comparisons. These tools are implementation aids; they do not guarantee correctness. The application should use a consistent currency and unit, sort points by date or horizon, handle nulls, and avoid drawing a time trend from a single dated observation. Labels and legends should reflect the calculation actually performed.

#### F.6 OAuth Configuration for Google Sign-In

Google sign-in works only when several settings agree. The Android OAuth client must match the app's package name and the SHA-1 certificate fingerprint for the build that is installed. Debug and release signing certificates are different, and each required client must be registered. A web OAuth client is needed for browser-based sign-in, and its allowed origins and redirect URI must match the app's actual callback. The Google provider must be enabled in Supabase Auth with the correct client configuration. Supabase's callback URI must be allowed in the provider settings, and the app must return from that redirect into the correct route. Testing should be repeated on Android and web independently. Never paste a client secret into Flutter source or a public repository.

#### F.7 Environment Configuration Checklist

1. Select the intended Supabase project and verify its URL and public client key.
2. Apply the expected schema and row-level security policies; inspect them in the target project.
3. Store provider API keys and database service credentials only in the protected server environment.
4. Configure the Flask service URL that is reachable from the phone or emulator.
5. Configure data.gov.in resource access and confirm the endpoint's current response format.
6. Configure Google OAuth clients for Android signing identity and the web redirect flow separately.
7. Verify CORS and allowed origins for web, and HTTPS for hosted callbacks.
8. Run a controlled market sync and inspect row counts, source dates, and errors.
9. Run one successful and one deliberate failure scenario on each platform.
10. Record configuration versions and deployment date without recording secret values.
