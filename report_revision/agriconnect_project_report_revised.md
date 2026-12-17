# AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers

EPICS report submitted in partial fulfilment of the requirements for the Award of the Degree of  
**BACHELOR OF TECHNOLOGY**  
In  
**COMPUTER SCIENCE AND ENGINEERING**  

by  
* **Rajulapati Shamitha** (24EU04178)
* **Veeramachineni Venkata Navya Sree** (24EU04192)
* **Dasari Sri Himaja** (24EU04143)

**Under the Guidance of**  
**Dr. Ghousia Anjum Shaik**  
Assistant Professor, Department of Computer Science and Engineering  

**DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING**  
**VELAGAPUDI RAMAKRISHNA SIDDHARTHA SCHOOL OF ENGINEERING**  
**SIDDHARTHA ACADEMY OF HIGHER EDUCATION**  
*(Deemed to be University)*  
Vijayawada, Andhra Pradesh  
November 2026  

* EPICS Course Code: 23CS5554
* Academic Year: 2026-27
* Project funding to date: Self-funded

---

## CERTIFICATE

This is to certify that the EPICS report entitled **"AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers"** is submitted by the following students as a record of their project work:

* **Rajulapati Shamitha** (24EU04178)
* **Veeramachineni Venkata Navya Sree** (24EU04192)
* **Dasari Sri Himaja** (24EU04143)

The project work was carried out in partial fulfilment of the requirements for the award of the Bachelor of Technology degree in Computer Science and Engineering at Siddhartha Academy of Higher Education during the academic year 2026-27, under the guidance of Dr. Ghousia Anjum Shaik, Assistant Professor, Department of Computer Science and Engineering.

**Dr. Ghousia Anjum Shaik**  
Assistant Professor & Guide  
*(Signature)*  

**Head of the Department**  
Professor & HOD, CSE  
*(Signature)*  

* **Place:** Vijayawada  
* **Date:**  

---

## DECLARATION

We hereby declare that the EPICS report entitled **"AgriConnect: Real-Time Market Intelligence and Direct Market Access System for Farmers"** is a record of the project work carried out by us as part of the Bachelor of Technology programme in Computer Science and Engineering at Siddhartha Academy of Higher Education. The work presented in this report was completed by our team under the guidance of Dr. Ghousia Anjum Shaik, Assistant Professor, Department of Computer Science and Engineering.

We have acknowledged the research papers, public data resources, software documentation, and other materials used in preparing this report. The implementation status and results are described to the best of our knowledge. We have not represented unmeasured forecast accuracy, guaranteed farm profit, or continuous live-data availability as established outcomes.

* **Place:** Vijayawada  
* **Date:**  

* **Rajulapati Shamitha** (24EU04178)  
* **Veeramachineni Venkata Navya Sree** (24EU04192)  
* **Dasari Sri Himaja** (24EU04143)  

---

## ACKNOWLEDGEMENT

We express our sincere gratitude to our guide, **Dr. Ghousia Anjum Shaik**, Assistant Professor, Department of Computer Science and Engineering, for her guidance, encouragement, and constructive feedback throughout the AgriConnect project.

We thank Siddhartha Academy of Higher Education, Velagapudi Ramakrishna Siddhartha School of Engineering, and the Department of Computer Science and Engineering for providing the academic environment and resources required to carry out this EPICS work.

We are grateful to the farmers and agricultural stakeholders who shared their information needs during the exploratory project work. Their perspectives helped us focus the application on market-price access, crop planning, and farmer-oriented decision support. We also acknowledge the authors of the twelve research papers reviewed in EPICS Review 2, the maintainers of the Agmarknet open-data resource, and the teams who provide the software frameworks and documentation used in this project.

Finally, we thank our teammates for their cooperation in planning, implementation, integration, and preparation of this report. The project has been self-funded by the team to date.

* **Place:** Vijayawada  
* **Date:**  

* **Rajulapati Shamitha** (24EU04178)  
* **Veeramachineni Venkata Navya Sree** (24EU04192)  
* **Dasari Sri Himaja** (24EU04143)  

---

## ABSTRACT

Farmers may need to consult multiple sources to compare market prices, select crops suited to local conditions, and plan selling decisions. AgriConnect is a mobile-first agricultural decision-support prototype that brings these workflows into a single application. It provides market-price browsing, short-horizon price estimates, crop suitability ranking, profit advice, market-activity summaries, analytics, alerts, buyer-listing and chat screens, and multilingual/voice interface components.

The mobile application uses Flutter and Dart with Riverpod. Supabase provides authentication and PostgreSQL-backed data storage. A Python Flask service implements the price-estimation and advisory endpoints. A server-side sync route is prepared to retrieve Agmarknet records through the data.gov.in API and save valid records to Supabase when credentials and network access are configured.

The active price endpoint aggregates modal prices by observation date, fits a capped linear trend, projects prices, and derives a heuristic variability band. Crop suitability uses fixed weighted rules for soil, temperature, rainfall, and season. The demand screen measures market-record activity as a proxy and does not measure buyer orders. An offline ARIMA training script and saved artifacts exist, but the active endpoint does not load them. The current stage is a demonstrable academic prototype undergoing integration and validation; forecast accuracy and real-world outcomes have not been established.

**Keywords:** AgriConnect, Flutter, Supabase, Agmarknet, market prices, crop suitability, decision support.

---

## Contents
1. INTRODUCTION
   * 1.1 Basic Concepts
   * 1.2 Motivation
   * 1.3 Problem Statement
   * 1.4 Scope and Objectives
   * 1.5 Intended Users and Use Context
   * 1.6 Expected Benefits
   * 1.7 Significance of the Project
   * 1.8 Assumptions and Constraints
2. LITERATURE REVIEW
   * 2.1 Price Forecasting Approaches
   * 2.2 Review of the Twelve Papers in EPICS Review 2
     * 2.2.1 Artificial Intelligence for Sustainable Agriculture
     * 2.2.2 Machine-Learning-Enabled Crop Recommendation
     * 2.2.3 IoT Approaches for Crop Recommendation and Yield Prediction
     * 2.2.4 Agricultural Product Price-Forecasting Methods
     * 2.2.5 Staple-Crop Price Forecasting Review
     * 2.2.6 Boosting for Fresh Agricultural Product Prices
     * 2.2.7 Wholesale-Price Forecasting with Residual Correction
     * 2.2.8 Hybrid Decomposition and Optimization Framework
     * 2.2.9 IoT Soil Nutrient Analysis and Crop Recommendation
     * 2.2.10 Optimization of Crop Recommendations
     * 2.2.11 Smart Agricultural Production and Yield Recommendations
     * 2.2.12 Decision Support for Crop Recommendation
     * 2.2.13 Synthesis and Relevance to AgriConnect
   * 2.3 Crop Advisory Approaches
   * 2.4 Identified Gap and Project Contribution
   * 2.5 Comparison of Approaches
   * 2.6 Literature-to-Design Mapping
3. METHODOLOGY
   * 3.1 Project Method and Development Process
   * 3.2 Problem-to-Requirement Method
   * 3.3 Market Data Acquisition and Preparation
   * 3.4 Price Estimation Method
   * 3.5 Crop Suitability Method
   * 3.6 Profit Advisor and Activity Methods
   * 3.7 Methodological Boundaries
4. USES AND PRACTICAL VALUE
   * 4.1 How AgriConnect Can Be Used
   * 4.2 Stakeholders and Value
   * 4.3 Laptop Demonstration of a Mobile Application
5. DESIGN THINKING
   * 5.1 Empathize and Define
   * 5.2 Ideation
   * 5.3 Solution and Prototype
   * 5.4 Personas and Task Scenarios
   * 5.5 Review and Challenges
   * 5.6 Design Decisions
   * 5.7 Accessibility Considerations
6. SOFTWARE REQUIREMENTS ANALYSIS
   * 6.1 Functional Requirements
   * 6.2 Non-Functional Requirements
   * 6.3 System Requirements
   * 6.4 Technology Stack and Rationale
     * 6.4.1 Flutter and Dart
     * 6.4.2 Riverpod and Routing
     * 6.4.3 Supabase and PostgreSQL
     * 6.4.4 Node.js, Express, Python, and Flask
     * 6.4.5 External Data and Application Packages
   * 6.5 Data Requirements and Provenance
   * 6.6 Detailed User Requirements
   * 6.7 Requirement Traceability
7. SOFTWARE DESIGN
   * 7.1 Software Development Life Cycle
   * 7.2 Use-Case Diagram
   * 7.3 Sequence Diagram: Market Price Request
   * 7.4 Activity Diagram: Feature Data State
   * 7.5 Component and Deployment View
   * 7.6 Module Boundaries
   * 7.7 Data-Access and Trust Boundaries
   * 7.8 Data Model Overview
8. PROPOSED SYSTEM
   * 8.1 System Architecture
   * 8.2 Methodology and Data Flow
   * 8.3 Module 1: Market Price Monitoring
   * 8.4 Module 2: Price Estimate
   * 8.5 Module 3: Crop Recommendation
   * 8.6 Module 4: Profit Advisor
   * 8.7 Module 5: Demand and Market Activity
   * 8.8 Modules 6-8: Analytics, Alerts, and Communication
     * 8.8.1 Dashboard Module
     * 8.8.2 Authentication and Farmer Profile Module
     * 8.8.3 Alerts Module
     * 8.8.4 Buyer Listings and Chat Module
     * 8.8.5 Language and Voice Accessibility
     * 8.8.6 Analytics Module
   * 8.9 Security, Privacy, and Availability
9. RESULTS AND DISCUSSION
   * 9.1 Prototype Screens
   * 9.2 Testing and Validation
     * 9.2.1 Validation Strategy
     * 9.2.2 Test Case Matrix
     * 9.2.3 Validation Evidence and Reporting
     * 9.2.4 Forecast Accuracy Validation
     * 9.2.5 User, Security, and Operational Validation
   * 9.3 Usefulness, Interpretation, and Responsible Use
   * 9.4 Implementation Status and Remaining Work
   * 9.5 Performance Metrics and Accuracy
   * 9.6 Project Stage and Funding
   * 9.7 Limitations
   * 9.8 Risks and Mitigation
10. CONCLUSION AND FUTURE WORK
    * 10.1 Conclusion
    * 10.2 Future Scope
      * 10.2.1 Reliable Market Data Pipeline
      * 10.2.2 Forecast Evaluation and Model Improvement
      * 10.2.3 Agronomic Review and Crop Advisory
      * 10.2.4 Economic Decision Support
      * 10.2.5 Verified Marketplace and Communication Safety
      * 10.2.6 Usability, Localization, and Accessibility
      * 10.2.7 Deployment, Monitoring, and Impact Evaluation
    * 10.3 Final Statement
* REFERENCES
* APPENDICES
  * A REPORT PLAGIARISM
  * B PROJECT TEAM AND CLIENT PHOTOGRAPH
  * C CLIENT SATISFACTION REPORT
  * D USER GUIDE AND DEMONSTRATION WORKFLOW
  * E DATA DICTIONARY AND SERVICE CONTRACTS
  * F TECHNOLOGY CONFIGURATION AND OPERATIONS

---

## Chapter 1: INTRODUCTION

### 1.1 Basic Concepts
* **Agricultural market intelligence:** Timely access to commodity prices and market information that a farmer can use when deciding when and where to sell.
* **Mobile application:** A phone-first interface for browsing information and services. We built AgriConnect in Flutter and Dart.
* **Backend and database:** Supabase Auth handles identity, and its PostgreSQL service stores the structured application records. The app reads market and user data through configured Supabase access.
* **Forecasting:** A statistical extrapolation from past observations. What runs in the app today is a linear trend with a heuristic interval, not the offline ARIMA artifact.
* **Crop suitability:** A rules-based score that compares the farm conditions a user selects against stored crop profiles. The result is a match value, not a measured probability of yield.

### 1.2 Motivation
Prices move with the commodity, the mandi, and the observation date, so a farmer who wants to compare options has to work through several sources. Market discovery, crop planning, selling, and buyer contact also sit in separate places, which adds friction to every decision. We wanted one phone-based workflow that pulls these tasks together and makes the information easier to review.

### 1.3 Problem Statement
Farmers need local market information and decision support they can actually reach, yet the data is often spread across several sources and is not organised around the way a farmer works. AgriConnect tackles that access problem with a single app. A recommendation can only be as dependable as the data and the validation behind it.

### 1.4 Scope and Objectives
We set out to build a mobile app, connect selected screens to Supabase and a Python service, and provide commodity and location filters, price estimates, crop ranking, activity summaries, alerts, and communication screens. The end goal was a working integrated prototype that we could demonstrate. This is an academic project. It does not execute transactions, verify buyers, measure net farm profit, or stand in for professional agronomic advice. For review, the mobile layout runs on a laptop through an emulator or a narrow browser viewport.

### 1.5 Intended Users and Use Context
Our primary user is a farmer who wants to compare mandi prices and review planning information on a phone. That user opens the dashboard, filters market records by commodity and region, and then moves to the estimate or crop-advisory screens. Buyers get listing and communication functions once those are configured. A guide or evaluator can inspect the phone-first workflow on an Android emulator or in a narrow laptop window. These are the roles we designed for, not verified identities (see Section 9.7).

### 1.6 Expected Benefits
The benefit we are aiming for is less effort: a farmer moves between related tasks without hunting through separate tools. Market cards make price ranges quicker to scan, the prediction and profit modules turn stored observations into planning estimates, and crop ranking collects the selected farm conditions in one place. Whether this actually helps is still open. Only usability sessions and feedback from farmers can show that, and we have not run them yet.

### 1.7 Significance of the Project
AgriConnect takes an information-access problem and groups the related tasks behind one mobile-first interface. The build brings together a market-data source, a structured database, a mobile client, and decision-support calculations. What matters academically is how these parts are integrated and evaluated in a farming context. We are not claiming a new forecasting algorithm, and we are not claiming that software on its own fixes market access. What we have is a prototype that can be demonstrated and studied further.

### 1.8 Assumptions and Constraints
The prototype assumes a user has an Android device or a laptop emulator, that the backend is configured, and that source records carry fields we can map to our schema. Connectivity and source publication are outside our control. Market rows can differ in observation date, geography, unit, or completeness, and they do not arrive on a fixed schedule. The recommendation profiles are simplified, and the forecast reads only a short historical window. These limits shape what any displayed result can mean, and they need to stay in view when the prototype is evaluated.

---

## Chapter 2: LITERATURE REVIEW

Researchers have studied market-price time series, mobile advisory interfaces, and crop recommendations built from environmental data. Most of this work reports model quality on historical datasets using metrics such as MAE, RMSE, or MAPE. Those numbers belong to the dataset and the split that produced them. We cannot borrow them for AgriConnect; until we evaluate on our own data, we have none to report.

### 2.1 Price Forecasting Approaches
Classical time-series methods such as ARIMA model temporal dependence and give us a baseline for a price series. Regression and ensemble approaches pick up other patterns, but they need suitable training data and a careful time-ordered evaluation. Our repository holds an ARIMA training experiment built from synthetic history generated from seeded anchors. The runtime endpoint does not use it; it runs a simpler capped linear trend. That choice is easy to inspect and demonstrate. What we cannot yet say is how accurate it is, because we have not tested it on real held-out observations. No forecasting method wins everywhere. What works for onions in one mandi can fail for tomatoes in another, and usefulness depends on observation frequency, market coverage, seasonality, missing values, and where the evaluation period is drawn. A naive last-observation forecast is a useful benchmark, since many price series show short-term persistence. ARIMA describes autocorrelation after differencing a non-stationary series, while volatility extensions such as GARCH model changing variance. Machine-learning regressors can take in external variables, but they need aligned weather, arrivals, policy, and calendar information. Deep-learning models need far larger, consistently sampled datasets and careful validation. The sensible path is incremental: start from a transparent baseline, keep chronological order, and test whether added complexity improves out-of-time performance. The reviewed studies compare methods on their own datasets, commodities, and evaluation periods. None of that tells us how our estimate behaves, because our runtime history, markets, dates, commodity coverage, and horizon are different. The transferable lesson is that evaluation has to be commodity- and horizon-specific, and it has to include a baseline.

### 2.2 Review of the Twelve Papers in EPICS Review 2
This section works through the twelve papers listed in our Review 2 presentation. We use their approaches to position our own design. Their results are theirs, not ours. The literature rests on broader inputs and more extensive validation than our prototype, and we have not reproduced any cited model or dataset unless a later implementation section says so.

#### 2.2.1 Artificial Intelligence for Sustainable Agriculture
Ali et al. review artificial-intelligence methods used in crop production and sustainable agriculture [1]. Their scope is much wider than ours. They cover data-driven methods and the conditions needed to move from an algorithm to a usable farm tool, while AgriConnect monitors no sensors, controls no irrigation, and measures no yield. What we take from the paper is architectural: data collection, recommendation, and interface work best when they are designed together. That is a direction for later integration, not something this prototype delivers.

#### 2.2.2 Machine-Learning-Enabled Crop Recommendation
Kiran et al. train a classifier on labelled data to recommend crops [2]. Our crop module does not learn anything. It counts how many hand-set rules a crop profile satisfies, so the match percentage on screen is a rule count, not a learned probability or a measured classification accuracy. Any supervised model we build later would need a representative, documented dataset first, and the feature definitions would need domain review.

#### 2.2.3 IoT Approaches for Crop Recommendation and Yield Prediction
Bouni et al. use IoT sensors for crop recommendation and yield prediction [3]. Sensors give frequent, field-specific soil and environmental readings; our app asks the farmer to pick soil, season, and rainfall categories by hand. We connect no sensor and predict no yield. If we ever add sensors, the work starts with units and calibration, and only then can we test whether real measurements beat the current transparent rule profile.

#### 2.2.4 Agricultural Product Price-Forecasting Methods
Forecasting is as much an evaluation problem as a modelling one, and that is the point Sun et al. make in their review of agricultural product price forecasting [4]. Time-series methods, machine learning, and hybrid systems all deserve the same treatment: consistent data splits and a suitable baseline. Our active endpoint uses a simple linear extrapolation. The ARIMA experiment in the repository is a separate offline script, not the runtime method. We keep the two apart in this report, and we treat out-of-time evaluation of the active method as work that still has to be done.

#### 2.2.5 Staple-Crop Price Forecasting Review
Theofilou et al. review machine-learning price prediction for staple crops [5]. Their commodity-specific framing matters, because price behaviour differs by crop, market, season, and observation interval. Our endpoint offers several commodities but fits them with one common procedure instead of separately validated models. If we select a model per commodity, we should justify it against a pooled evaluation and state exactly which markets and dates it covers.

#### 2.2.6 Boosting for Fresh Agricultural Product Prices
Zhang et al. apply boosting ensembles to fresh-produce price prediction [6]. Ensembles can capture nonlinear interactions, but they need suitable training examples and a test strategy that respects time. We train and deploy no boosting model for the live estimate. The paper is a candidate baseline for later experiments once more predictors and a properly sampled market history exist. It does not show that a boosting model would beat our current baseline on our data.

#### 2.2.7 Wholesale-Price Forecasting with Residual Correction
Li and Lian forecast wholesale agricultural prices using combined residual correction on top of a first estimate [7]. Residual correction targets systematic error that a base model misses. This is a research question for us, not a feature we can add now: after the simple trend baseline, do the residuals carry repeatable structure, and does correcting them help on a chronological test set? A single stored snapshot or a synthetic training series cannot answer that. We first have to keep prediction/actual pairs with dates and a stable evaluation protocol.

#### 2.2.8 Hybrid Decomposition and Optimization Framework
Wang et al. describe a hybrid secondary-decomposition and intelligent-optimization framework for agricultural price forecasting [8]. Such hybrids split a complex signal and combine specialised predictors. Every added stage brings more data, tuning, and maintenance. Our current goal is a working integrated prototype, so the deployed linear estimate stays the simpler one to inspect. The paper is context for a model study we would run only after reliable time series accumulate and a simple baseline has been measured.

#### 2.2.9 IoT Soil Nutrient Analysis and Crop Recommendation
Senapaty et al. analyse soil nutrients with IoT and recommend crops from the result [9]. Their focus on NPK and soil properties exposes the distance between a handful of farmer-selected soil categories and measured soil chemistry. Our recommendation flow reads no nutrient sensor and asks for no lab report. A future version could accept tested $\text{pH}$/NPK values, provided the units and quality checks are handled; even then, agricultural expertise would be needed to verify the profiles and explain the advice.

#### 2.2.10 Optimization of Crop Recommendations
Lahza et al. tune crop-recommendation models with optimization techniques [10]. Hyperparameter search can improve a model inside its own experiment, yet it does nothing about weak labels or the absence of field validation. We use explicit weighted matching rules. The comparison points to a disciplined future experiment: freeze the rule baseline, define an approved dataset, keep training apart from chronological or regional evaluation data, and report sensible metrics without calling a rule match score model accuracy.

#### 2.2.11 Smart Agricultural Production and Yield Recommendations
Vidhya et al. model farm production for smart crop-yield recommendations [11]. Their problem involves interacting factors: crop choice, available resources, weather, and expected yield. Ours is smaller. We cover market information, price estimation, crop suitability rules, and selling advice, and we optimise no whole-farm plan or yield prediction. The paper helps us draw the boundary of the current system and shows what future work would need: more structured farm inputs and domain-reviewed constraints.

#### 2.2.12 Decision Support for Crop Recommendation
Senapaty et al. build a decision-support system for crop recommendation from machine-learning classifiers [12]. Their framing is close to our user-facing aim: turn a technical calculation into something a farmer can act on. The methods differ, and our crop score stays a rules match. The lesson we take is to show the decision path, show the inputs behind it, and make the recommendation understandable to users and evaluators alike.

#### 2.2.13 Synthesis and Relevance to AgriConnect
Three themes run through the twelve works. Forecast quality depends on a long, trustworthy sequence of dated market observations. Crop recommendations can rest on explicit rules or learned classifiers, but the method and the input coverage have to be stated honestly. Advanced models, sensors, and hybrid pipelines add operational weight, and they earn their place only through measured benefit over a simpler baseline. Our own path is staged: preserve source observations, present market cards, use transparent rules for crop suitability, run a capped trend estimate at runtime, and leave advanced forecasting and sensor integration for later evaluation. Nothing in the literature gives us an accuracy figure, and nothing in it proves that AgriConnect raises farmer income.

### 2.3 Crop Advisory Approaches
Published crop-recommendation systems often work from soil nutrients, $\text{pH}$, rainfall, temperature, and supervised classifiers. Our prototype takes a smaller set of inputs and scores them with transparent weighted rules. That makes the reasoning easy to show in a demonstration, but it is not the same as a trained classifier or a validated agronomic recommendation. A classifier and a rule-based adviser are related but different tools. The classifier learns decision boundaries from labelled examples, so its output is only as good as the coverage and quality of those labels. The rule-based system applies explicit thresholds, which is easier to explain and audit, but its answer is only as sound as the profiles and thresholds we wrote. A score of 100 percent in our interface means every implemented rule factor matched. It is not a 100 percent chance of a good harvest. Crop-recommendation research commonly adds nutrient values and soil $\text{pH}$ to the weather variables; our screen asks for less, so we cannot claim an equivalent evidence base. The next version should obtain locally appropriate profiles and have agricultural specialists review them.

### 2.4 Identified Gap and Project Contribution
Our focus is to combine market-price access, forecast display, crop suitability, selling advice, and farmer-buyer communication in one mobile workflow. The contribution is an integrated prototype and the data and service flow behind it, not a claim of new forecasting accuracy. The next research step is to obtain validated, dated data and compare the active method with a baseline on a chronological holdout. The design literature draws a line between a useful prototype and an evaluated service. A screen can show information hierarchy and a workflow; a field deployment also needs data quality, uptime, security, usability, and impact evidence. We therefore treat the current application as a decision-support prototype. Its contribution is the integration of these modules and the exploration of a data path from an open market dataset to mobile views. It does not yet show an economic impact on farm income. An impact study would need participant consent, a comparison design, and measurements collected across a suitable farming period.

### 2.5 Comparison of Approaches
Table 2.1 sets the reviewed methods beside the current prototype. It describes design differences, not an accuracy ranking.

| Approach | Typical input | Strength | Requirement or limitation |
| :--- | :--- | :--- | :--- |
| Naive persistence | Latest price | Simple benchmark; robust to little data | Does not model structural change or seasonality |
| ARIMA | Ordered historical series | Interpretable statistical baseline for temporal dependence | Needs sufficient consistent observations and diagnostics |
| GARCH | Returns or residual series | Models changing volatility | Does not automatically improve the central price estimate |
| Tree-based ML | Price and external features | Can represent nonlinear interactions | Needs aligned training features and leakage-safe evaluation |
| Deep learning | Large sequential feature set | Can learn complex temporal patterns | High data, compute, tuning, and validation burden |
| AgriConnect runtime | Stored modal prices by date | Transparent capped linear extrapolation | Heuristic; not independently accuracy-validated |

*Table 2.1: Forecasting approaches and the current AgriConnect method.*

### 2.6 Literature-to-Design Mapping
The reviewed research shapes our design at several levels. Market-price forecasting tells us to keep observations ordered by date, separate training history from evaluation history, and compare a model with a simple baseline. Crop-recommendation work tells us to collect meaningful environmental inputs and keep the decision path inspectable. IoT studies point to a possible future source of field-specific measurements; sensors are not part of the present prototype. Candidates for later experiments include boosting, residual correction, decomposition, and deep learning. We will not add them just because they are more complex. Each needs consistent observations and an evaluation that shows real improvement for the commodities and markets we serve.

Table 2.2 maps our twelve references onto the implemented prototype. The mapping is interpretive. It does not mean we reproduced any cited model or dataset.

| Research theme | Relevant references | AgriConnect implication |
| :--- | :--- | :--- |
| Sustainable AI and decision support | [1], [12] | Present information in a farmer-oriented workflow and explain what each result means. |
| Crop recommendation | [2], [3], [9]-[11] | Document inputs, units, profiles, and the difference between a rule score and a trained model. |
| Price forecasting | [4]-[8] | Preserve observation dates, compare methods out of time, and avoid presenting an unvalidated point estimate as certainty. |
| Sensor and advanced model extensions | [3], [6]-[11] | Treat sensors, ensembles, and hybrid models as future work until data and field validation are available. |

*Table 2.2: How the Review 2 literature informs project design.*

---

## Chapter 3: METHODOLOGY

### 3.1 Project Method and Development Process
We built AgriConnect as an iterative, user-centred prototype. Work started with the farmer information tasks we gathered from project discussions and the exploratory interviews reported in the Review 2 material. Those tasks became feature requirements and a mobile-first screen design. We then split the application into a Flutter client, data and authentication services, a market-data synchronization path, and calculation endpoints. Modules went in one at a time, so a screen could be demonstrated before every external service was live. Review walkthroughs fed back into the interface and exposed configuration and data-quality problems.

The work rests on two related methods. The software-engineering method covers how the system is designed and implemented. The analytical method covers how records become a displayed estimate, crop ranking, activity summary, or advisory. We keep the two apart so that a user-interface demonstration is not mistaken for a model evaluation. The first shows that a workflow can be operated. The second asks whether the data and the calculation give dependable results.

### 3.2 Problem-to-Requirement Method
We turned the project problem into observable user tasks. A farmer needs to find a crop and a region, compare available market prices, and tell whether a value is an observed record or a calculated estimate. A farmer considering a new crop needs to enter basic farm conditions and review matching crop profiles. Anyone who wants to communicate needs a listing or a conversation. From these tasks came requirements for filtering, clear units, visible source metadata, explainable recommendation inputs, distinct loading and empty states, and navigation between modules.

We grouped requirements into functional ones (what the app lets a user do), quality-related ones (how it behaves), and operational ones (what configuration it needs to run). The split helps validation. A functional check can confirm that a filter changes the results; an operational check confirms that a service URL, API key, redirect, or database policy is in place. A visible button does not validate a requirement.

### 3.3 Market Data Acquisition and Preparation
The main external input is the Agmarknet market-price resource exposed through data.gov.in. A configured server-side route requests a limited set of records, maps provider fields to our market-price schema, parses dates and numeric prices, rejects incomplete rows, and writes the accepted ones to Supabase in batches through an upsert strategy. The database then serves the mobile client and the calculation service. We keep the source observation date as provenance; fetch time and user-interface refresh time are separate operational timestamps.

The application works from one external market-price resource. Our several Supabase tables are not several independent external datasets; they are structured application tables for market observations, profiles, listings, alerts, conversations, messages, and prediction records. The repository also holds an offline ARIMA training experiment that uses generated synthetic price histories. Those synthetic histories are not the production market dataset, and they establish nothing about real-market model performance.

Data preparation has to be repeatable. Every sync run should record the request window, the provider response, and the counts of received, accepted, rejected, and written rows. Stable natural keys make a repeated import idempotent. Validation checks required identity fields, normalizable dates, parseable prices, expected units, and plausible min/modal/max relationships where the source definition supports them. Unknown commodity spellings should be preserved or mapped through a controlled alias table, never silently dropped. Errors should be reported by stage, so an API failure can be told apart from a database write failure.

### 3.4 Price Estimation Method
For a selected commodity, the current service reads up to 500 recent rows, starting with the selected state and falling back to a wider set of states when it has to. It groups modal-price records by observation date and takes a daily mean. The active estimator uses at most 30 date groups. With two or more dates, it fits a first-degree polynomial to the date-price pairs and caps the proportional slope at plus or minus two percent per day. The service projects the last reference price forward across the requested horizon and widens the interval from recent variability. With only one usable date, the response is a flat reference estimate with low confidence, not an evidence-based trend.

For fixed records and settings this procedure is deterministic. It is not ARIMA, not a learned deep-learning model, and not the saved offline ARIMA artifact. It models no seasonality, arrivals, weather, policy changes, transport constraints, or market-specific structural breaks, and its interval is a heuristic uncertainty band, not a statistically calibrated prediction interval. The screen's horizon sets how many points come back; it does not create observed data.

### 3.5 Crop Suitability Method
The crop service scores configured crop profiles against the soil, temperature, rainfall, and season the user selects. The weights are 0.35 for soil, 0.25 for temperature, 0.25 for rainfall, and 0.15 for season. Each selected factor adds its configured match value; the profiles are then sorted by descending total and the top results are returned with basic crop information. This is a deterministic rule-based ranking with no training stage, no labelled dataset, and no learned probability. The score reports agreement with the configured profile rules and nothing more.

The method is easy to inspect, but its recommendations depend on how good and how local those profiles are. The current inputs do not fully represent nutrient levels, $\text{pH}$, irrigation access, seed variety, pest pressure, farm size, or cost. The rules support preliminary discussion; they do not replace agronomist advice. A validation session should check whether users understand the input labels and whether the returned reasons match the conditions they selected.

### 3.6 Profit Advisor and Activity Methods
Profit Advisor takes a reference price and the projected values from the estimate service, computes percentage changes at configured horizons, and applies fixed thresholds to choose a sell-now or hold recommendation. The displayed percentage is a projected price change. It excludes cultivation, storage, transport, market fees, spoilage, and financing costs. We have not modelled those expenses, so the displayed ROI is not net profit or an assured investment return.

The demand screen summarizes the count and distribution of market records and the price activity available to a query. It receives no complete buyer-order, purchase, inventory, or transaction feed, so its values are activity proxies, not measured demand. Regional comparisons need consistent filters and clearly defined denominators. A larger count can mean broader source coverage rather than stronger commercial demand.

### 3.7 Methodological Boundaries
We separate an implemented feature from an evaluated outcome. Reading the source can show that the code contains a trend calculation or weighted rules. A successful API response can show that a request returned data at that moment. A UI walkthrough can show that a user can operate a screen. On their own, none of these establish forecast accuracy, agricultural suitability, income improvement, continuous data freshness, or buyer trust. Each of those claims needs its own documented study with suitable data and participants.

---

## Chapter 4: USES AND PRACTICAL VALUE

### 4.1 How AgriConnect Can Be Used
A farmer can review accessible market information before discussing a sale by selecting a commodity and state, scanning market cards, and comparing modal values and ranges. Opening the estimate screen shows the output of the configured short-horizon calculation. Source date and unit appear with the value, which helps interpretation. Treat the market observation as an observed record; the estimate is a separate calculation, and a sound workflow keeps the two apart.

Preliminary crop planning is a second use. A farmer enters location plus available soil, season, and rainfall categories, then reviews ranked crop profiles. Such a score can structure a conversation about suitability. Local agronomic advice should accompany it before any planting decision. A third use compares the projected price movement with a simple selling rule in Profit Advisor. The farmer can set that result beside actual local offers and personal costs. The rule is not a guaranteed instruction.

Buyer listing and chat modules offer a path for buyer discovery and communication. Check each listing for crop, quantity, location, contact permission, and freshness. Because identity and transaction safeguards are not fully deployed, these functions remain prototype communication features, not a verified marketplace. Alerts can signal that a configured threshold condition has been reached when relevant data is available. Analytics let an evaluator inspect the distribution and summary of returned market rows.

### 4.2 Stakeholders and Value
Farmers are the principal intended users. Buyers may participate in listing and communication workflows. Agricultural extension workers or subject-matter experts can review crop profiles and explain local constraints. Application logic, data mappings, and service configuration are maintained by the project team. A guide or evaluator can follow the same workflows to judge whether module outputs are understandable, and whether absent data is handled responsibly.

Practical value lies in less effort spent locating and comparing information. One entry point serves related decision-support tasks, and a selected input can be linked more clearly to a displayed result. Time saved, adoption, transaction conversion, crop yield, and farmer income have not been measured in this project. They are evaluation outcomes for future work, not demonstrated benefits at this stage.

### 4.3 Laptop Demonstration of a Mobile Application
The product is a mobile application, while development and guide review happen on a laptop. An Android emulator or a constrained browser viewport presents the phone-sized interface without turning the application into a desktop product. For demonstration, the evaluator can follow a repeatable scenario: sign in, open the dashboard, filter market prices, inspect an estimate, submit crop conditions, view an advisory, and inspect analytics or alerts. Use a configured environment for this walkthrough. Seeded sample values must not be presented as a live external update.

---

## Chapter 5: DESIGN THINKING

### 5.1 Empathize and Define
The review materials describe farmer interviews and point to a common need: finding crop, price, market, and communication information with less effort. That need set our design question. How can a farmer review relevant market and crop guidance through an accessible mobile interface? The Review 2 material records five farmer interviews as primary research input. Notes from a handful of interviews are useful for spotting tasks, language preferences, and barriers, but they are exploratory and not a statistically representative survey. We will not report percentages from them unless the response coding and denominator are documented. Four need statements shaped the prototype: see a price for a familiar commodity quickly; compare several markets; tell a price observation apart from a forecast; and reach a buyer without navigating unrelated screens. We turned those needs into a mobile-first home dashboard and feature navigation.

### 5.2 Ideation
We grouped the features under six user needs: understand current market prices, compare locations, plan a selling horizon, assess crop suitability, receive alerts and summaries, and communicate with buyers. Those needs became the market, prediction, profit, crop, demand/analytics, and chat modules.

### 5.3 Solution and Prototype
The dashboard is the entry point, and the commodity filters and location selection carry across the market features. Result cards show modal prices and market identity. The forecast and recommendation screens present selectable inputs and visual summaries. One Flutter codebase covers both the mobile and the laptop demonstration. We organised the prototype around the question a farmer is trying to answer, not around a list of backend services. On the market screen the question is "what price records can I compare?"; on the price estimate screen it is "what does the configured estimator project from the stored history?"; on crop ranking it is "which crop profiles match my selected conditions?"; on Profit Advisor it is "how does the configured price change affect a sell-or-wait rule?" These prompts help evaluation participants complete a task and say where they hesitate. During a laptop demonstration, a narrow emulator viewport keeps the intended phone layout.

### 5.4 Personas and Task Scenarios
We use role descriptions as design tools, not as real participant identities. A farmer persona may have intermittent connectivity, prefer a familiar language, and want a quick market comparison. A buyer persona needs to identify a commodity and contact a seller. An evaluator persona needs to inspect representative workflows and understand where the displayed results come from and what they leave out. A typical scenario starts with a farmer selecting Rice, choosing a state, checking the available market cards, comparing modal values, and opening an estimate. Another scenario enters soil, season, and rainfall values and reviews the ranked crop profiles. A communication scenario opens buyer listings, checks the available details, and starts a message if the account and backend configuration allow it. Each scenario gives observable actions and a clear completion condition for usability review.

### 5.5 Review and Challenges
The review deck records an Android emulator walkthrough and some smoke-test activity. The main integration problems were external API credentials and freshness, Supabase policies, platform-specific sign-in configuration, and empty or unavailable responses. A walkthrough shows screens. It does not by itself validate model accuracy or end-to-end performance in every condition.

### 5.6 Design Decisions
The interface keeps the number of visible choices small and leans on reusable commodity selectors, price cards, and persistent bottom navigation. We keep a phone-first layout during laptop demonstration so the mobile interaction stays intact. The design separates observed prices from calculated outputs, and data access from the user interface: the client requests records and renders responses, while protected server-side services handle synchronization and calculations. Colour and the card system are meant to make actions and status easy to scan, and a consistent commodity selector means users do not relearn controls between screens. Bottom navigation keeps the major destinations visible; secondary tools stay reachable from the dashboard or feature pages. Information hierarchy puts the commodity and price first, then market and geography, then the minimum, modal, and maximum values. We use a chart only when a sequence or comparison is meaningful. A chart should not imply daily observations when the dataset holds a single observation date. Where the data does not support a trend, the honest treatment is a clear reference value, not invented variation.

### 5.7 Accessibility Considerations
Our audience differs in literacy, vision, device familiarity, and network access. Icons need accompanying text, selected states need more than colour, font size has to stay readable, and touch targets have to suit a phone. Screen-reader labels should explain the commodity and navigation controls. Language selection should be clear and persistent. Voice input is a convenience feature, and its recognition quality depends on device services, language packs, microphone permission, and background noise. Accessibility checks should include a low-end Android device and a user who has never seen the application.

---

## Chapter 6: SOFTWARE REQUIREMENTS ANALYSIS

### 6.1 Functional Requirements
1. The user can sign in and open the farmer dashboard.
2. The user can browse market-price records and filter them by commodity and state.
3. The user can request a price estimate for a chosen commodity and horizon.
4. The user can submit soil, season, rainfall, and location inputs to rank crops.
5. The user can view a selling suggestion drawn from the price estimate.
6. The user can review market-activity summaries, analytics, and price alerts.
7. The user can open buyer-listing and chat screens and use the language and voice controls that are available.

### 6.2 Non-Functional Requirements
The app has to give readable mobile layouts, consistent navigation, acceptable response time on ordinary connections, safe credential handling, and understandable loading, empty, and error states. A data-dependent screen must never quietly replace a missing value with zero. Sample listings and estimated results have to stay distinct from verified transactions and observations.

### 6.3 System Requirements

| Category | Requirement |
| :--- | :--- |
| Software | Flutter/Dart SDK for the mobile client; Python environment for Flask service; Supabase project; internet connection for hosted services. |
| Hardware | Android phone or emulator for mobile review; laptop/desktop for development and demonstration. |
| External | Configured Supabase URL/keys, service-side secrets, and data.gov.in API key for market synchronization. |

*Table 6.1: Prototype software and hardware requirements.*

### 6.4 Technology Stack and Rationale
Flutter and Dart give us one mobile application codebase and a consistent widget-based interface. Riverpod handles client-side state and dependencies. Supabase supplies authentication and PostgreSQL storage that can be queried under configured access policies. Python with Flask provides HTTP endpoints for calculations and for ingestion support. The public Agmarknet resource is reached through data.gov.in. The stack separates presentation, persistence, and server-side processing into parts that are easy to inspect in an academic prototype.

| Layer | Technology | Role in AgriConnect | Project boundary |
| :--- | :--- | :--- | :--- |
| Mobile client | Flutter and Dart | Builds phone-first screens and navigation | Runs on Android and can be demonstrated in an emulator |
| State handling | Riverpod | Coordinates screen state, dependencies, and asynchronous results | Keeps loading/data/error states organized in the client |
| Authentication and storage | Supabase Auth and PostgreSQL | Stores identities and structured market/application records | Access depends on configured policies and credentials |
| API server | Node.js and Express | Provides configured routes for market sync and related services | Privileged secrets stay on the server |
| Decision service | Python and Flask | Implements price estimate, crop rules, profit advice, and activity calculations | Must be reachable and configured for client requests |
| Data preparation | NumPy and Python libraries | Supports numeric processing and offline training experiments | Offline ARIMA artifacts are not the active runtime forecast |
| External market input | data.gov.in Agmarknet resource | Provides market price observations for import | Freshness depends on source publication and configured sync |
| Version control | Git and GitHub | Tracks source changes and supports collaboration | Remote visibility requires commit and push |

*Table 6.2: Technology stack mapped to project responsibilities.*

#### 6.4.1 Flutter and Dart
Flutter provides the widget framework and build tooling for a shared mobile user interface. Dart is the language the app is written in. Reusable widgets cover commodity chips, cards, navigation, and charts. We organise the client source by feature: home, market, prediction, crop recommendation, profit, demand, analytics, alerts, chat, profile, and voice. Platform plugins supply HTTP requests, local preferences, charts, speech input, and authentication. A plugin listed as a dependency is not proof that its feature has been tested on every platform.

#### 6.4.2 Riverpod and Routing
Riverpod coordinates the shared state and asynchronous providers the screens rely on. A screen can read data without burying all backend logic in its widget tree. The router maps paths to feature screens and supports a shell layout with persistent bottom navigation. Clear provider boundaries make filter selections, loading state, and response mapping easier to test. A provider needs to expose an error separately from an empty successful result, so the interface never misstates why cards are missing.

#### 6.4.3 Supabase and PostgreSQL
Supabase combines authentication services with a hosted PostgreSQL database and client libraries. The Flutter client uses public client configuration and depends on database policies for authorized access. Server routes use protected credentials for privileged writes such as ingestion. PostgreSQL stores typed columns and supports filters, ordering, constraints, and relational ownership. Supabase Realtime can deliver subscribed changes where it is configured; we describe realtime behavior only for screens that actually subscribe and have policies in place.

#### 6.4.4 Node.js, Express, Python, and Flask
The Node/Express server handles configured REST routes, request validation, and market synchronization. Python/Flask hosts the analytical endpoints. The split lets the app ask one service for market records and another for calculations. The services need consistent JSON field names, explicit timeout behavior, structured error responses, and environment-based configuration. Calls between services must be authenticated where required, and service credentials must never reach the mobile bundle.

#### 6.4.5 External Data and Application Packages
The principal configured market feed is the data.gov.in resource for Agmarknet observations. The application also uses packages for HTTP, charting, localization, and platform functions. Package versions live in project manifests and lock files, and they can change when dependencies are upgraded. We do not claim that optional integrations such as weather or maps are active unless their key, route, and screen behavior have been verified in the target environment.

### 6.5 Data Requirements and Provenance
The principal external dataset is the Agmarknet market-price resource exposed through data.gov.in. Its records carry commodity, market and location, observation date, and minimum, maximum, or modal price fields. The application database also holds operational tables for users, alerts, buyer listings, chat rooms, messages, and prediction records. Those are application data structures; they must not be counted as separate external training datasets. A refresh timestamp records when the app or server last fetched data, and it does not change the source observation date. The report and the interface both have to preserve that distinction.

### 6.6 Detailed User Requirements
The market task needs the system to let a user pick a commodity and a geographic filter, fetch the matching stored records, and show market name, state, price range, modal price, and unit. The forecast task needs a selected commodity and a supported horizon, then a response with forecast points and context from the estimate service. The crop task needs farm-condition selections and a ranked response with profile descriptions. The Profit Advisor task takes the forecast result and presents its threshold-based decision in terms a user can interpret. All of these depend on valid backend configuration, so the interface must never claim success when the request fails.

Supporting requirements cover registration and sign-in, user profile preferences, alert creation and status, buyer-listing entry, room-based messaging, language selection, and notification presentation where the relevant platform services are configured. Every user-owned record needs an ownership rule. Every network operation needs loading, success, empty, and error states. Every visible price needs a unit and a clear split between source observation and calculated output. The app should keep its phone-oriented layout during the laptop demonstration.

### 6.7 Requirement Traceability

| Requirement | User task | System module | Validation evidence |
| :--- | :--- | :--- | :--- |
| FR-01 | Open and navigate the application | Authentication, dashboard, routing | Sign-in and route walkthrough on target platform. |
| FR-02, FR-03 | Find a crop price in a selected region, Review an estimate for a horizon | Market prices, Price estimate | Controlled database query and matching screen results; Fixed-input service cases and response schema. |
| FR-04 | Compare farm inputs with crop profiles | Crop recommendation | Hand-calculated rule score and user interpretation. |
| FR-05 | Review a sell/hold suggestion | Profit Advisor | Boundary tests for each configured threshold. |
| FR-06, FR-07, FR-08 | Review market activity and summaries, Create threshold alerts, Contact a listed participant | Demand and analytics, Alerts, Listings and chat | Aggregation checked against source rows and defined units; Threshold, inactive, duplicate-event, no-data cases; Role-based access checks and conversation flow. |
| NFR-01, NFR-02 | Understand what each value represents, Protect private user records | All data screens, Auth and database | Usability task and source/estimate interpretation check; Row-level security review with multiple accounts. |

*Table 6.3: Traceability between user tasks, modules, and validation.*

---

## Chapter 7: SOFTWARE DESIGN

### 7.1 Software Development Life Cycle
AgriConnect follows an iterative EPICS workflow: identify user needs, define scope, design screens and service boundaries, implement modules, demonstrate on emulator, and refine integration issues. A review finding can send a feature back to implementation or design. The process repeats; it is not a claim that the system has passed production validation. We start from the community problem and convert it into requirements that can be inspected. Then we build a small vertical slice: a user selects a feature, the application obtains or calculates its data, and the result is rendered with an empty or error state where needed. We review the slice at the target screen size, fix navigation or data mapping, and repeat. Source control keeps the code and deployment configuration changes reviewable. A build that launches is one checkpoint only. A complete release also needs integration tests, platform configuration, data provenance review, privacy safeguards, and guide approval. The lifecycle stays iterative because the data provider and the mobile services impose constraints we cannot fully know at the mock-up stage. The interface may show a date range selector, for instance, but a requested period cannot be presented as observed daily history unless the database holds records for those dates. When that happens we refine the requirement, keep the interface from implying coverage it does not have, and improve the data pipeline before showing a trend. The feedback loop stops the report from treating an intended feature as a verified capability.

### 7.2 Use-Case Diagram
* **Farmer**
  * Browse market prices with commodity and location filters
  * Request a price estimate
  * Review the crop suitability ranking
  * Review sell or hold advice
  * Open alerts, analytics, listings, or chat

*Figure 7.1: Representative farmer workflow through AgriConnect modules.*

### 7.3 Sequence Diagram: Market Price Request
1. The farmer picks a commodity and a location in the Flutter app.
2. The app applies those filters and requests the authorized market rows.
3. Supabase/PostgreSQL returns the matching rows the access policies allow.
4. The app maps fields and displays market cards, or an empty or error state.

*Figure 7.2: Market-price request sequence. Forecast calculations additionally call the configured Flask service.*

### 7.4 Activity Diagram: Feature Data State
* Choose feature $\rightarrow$ Request available data $\rightarrow$ Response available?
  * **Yes:** Display returned records/result
  * **No:** Display clear empty/error state

*Figure 7.3: Feature behavior when data is present or unavailable.*

### 7.5 Component and Deployment View
The Flutter client talks to Supabase for authentication and stored data, and to the Flask API for forecast and advisory calculations. The optional ingestion endpoint calls data.gov.in and writes to Supabase with server-side credentials. API keys and service-role credentials have to stay server-side; they must not be embedded in the mobile app.

### 7.6 Module Boundaries
The application has a presentation layer, a state and data-access layer, a backend-storage boundary, and calculation services. Presentation widgets must not construct privileged database queries or embed third-party secrets. State providers coordinate loading and results for a screen, and they expose an error separately from data. Service classes translate between database or HTTP response fields and Dart model objects. The database stores observations and application records. Flask endpoints do the calculation-oriented work; Node/Express routes provide market synchronization and supporting API functions where enabled. Each boundary should be testable on its own, without every external service being available at once.

### 7.7 Data-Access and Trust Boundaries
Anything shipped inside a user-controlled mobile client can be inspected. The Supabase anonymous client key works with row-level security; table policies remain mandatory. Server secrets hold service-role credentials, which bypass normal user restrictions. Between services, validate inputs, set timeouts, handle non-success HTTP responses, and keep tokens and private message bodies out of logs. The Agmarknet sync endpoint writes records, so treat it as a privileged path and review its access control and input validation before public deployment. These boundaries frame both implementation review and testing.

### 7.8 Data Model Overview
The market-price record is the central entity. It links a commodity to a market and a geographic area, stores price-range values and units, and keeps its source date and provenance. User-related records hold farmer profiles and preferences. Alert records link a user to a commodity and a threshold. Listing records describe an offer, chat-room and message records carry conversations, and prediction records can keep a requested commodity, horizon, generated values, and creation time. Keys identify rows; timestamps and ownership relationships support ordering and access control.

---

## Chapter 8: PROPOSED SYSTEM

### 8.1 System Architecture
* **Farmer or evaluator** $\rightarrow$ **Flutter and Dart client / Riverpod state and screens**
  * Queries and reads stored prices $\rightarrow$ **Supabase Auth / PostgreSQL records**
  * Calculation request $\rightarrow$ **Python Flask estimate and rule calculations**
* **data.gov.in Agmarknet resource** $\rightarrow$ Server-side validation via **Node/Express sync route** $\rightarrow$ Validated upsert $\rightarrow$ **PostgreSQL records**

*Figure 8.1: AgriConnect components and principal data paths. External sync requires server configuration.*

### 8.2 Methodology and Data Flow
The market flow starts with a scheduled or user-triggered server request to the public Agmarknet resource. The service parses the returned observation date, commodity, market, state, and price fields, rejects invalid records, checks recency, and upserts rows into Supabase. The mobile app reads the available records and renders them under the selected filters. The prediction service reads stored prices and returns estimates. When external data or credentials are unavailable, the system may show stored rows or a feature-specific fallback or empty state. The date shown by the source stays the observation date, even when the interface refreshes later. Six stages describe the pipeline:
1. A configured server-side job or operator requests a limited page of records from the open data endpoint.
2. The service converts the response into one normalized internal shape.
3. It validates the required identity fields and numeric values.
4. It forms a stable record key so that repeating a synchronization updates a record instead of creating duplicates.
5. Valid records go to PostgreSQL in batches, and errors are logged for operations review.
6. The client queries the data with commodity and location filters and shows the record date and price unit.

Each stage can fail on its own, so monitoring should tell provider failure, validation rejection, database write error, and client query error apart. For the estimation flow, the app sends a commodity, state, and horizon to the Flask service. The service reads stored rows, parses usable dates and prices, groups price observations by date, and computes the central estimate. It returns the projected points and metadata such as the source and last observation date. The interface then renders the output. When no history is available, the correct behavior is a clear empty or error state, not treating a placeholder as an observed or learned result.

*Figure 8.2: Simple market-data synchronization flow.*

### 8.3 Module 1: Market Price Monitoring
On the market screen the user sees commodity, market, state and district, and minimum, modal, and maximum price per quintal, and can filter by commodity and location. The data model carries the source observation date and source label. Screenshot figures are included later as interface evidence. Ingestion and the market screen carry separate responsibilities. The server obtains and normalizes external records; the screen reads the stored record set. A record identity comes from stable fields such as state, market, commodity, and normalized observation date, which keeps repeated imports idempotent. The display layer has to keep the minimum, modal, and maximum values as returned after validation, show one consistent unit, and avoid mixing different commodities or units in a single comparison. Filters should run before sorting and rendering. When an area filter matches no rows, the screen should show an empty result instead of a default price. When rows are available but old, a source-date indicator lets the user judge freshness without altering the underlying source observation date. Ingestion checks matter here: verify the expected response shape, require a commodity and market, normalize date formats, parse price values as numbers, and reject values that cannot be interpreted. A zero price must not appear merely because parsing failed. A failed upsert should be logged and counted apart from a successful import. These checks keep the update repeatable and help explain why the database may hold fewer records than the API response. A production-ready pipeline would also track sync-run status, record counts, provider response codes, and the time of the last successful run.

| Field group | Purpose | Validation consideration |
| :--- | :--- | :--- |
| Record identity | Stable key for market, crop, and source date | Must be deterministic and unique for the chosen granularity |
| Geography | State, district, and market names | Normalize whitespace and preserve source spelling in provenance; Map aliases only with a documented controlled vocabulary |
| Commodity | Name of the crop/product | |
| Prices | Minimum, maximum, and modal values per unit | Parse numeric values; check ordering where the source semantics allow |
| Observation metadata | Source date and source label | Keep separate from fetch time and UI refresh time |

*Table 8.1: Market record fields and validation concerns.*

### 8.4 Module 2: Price Estimate
For a selected commodity and state, the service fetches up to 500 newest rows. When no rows exist for the selected state it retries across all states. It groups modal prices by date, averages each group, uses at most 30 dates, and fits a first-degree polynomial when at least two distinct dates exist. The daily slope rate is capped to plus or minus 2 percent. Forecast values are projected across the chosen horizon, and uncertainty bounds widen with observed variability. With one observed date the estimate is flat and confidence is low. This is a heuristic estimate, not a validated prediction model. 

The notation below describes the implementation. Let $p_{t}$ be the mean modal price among stored records on observation date $t$. A straight line is fitted to the available date-price pairs using least squares, which gives a slope $b$. The proportional daily change is:
$$r = \text{clip}\left(\frac{b}{p_{\text{last}}}, -0.02, 0.02\right)$$
where the clip limits extreme extrapolation. The projected value at horizon $h$ is:
$$\hat{p}_{h} = p_{\text{last}}(1 + r)^{h}$$
Adjacent historical observations estimate a dispersion term, which widens the lower and upper bounds as the horizon grows. The code returns an estimate-only flag when the available history is too short for a trend. For fixed input records and configuration these operations are deterministic, except that generated forecast dates depend on the service clock. The method has known limits. A linear trend assumes recent changes continue; the cap limits the rate but models no crop seasonality, policy announcements, transportation costs, demand shocks, or differences among mandis. Grouping by date collapses several same-day market rows into one average and can hide spatial differences. Keeping only recent rows limits the response but can omit older seasonal patterns. The uncertainty band is heuristic, not a calibrated coverage interval. A single date cannot support a slope estimate, so a flat reference estimate must not be described as a learned forecast. Explain these constraints wherever a chart or confidence label appears. Validation should use time-ordered evaluation. For a chosen commodity and market, reserve the latest observations as a test period, fit on dates before the test window, generate forecasts for horizons that match the intended use, and compare them with actuals. Use a naive last-value benchmark. Report the number of dates and markets, the date range, missing-data handling, and metrics such as MAE and RMSE. MAPE is undefined or unstable when actual prices are zero or near zero, so the handling rule has to be stated. Repeating the evaluation across more than one time window helps identify a result that depends on a particular season.

*Figure 8.3: Simple active price-estimation flow.*

### 8.5 Module 3: Crop Recommendation
The service ranks eight crop profiles using soil match (0.35), temperature match (0.25), rainfall match (0.25), and season match (0.15). It returns the highest five scores with crop duration, water requirement, and a reason. The implementation is rule-based; it uses no trained crop-classification model. For each crop profile $c$, the matching score can be written as:
$$S(c) = 0.35 I_{\text{soil}} + 0.25 I_{\text{temp}} + 0.25 I_{\text{rain}} + 0.15 I_{\text{season}}$$
where each indicator is one when the selected input falls inside the configured profile and zero otherwise. The profiles are ranked in descending order of $S(c)$, with descriptive information attached to the result. The design is explainable: the score is the sum of visible matches. The weights add to one, but the sum is not a probability. A displayed 100% means all coded conditions matched; it does not mean the crop will succeed in the field. Rule maintenance is a key responsibility. Each profile needs a source, unit, geographic relevance, and review date. Rainfall totals need a defined period. A season value should map to the local cropping calendar. Soil categories need definitions a farmer can read, and temperature range should be tied to a relevant period and location. The current interface's limited inputs leave out irrigation, soil fertility, seed variety, pest pressure, and farm economics. The application therefore supports preliminary screening, not agronomic approval. A future feedback process should record which profile was used, and a qualified reviewer should approve any changed threshold.

*Figure 8.4: Simple weighted crop-suitability flow.*

### 8.6 Module 4: Profit Advisor
The service obtains a 14-day forecast, calculates projected price changes at day 7 and day 14, and applies fixed thresholds to choose sell now, hold 7 days, or hold 14 days. The displayed ROI is a percentage change in projected price; it subtracts neither cultivation nor selling costs, and it is not net profit or a guaranteed return. Let $p_{0}$ be the current reference price and $p_{h}$ the estimated price at horizon $h$. The displayed price change is:
$$100 \frac{p_{h} - p_{0}}{p_{0}}$$
when $p_{0} > 0$. The decision rules compare this change with configured thresholds to choose a sell or hold message. The estimate leaves out storage, transport, market fees, spoilage, financing, labor, and the probability of being able to sell at the displayed value. The interface's ROI wording is therefore a price-change ratio, not an investment return or net-profit calculation. A farmer should compare actual local offers and personal costs before acting. The advisory also has an input, transformation, and output view. Inputs are the crop selection and the forecast response. The service checks that the base price and forecast values are numeric and positive, selects the relevant horizons, calculates percentage changes, and applies the rule thresholds. The output includes recommendation text, direction, and a comparison value. If the forecast call fails or holds no usable points, the module should expose that condition rather than build a favourable recommendation from an arbitrary default. For testing, create cases below, at, and above each threshold, plus cases with missing or zero reference prices.

*Figure 8.5: Simple Profit Advisor rule flow.*

### 8.7 Module 5: Demand and Market Activity
The service counts markets with observations and compares price movement to produce a weighted activity index and a regional summary. Agmarknet market observations do not measure buyer orders, so this module represents market-record activity, not verified demand. The available market dataset reports wholesale market observations; it holds no complete log of consumer purchases, buyer requests, inventory, or unfilled orders. A screen titled demand therefore needs careful interpretation. In the current implementation the score summarizes record coverage and price activity from the available market rows. Regional counts describe the number of observed records or markets the query represents, not the quantity of crop buyers demanded. The proxy can help users see where records exist, but it must not be used to assert demand volume or forecast sales. A true demand model would need a separate transaction or buyer-order dataset with dates, units, locations, and clear definitions. An activity score should be normalized so that regions with more source rows are not automatically presented as more commercially attractive. The user interface should define the time window and the counting unit it uses. When a region has no records, it should not silently receive a zero read as no demand; the reason may be data coverage. When market activity and price change are combined, each component should be documented, scaled to a common range, and checked for duplicate observations. The report describes only the implemented proxy and treats stronger demand analytics as future work.

### 8.8 Modules 6-8: Analytics, Alerts, and Communication
Analytics summarizes the rows the client can see. Alert logic compares an active threshold with available prices when alerts load. Chat screens give a communication interface, and buyer listing data should be verified before real-world use. Language and voice components add accessibility features, with recognition and translation dependent on device services and the translations actually implemented. Analytics builds summary cards and charts from the currently returned market rows. Every aggregate should name its population, unit, and time frame. A mean of modal prices across several commodities is not a price for a specific crop, and the "highest average price" matters only when the observations are comparable and the units are consistent. Market-share displays should be labelled as shares of records or selected markets if that is what the query computes. The implementation should guard against empty lists, null numeric values, duplicate records, and a filter that leaves no rows. Alerts store a user's selected commodity and threshold. When market prices are fetched, the client or service compares a valid price with that threshold and marks an alert as triggered if the configured condition is met. The same observation should not trigger duplicate notifications on every refresh; a triggered state or event identifier can keep it idempotent. Alert logic should be tested at boundary values, on missing data, when the user deactivates an alert, and after the same market record is fetched again. Notification permissions and delivery service configuration are separate from evaluating the threshold.

Listings and conversations are linked by the communication modules. Each listing identifies its owner, crop, quantity and unit, location, asking terms, and creation time. An unverified listing must not be described as verified. In a chat room, participants and messages are associated; row-level access rules restrict reads and writes to room members. Server timestamps order messages, and loading or empty states need handling. Reports, blocking, and moderation policies become necessary safeguards if the service moves beyond a classroom demonstration. Multilingual labels and voice controls improve accessibility only where the requested language strings and speech services exist on the device.

#### 8.8.1 Dashboard Module
The dashboard is the main entry point and summarizes routes to the app's major functions. It can show selected market cards, alerts, and shortcut tiles. Its job is navigation and concise context; it should not calculate market values on its own or hide where the data comes from. Reusable screen components help keep commodity names and prices consistent between the dashboard and the market module. Dashboard validation checks that a shortcut opens the correct screen, that summary cards use the same filters and units as the detailed view, and that an empty response does not leave a misleading blank region.

#### 8.8.2 Authentication and Farmer Profile Module
Authentication provides the sign-in identity that protected application records rely on. Supabase Auth is the identity provider in the configured architecture, with Google sign-in dependent on platform OAuth setup and email OTP dependent on the project's email provider configuration. A successful provider response must produce a valid app session and a profile state; a cancelled or failed sign-in should return the user to a recoverable state. Profile data can hold preferences such as language and location. Authentication alone does not authorize every database operation; row-level security policies must check ownership or membership for each protected table.

#### 8.8.3 Alerts Module
An alert represents a user's chosen commodity, threshold, and enabled state. On evaluation, the system matches the alert to available market data and applies its configured comparison. A triggered alert should be traceable to the record and the evaluation time that caused it. Repeated sync of the same record should not produce repeated notifications unless the product is meant to support reminders. Notification delivery depends on platform permission and configured delivery services; deciding that a threshold is met and delivering a push notification are separate functions.

*Figure 8.6: Simple alert-threshold evaluation flow.*

#### 8.8.4 Buyer Listings and Chat Module
The listing workflow lets a user review or enter a crop offer with fields such as commodity, quantity, unit, location, asking price, and contact route. The chat workflow ties messages to participants through a conversation or room. Supabase tables handle persistence, and database policies must restrict who can see or send messages. A chat screen that can be demonstrated does not prove that buyer identity, stock, or payment is verified. Production use would need account verification, listing moderation, reporting and blocking, safe contact rules, and clear dispute handling.

#### 8.8.5 Language and Voice Accessibility
The language selector changes interface strings that have been translated in the application. Complete localization also needs translated labels, date and number formatting, plural handling, and persistence of the selected locale. Speech recognition relies on platform capabilities or an installed plugin. Microphone permission, language availability, device support, and network behavior all affect it. A user should confirm speech-to-text input before it changes a consequential selection. A language button or plugin dependency does not by itself prove that every screen or voice command is localized.

#### 8.8.6 Analytics Module
Analytics derives summaries and visualizations from the records a database query returns. Charts suit trends only when the records have meaningful dates and comparable units. A bar chart can summarize category counts, while a time-series line chart can display ordered dated observations. The aggregation must define the filter, grouping key, and denominator. A market count, for instance, is not a market share unless a total population is defined. The module should show a useful empty state when the selected filters contain no records, and it should avoid repeated or misleading date labels.

### 8.9 Security, Privacy, and Availability
The mobile build should contain only public client configuration meant for client use. Privileged database credentials and third-party API secrets belong in a protected server environment. Authentication identifies an account; database row-level security decides which records it may read or change. OAuth configuration must match the Android package name and signing certificate, and for web sign-in the registered redirect URL. User profiles and conversations should be protected by access rules. The application should keep loading, successful response, empty result, and service failure as distinct states. An unavailable request must not appear as a valid price, and previously retrieved records should keep their source date.

---

## Chapter 9: RESULTS AND DISCUSSION

### 9.1 Prototype Screens
The supplied project screenshots show the AgriConnect dashboard, the market prices screen, and the prediction interface. They show the planned mobile workflow. Displayed sample values are interface examples; on their own they prove neither a current live feed nor forecast accuracy.

*Figure 9.1: Dashboard, market-price, and price-estimation screens from the project materials.*

### 9.2 Testing and Validation
The review materials report a debug build installed on an Android emulator and a walkthrough of the sign-in, dashboard, market, crop, forecast, alerts, and chat-related screens; they also report a passing smoke test. That evidence confirms basic demonstrability only. It is not a complete system test or an accuracy study.

| Test area | Expected behavior | Evidence/status |
| :--- | :--- | :--- |
| Navigation | Open core feature screens from the mobile interface | Review walkthrough reported in project presentation. |
| Market query | Show records returned for chosen filters | Market screen and Supabase path implemented; verify using the target project. |
| Empty data | Show an empty state rather than a fabricated zero | Feature-specific states exist; test each integration/configuration. |
| Forecast | Return selected horizon and range when valid rows exist | Endpoint implemented; accuracy not established. |
| Crop ranking | Rank profiles from selected inputs | Weighted scoring endpoint implemented. |
| OAuth | Complete Google sign-in on configured platforms | Requires matching OAuth clients, package/signing fingerprints, redirect URLs, and provider settings. |

*Table 9.1: Validation status based on implementation and supplied review evidence.*

#### 9.2.1 Validation Strategy
Validation has four levels. Unit checks cover small calculations and parsers: price normalization, score weights, percentage change, alert boundaries. Service checks cover request fields, database reads, response schemas, and failure handling in Flask and Node routes. Integration checks follow the whole path from the external market API through the server and Supabase to the Flutter screen. User checks ask whether intended users can complete tasks and read the screen correctly. Evidence from one level does not replace evidence from another.

For market synchronization, a controlled test should use a known response holding valid, missing, malformed, and duplicate records. Valid records should be normalized, repeated imports should not duplicate them, and invalid rows should be counted or logged with a reason. For filters, compare each commodity and geography query against independently inspected Supabase rows. For estimates, verify no rows, one date, two dates, a flat sequence, rising and falling sequences, duplicate records, missing modal values, and each supported horizon using fixed inputs. For crop ranking, calculate weighted scores by hand and confirm the output order. For Profit Advisor, test values below, at, and above every configured threshold, plus invalid base prices. For alerts, test exact boundaries, inactive alerts, commodity mismatch, unavailable prices, and repeated refreshes. For listings and chat, verify access as an owner, as a participant, and as an unrelated account under deployed row-level security policies.

Authentication must be validated separately on Android and web. Android checks should use the actual application package and signing certificate fingerprint for the build. Web checks should use the registered web client and allowed redirect URI. Supabase provider settings, Google OAuth client IDs, redirect URLs, and allowed origins must agree. A passing test on one platform does not establish that the other works. Network tests should cover slow responses, timeouts, no connectivity, expired credentials, provider errors, and database permission errors. In every case the screen should tell failure apart from an empty successful result, and it must not label an old value as newly observed.

#### 9.2.2 Test Case Matrix

| ID | Area | Test input or action | Expected check |
| :--- | :--- | :--- | :--- |
| T01 | Market sync | Valid provider record | Fields map correctly; source observation date is retained. |
| T02 | Market sync | Same valid record imported twice | Upsert leaves one logical record. |
| T03 | Market sync | Missing market or malformed price | Invalid row is rejected or recorded; no zero placeholder. |
| T04 | Market filter | Select commodity and state | Only matching records and consistent units display. |
| T05 | Estimate | No matching records | No fabricated forecast is returned. |
| T06 | Estimate | One unique observation date | Flat reference behavior is identified as low-evidence. |
| T07 | Estimate | Several dated observations | Output follows the active capped-trend calculation. |
| T08 | Estimate | Choose each supported horizon | Series length and labels match the selection. |
| T09 | Crop rules | Hand-calculated crop profiles | Ranking agrees with configured weighted score. |
| T10 | Profit rule | Changes below, at, above thresholds | Recommendation follows each boundary rule. |
| T11 | Alert | Price at configured threshold | Inclusive/exclusive comparison is consistent. |
| T12 | Authorization | Unrelated account reads private row | Database policy denies unauthorized access. |
| T13 | OAuth Android | Correct package and signing fingerprint | Google flow returns to app and creates session. |
| T14 | OAuth web | Correct web client and redirect | Browser returns to allowed route and creates session. |
| T15 | Network | Timeout or provider unavailable | Loading ends; failure differs from empty; retry remains possible. |
| T16 | Usability | Participant completes market comparison | Task completion, errors, and interpretation are recorded. |

*Table 9.2: Reproducible test matrix. These cases are a plan; record actual results after execution.*

#### 9.2.3 Validation Evidence and Reporting
Each executed test should record its ID, build and version, device or browser, environment, configuration, inputs, expected and observed results, pass or fail status, and evidence reference. Defects should get a severity and be retested after a fix. The supplied Review 2 presentation reports an emulator walkthrough and smoke-test activity. That confirms basic demonstrability only. We do not invent per-case pass results where no execution evidence has been supplied. The matrix above is a reproducible plan, not a claim that every case has passed.

#### 9.2.4 Forecast Accuracy Validation
Forecast evaluation needs observations that were not used to fit the estimate. Sort records by observation date, pick a historical cutoff, compute predictions using only dates before that cutoff, and compare each forecast with its actual value at the target horizon. Repeat over several cutoffs and, where possible, over multiple commodities and markets. Report the number of forecasts, the date range, missing-value handling, and the horizon, and include a naive last-observation baseline. Mean absolute error (MAE) is average absolute error in price units; root mean squared error (RMSE) gives greater weight to large errors; mean absolute percentage error (MAPE) expresses error relative to actual values but is undefined at zero and unstable near zero. No chronological holdout results are documented yet, so the report makes no accuracy-percentage claim.

#### 9.2.5 User, Security, and Operational Validation
A usability session should recruit participants who represent intended users, with consent. Give each participant tasks without explaining the controls: find a local price, compare market cards, identify the source context, request a crop recommendation, and explain the selling advice. Record completion, time, wrong turns, help requests, and comments. Ask whether the participant can tell observed records from estimates. An exploratory session can surface usability issues; it cannot prove broad adoption or improved income.

Public deployment requires inspection of row-level security for user-owned tables, absence of service-role credentials in the client, and server routes that validate inputs and protect privileged writes. Secrets belong in environment variables, and production redirect domains should use HTTPS. Record sync timestamps, row counts, provider response codes, database write outcomes, and alert-delivery configuration in operational checks. An empty result then stays distinguishable from a failed integration.

### 9.3 Usefulness, Interpretation, and Responsible Use
The prototype works as an integrated demonstration of how market records and transparent rules can be made accessible through a mobile workflow. In one application a user can review stored prices, explore a simple estimate, compare a crop profile, and inspect a threshold-based selling suggestion. For an evaluator, the modules give a basis for examining data flow, API integration, mobile interaction, database design, and error handling.

The interface must not imply that an estimate is an observed future market price. Decisions should weigh the source context, current local offers, and the farmer's own costs. Crop suitability should be treated as initial screening, pending local expert review. The activity screen should be read as record coverage or price activity, not buyer demand. A polished chart or percentage does not make the underlying evidence stronger.

### 9.4 Implementation Status and Remaining Work
AgriConnect is a self-funded academic prototype. The mobile screens, core data model, service paths, and deterministic calculations are in the repository, and the supplied review material provides a walkthrough and smoke-test evidence. Work that remains includes verifying platform-specific OAuth configuration, confirming target Supabase policies and credentials, measuring synchronization in its deployed environment, running the full test matrix, gathering user feedback, and evaluating forecasts. A completion percentage should not be reported as measured unless we define a task inventory and count completed against total tasks consistently.

### 9.5 Performance Metrics and Accuracy
This report gives no measured forecast accuracy. A defensible MAPE or RMSE needs a dated, representative dataset, a time-ordered holdout, saved predictions, and reproducible calculations. The confidence label and uncertainty interval currently come from heuristics and should not be read as calibrated statistical confidence. Future evaluation should compare the active method with a naive last-value baseline and report MAE, RMSE, and MAPE where actual prices are nonzero.

### 9.6 Project Stage and Funding
The current stage is a mobile prototype with feature screens, Supabase integration paths, a Python decision service, and emulator demonstration evidence. Work remains to verify deployment settings and data freshness, to test each flow end to end, and to evaluate the estimates and recommendations. The project is self-funded to date, and the supplied materials report no external funding.

### 9.7 Limitations
The market feed is not guaranteed to update continuously. Synchronization depends on external publication, API credentials, server configuration, and connectivity. The active forecast is a capped linear extrapolation, while saved ARIMA artifacts are offline training outputs generated from synthetic history and are not used by the active endpoint. Crop scoring is rule-based, profit advice omits farm costs, demand is a market-activity proxy, and sample buyer entries are not verified transactions.

### 9.8 Risks and Mitigation
Stale or incomplete observations can mislead users, so mitigation requires preserving provenance, validating fields during ingestion, and monitoring synchronization. Forecast extrapolation may be unreliable during volatile periods; it should be labelled as an estimate and evaluated on chronological holdout data before any accuracy claim. Crop profiles require review by local agronomy experts before field use. Misconfigured access policies can expose user records, so database policies and platform sign-in settings require deployment review. These actions are part of the work still to come; they are not claims that every risk has already been eliminated.

---

## Chapter 10: CONCLUSION AND FUTURE WORK

AgriConnect brings market browsing, price estimation, crop suitability, selling advice, market activity, analytics, alerts, and farmer-buyer communication together in a mobile-first prototype. It shows how a Flutter client, Supabase data services, and a Python API can be combined around the workflows a farmer actually uses. The system is self-funded and at the prototype and integration-validation stage.

### 10.1 Conclusion
The project brings together a mobile interface, a market observation data path, a structured database, and deterministic decision-support calculations. The market module helps users filter and compare the available records. The active estimate calculates a short-horizon extrapolation from recent modal prices. Crop recommendation ranks configured profiles through weighted matching. Profit Advisor applies a threshold rule to projected price changes. Activity and analytics summarize the market records available to the query, while alerts and communication round out the supporting workflows. That scope makes AgriConnect a useful EPICS integration prototype and a starting point for further evaluation.

We have kept implementation status apart from evidence of effectiveness. The active forecast is not the offline ARIMA experiment, and no chronological accuracy result is reported. The crop score is not the probability of a successful harvest. Displayed ROI is not net profit. Market-record activity is not measured buyer demand. The supplied emulator walkthrough and smoke test show that a workflow can be demonstrated, but further integration, security, usability, and data-quality validation is required before the app could be relied on for field decisions.

### 10.2 Future Scope

#### 10.2.1 Reliable Market Data Pipeline
The next stage should deploy the synchronization route in a controlled server environment with protected API credentials, scheduled execution, pagination, retries, rate-limit handling, and clear run logs. Each run should keep the source observation date separate from fetch time, report accepted and rejected row counts, and alert maintainers when the external provider or a database write fails. Commodity aliases, units, and geography names should be normalized through an auditable mapping. Freshness should be measured from source observations, not implied by a screen refresh.

#### 10.2.2 Forecast Evaluation and Model Improvement
The active capped linear trend should first be evaluated against a naive last-value baseline using chronological holdouts. Evaluation can then compare ARIMA and suitable regression or ensemble alternatives, but only with real, dated observations and no temporal leakage. Metrics should be reported by commodity, market, horizon, and test period. Prediction intervals should be calibrated empirically. Weather, arrivals, seasonal calendars, and policy variables may be considered if reliable aligned data becomes available. The offline synthetic ARIMA experiment should not stand in for this process.

#### 10.2.3 Agronomic Review and Crop Advisory
Crop profiles should be documented with sources, units, regional applicability, and review dates, then checked with local agricultural experts. Future inputs could include soil $\text{pH}$ and nutrient measurements, irrigation availability, farm size, seed varieties, weather forecasts, and pest information. New inputs should be added only when the app can explain their meaning and maintain data quality. A supervised model could be studied after assembling an appropriate labelled dataset and comparing its performance with the current transparent rule baseline.

#### 10.2.4 Economic Decision Support
Profit Advisor can evolve from projected price change to a user-specific margin estimate by asking for costs such as production, storage, transport, fees, and expected quantity. Those values would need clear units and optional defaults, and the output should show its assumptions. A recommendation should include uncertainty and alternative market offers. Any ROI claim should rest on a defined investment and cost denominator and on actual outcomes, not on price change alone.

#### 10.2.5 Verified Marketplace and Communication Safety
Buyer listings could be extended with identity checks, listing expiration, stock confirmation, contact preferences, moderation, reporting, and dispute pathways. Messaging should use access control, abuse reporting, and a clear data-retention policy. Any transaction or payment feature would require a separate security, privacy, and legal review before implementation. We do not claim these capabilities as complete today.

#### 10.2.6 Usability, Localization, and Accessibility
Future field studies should include farmers with different devices, literacy levels, regions, and language preferences. Translate the full workflow, test screen readers and font scaling, simplify technical terms, and evaluate speech input in realistic environments. Measure task completion and comprehension, not visual approval alone. Feedback should feed repeated design iterations.

#### 10.2.7 Deployment, Monitoring, and Impact Evaluation
A production-oriented version would require managed backend deployment, secure secret rotation, backups, migration management, monitoring, crash reporting, support procedures, and documented recovery steps. A pilot should define adoption, usability, data freshness, forecast error, and decision-support outcomes before any collection. To study farm impact, we would need an ethical evaluation design, a suitable comparison group or baseline, adequate time across a farming cycle, consent, and independently measured outcomes. The current prototype has not run such an impact study.

### 10.3 Final Statement
AgriConnect is a starting point for an agricultural information and decision-support application. Its value at the current stage is the integrated, mobile-first workflow and the chance to validate its data and calculations with real users. Completing the proposed future work would move it from an academic prototype that can be demonstrated toward a more dependable, field-oriented service.

---

## REFERENCES
[1] Ali, Z., Muhammad, A., Lee, N., Waqar, M., and Lee, S. W. (2025). Artificial intelligence for sustainable agriculture: A comprehensive review of AI-driven technologies in crop production. *Sustainability*, 17(5), 2281. https://doi.org/10.3390/su17052281  
[2] Kiran, P. S., Abhinaya, G., Sruti, S., and Padhy, N. (2024). A machine learning-enabled system for crop recommendation. *Engineering Proceedings*, 67(1), 51. https://doi.org/10.3390/engproc2024067051  
[3] Bouni, M., Hssina, B., Douzi, K., and Douzi, S. (2024). Integrated IoT approaches for crop recommendation and yield-prediction using machine-learning. *IoT*, 5(4), 634-649. https://doi.org/10.3390/iot5040028  
[4] Sun, F., Meng, X., Zhang, Y., Wang, Y., Jiang, H., and Liu, P. (2023). Agricultural product price forecasting methods: A review. *Agriculture*, 13(9), 1671. https://doi.org/10.3390/agriculture13091671  
[5] Theofilou, A., Nastis, S. A., Michailidis, A., Bournaris, T., and Mattas, K. (2025). Predicting prices of staple crops using machine learning: A systematic review of studies on wheat, corn, and rice. *Sustainability*, 17(12), 5456. https://doi.org/10.3390/su17125456  
[6] Zhang, N., An, Q., Zhang, S., and Ma, H. (2025). Price prediction for fresh agricultural products based on a boosting ensemble algorithm. *Mathematics*, 13(1), 71. https://doi.org/10.3390/math13010071  
[7] Li, B., and Lian, Y. (2025). A forecasting approach for wholesale market agricultural product prices based on combined residual correction. *Applied Sciences*, 15(10), 5575. https://doi.org/10.3390/app15105575  
[8] Wang, H., Su, C., Hou, S., Jia, M., Tang, Q., and Guo, Y. (2026). A hybrid secondary-decomposition and intelligent-optimization framework for agricultural product price forecasting. *Sustainability*, 18(4), 2057. https://doi.org/10.3390/su18042057  
[9] Senapaty, M. K., Ray, A., and Padhy, N. (2023). IoT-enabled soil nutrient analysis and crop recommendation model for precision agriculture. *Computers*, 12(3), 61. https://doi.org/10.3390/computers12030061  
[10] Lahza, H., Kumar, K. R. N., Sreenivasa, B. R., Shawly, T., Alsheikhy, A. A., Hiremath, A. K., and Lahza, H. F. M. (2023). Optimization of crop recommendations using novel machine learning techniques. *Sustainability*, 15(11), 8836. https://doi.org/10.3390/su15118836  
[11] Vidhya, K., George, S., Suresh, P., Brindha, D., and Jebaseeli, T. J. (2023). Agricultural farm production model for smart crop yield recommendations using machine learning techniques. *Engineering Proceedings*, 59(1), 20. https://doi.org/10.3390/engproc2023059020  
[12] Senapaty, M. K., Ray, A., and Padhy, N. (2024). A decision support system for crop recommendation using machine learning classification algorithms. *Agriculture*, 14(8), 1256. https://doi.org/10.3390/agriculture14081256  
[13] Government of India, Open Government Data Platform. Agmarknet market-price resource, API resource identifier 9ef84268-d588-465a-a308-a864a43d0070. https://www.data.gov.in/  
[14] Flutter documentation. https://docs.flutter.dev/  
[15] Supabase documentation: Auth, Flutter client, and PostgreSQL. https://supabase.com/docs  
[16] Flask documentation. https://flask.palletsprojects.com/  

---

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
