import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from rewrite_common import apply_pairs

pairs = [
("The project follows an iterative EPICS workflow: identify user needs, define scope, design screens and service boundaries, implement modules, demonstrate on emulator, and refine integration issues. Review findings can send a feature back to implementation or design. The process is iterative rather than a claim that the system has completed production validation. The workflow begins with the community problem and converts it into requirements that can be inspected. The team then develops a small vertical slice: a user selects a feature, the application obtains or calculates its data, and the result is rendered with an appropriate empty or error state. The team reviews the slice on the target screen size, corrects navigation or data mapping, and repeats. Source control keeps the code and deployment configuration changes reviewable. A build that launches is only one checkpoint; a complete release also requires integration tests, platform configuration, data provenance review, privacy safeguards, and guide approval. The lifecycle is iterative because the data provider and mobile services impose constraints that are not fully known at the mock-up stage. For example, the interface may display a date range selector, but a requested period cannot be represented as observed daily history unless the database contains records for those dates. In this case the requirement must be refined, the interface must avoid implying unsupported coverage, and the data pipeline must be improved before a trend is presented. This feedback loop prevents the report from treating an intended feature as a verified capability.",
 "AgriConnect follows an iterative EPICS workflow: identify user needs, define scope, design screens and service boundaries, implement modules, demonstrate on emulator, and refine integration issues. A review finding can send a feature back to implementation or design. The process repeats; it is not a claim that the system has passed production validation. We start from the community problem and convert it into requirements that can be inspected. Then we build a small vertical slice: a user selects a feature, the application obtains or calculates its data, and the result is rendered with an empty or error state where needed. We review the slice at the target screen size, fix navigation or data mapping, and repeat. Source control keeps the code and deployment configuration changes reviewable. A build that launches is one checkpoint only. A complete release also needs integration tests, platform configuration, data provenance review, privacy safeguards, and guide approval. The lifecycle stays iterative because the data provider and the mobile services impose constraints we cannot fully know at the mock-up stage. The interface may show a date range selector, for instance, but a requested period cannot be presented as observed daily history unless the database holds records for those dates. When that happens we refine the requirement, keep the interface from implying coverage it does not have, and improve the data pipeline before showing a trend. The feedback loop stops the report from treating an intended feature as a verified capability."),

("Browse and filter market prices",
 "Browse market prices with commodity and location filters"),

("Request price estimate",
 "Request a price estimate"),

("Review crop suitability ranking",
 "Review the crop suitability ranking"),

("Review sell/hold advice",
 "Review sell or hold advice"),

("Use alerts, analytics, listings, or chat",
 "Open alerts, analytics, listings, or chat"),

("Farmer selects commodity and location in the Flutter app.",
 "The farmer picks a commodity and a location in the Flutter app."),

("App applies the selected filters and requests authorized market rows.",
 "The app applies those filters and requests the authorized market rows."),

("Supabase/PostgreSQL returns matching rows allowed by access policies.",
 "Supabase/PostgreSQL returns the matching rows the access policies allow."),

("App maps fields and displays market cards or an empty/error state.",
 "The app maps fields and displays market cards, or an empty or error state."),

("The Flutter client communicates with Supabase for authentication and stored data and with the Flask API for forecast and advisory calculations. The optional ingestion endpoint calls data.gov.in and writes to Supabase using server-side credentials. API keys and service-role credentials must remain server-side; they must not be embedded in the mobile app.",
 "The Flutter client talks to Supabase for authentication and stored data, and to the Flask API for forecast and advisory calculations. The optional ingestion endpoint calls data.gov.in and writes to Supabase with server-side credentials. API keys and service-role credentials have to stay server-side; they must not be embedded in the mobile app."),

("The application has a presentation layer, a state/data-access layer, a backend-storage boundary, and calculation services. Presentation widgets should not construct privileged database queries or embed third-party secrets. State providers coordinate loading and results for a screen and expose an error separately from data. Service classes translate between database or HTTP response fields and Dart model objects. The database stores observations and application records. Flask endpoints perform calculation-oriented work; Node/Express routes provide market synchronization and supporting API functions where enabled. The design should make each boundary testable without requiring every external service to be available at once.",
 "The application has a presentation layer, a state and data-access layer, a backend-storage boundary, and calculation services. Presentation widgets must not construct privileged database queries or embed third-party secrets. State providers coordinate loading and results for a screen, and they expose an error separately from data. Service classes translate between database or HTTP response fields and Dart model objects. The database stores observations and application records. Flask endpoints do the calculation-oriented work; Node/Express routes provide market synchronization and supporting API functions where enabled. Each boundary should be testable on its own, without every external service being available at once."),

("The mobile application is a user-controlled client, so any value shipped in it can be inspected. The Supabase anonymous client key is intended to work with row-level security and is not a substitute for table policies. Service-role credentials bypass normal user restrictions and must be kept in server secrets. Requests between services should validate inputs, apply timeouts, handle non-success HTTP responses, and avoid logging tokens or private message bodies. The Agmarknet sync endpoint is a privileged path because it writes records; its access control and input validation should be reviewed before public deployment. These boundaries guide both implementation review and testing.",
 "The mobile application is a user-controlled client, so any value shipped inside it can be inspected. The Supabase anonymous client key is meant to work with row-level security; it is not a substitute for table policies. Service-role credentials bypass normal user restrictions and must be kept in server secrets. Requests between services should validate inputs, apply timeouts, handle non-success HTTP responses, and avoid logging tokens or private message bodies. The Agmarknet sync endpoint is a privileged path because it writes records, so its access control and input validation need review before public deployment. These boundaries guide both implementation review and testing."),

("The market-price record is the central entity. It associates a commodity with a market and geographic area, stores price-range values and units, and retains its source date and provenance. User-related records support farmer profiles and preferences. Alert records associate a user with a commodity and threshold; listing records describe an offer; chat-room and message records support conversations; prediction records can retain a requested commodity, horizon, generated values, and creation time. Keys identify rows, while timestamps and ownership relationships support ordering and access control.",
 "The market-price record is the central entity. It links a commodity to a market and a geographic area, stores price-range values and units, and keeps its source date and provenance. User-related records hold farmer profiles and preferences. Alert records link a user to a commodity and a threshold. Listing records describe an offer, chat-room and message records carry conversations, and prediction records can keep a requested commodity, horizon, generated values, and creation time. Keys identify rows; timestamps and ownership relationships support ordering and access control."),
]

apply_pairs(pairs, "ch07")
