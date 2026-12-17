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
* **Agricultural market intelligence:** Organized access to commodity prices and market information that can support a farmer's selling decision.
* **Mobile application:** A phone-oriented interface through which users navigate information and services. AgriConnect is built with Flutter and Dart.
* **Backend and database:** Supabase Auth manages identity and its PostgreSQL service stores structured application records. The app uses configured Supabase access to query market and user-related data.
* **Forecasting:** A statistical extrapolation from observations. The active forecast implementation uses a linear trend and heuristic interval; it is not the offline ARIMA artifact.
* **Crop suitability:** A rules-based score comparing selected farm conditions with crop profiles. Its match score is not a measured probability of yield.

### 1.2 Motivation
Prices vary by commodity, market, and observation date. Farmers can have difficulty comparing mandis and finding relevant information quickly. Separate tools for market discovery, crop planning, selling decisions, and communication also create friction. A mobile-first workflow can bring those functions together and make the available information easier to review.

### 1.3 Problem Statement
Farmers need accessible local market information and decision support, but the information may be distributed across sources and may not be presented in a simple, farmer-oriented workflow. AgriConnect addresses this access problem through an integrated app while recognizing that recommendations are only as dependable as their underlying data and validation.

### 1.4 Scope and Objectives
The objectives are to develop a mobile app; connect selected screens to Supabase and a Python service; provide commodity/location filters, price estimates, crop-ranking, activity summaries, alerts, and communication screens; and demonstrate the integrated prototype. This academic project does not execute transactions, verify all buyers, measure net farm profit, or replace professional agronomic guidance. The mobile layout can be demonstrated on a laptop using an emulator or a narrow browser viewport.

### 1.5 Intended Users and Use Context
The primary intended user is a farmer who wants to compare available mandi prices and review planning information on a phone. A user can open the dashboard, filter market records by commodity and region, and then consult the estimate or crop-advisory screens. Buyers may use listing and communication functions when those functions are configured. A guide or evaluator can inspect the phone-first workflow on an Android emulator or in a narrow laptop window. These roles describe intended use; they do not imply that every account or buyer identity has been independently verified.

### 1.6 Expected Benefits
The expected benefit is reducing the effort required to move between separate information screens. Market cards make price ranges easier to scan; prediction and profit modules turn stored observations into planning estimates; crop ranking gathers selected farm conditions in one place. These benefits should ultimately be assessed through usability sessions and field feedback rather than assumed from the presence of screens alone.

### 1.7 Significance of the Project
AgriConnect addresses an information-access problem through a mobile-first interface that groups several related tasks. The project combines a market-data source, a structured database, a mobile client, and decision-support calculations. Its academic significance is the integration and evaluation of these components in a farmer-oriented context. The project does not claim to invent a new forecasting algorithm or establish that technology alone resolves market access challenges. It provides a prototype that makes relevant workflows available for demonstration and further study.

### 1.8 Assumptions and Constraints
The application assumes that users can access an Android device or a laptop emulator, that backend configuration is available, and that source records contain fields that can be mapped to the application schema. Connectivity and source publication are not guaranteed. Market rows may differ in observation date, geography, unit, or completeness. The current recommendation profiles are simplified, and the current forecast uses a short historical window. These assumptions shape what the displayed results can mean and must be considered when evaluating the prototype.

---

## Chapter 2: LITERATURE REVIEW

Agricultural decision-support research has explored market-price time series, mobile advisory interfaces, and crop recommendations based on environmental data. Prior work commonly evaluates models using historical datasets and metrics such as MAE, RMSE, or MAPE. Such results depend on data coverage, the test split, and the specific model; they cannot be transferred to AgriConnect without an independent evaluation.

### 2.1 Price Forecasting Approaches
Classical time-series methods such as ARIMA model temporal dependence and can provide baselines for price series. Regression and ensemble approaches can capture other patterns, but require suitable training data and careful time-ordered evaluation. AgriConnect's repository includes an ARIMA training experiment built from synthetic history generated from seeded anchors. The runtime endpoint currently uses a simpler capped linear trend. This design is easy to inspect and demonstrate, but requires validation against real held-out observations before its accuracy can be stated. Price forecasting literature offers no single method that performs best for every commodity, location, and horizon. A model's usefulness depends on the frequency and quality of observations, market coverage, seasonality, missing values, and how the evaluation period is selected. A naive last-observation forecast is a useful benchmark because many price series exhibit short-term persistence. Statistical methods such as ARIMA describe autocorrelation after differencing a non-stationary series, while volatility extensions such as GARCH model changing variance. Machine-learning regressors can incorporate external variables, but need aligned weather, arrivals, policy, and calendar information. Deep-learning models need much larger, consistently sampled datasets and careful validation. These findings support an incremental approach: start with transparent baselines, preserve chronological order, and test whether complexity improves out-of-time performance. The reviewed studies compare methods under specific datasets, commodities, and evaluation periods. Such outcomes do not directly establish the quality of AgriConnect's estimate, because its runtime input history, markets, dates, commodity coverage, and forecasting horizon differ. Their methodological relevance is that evaluation must be commodity- and horizon-specific and include a baseline.

### 2.2 Review of the Twelve Papers in EPICS Review 2
The following review follows the twelve papers listed in the team's Review 2 presentation. Their reported approaches are used to position AgriConnect's design; their results are not presented as results of this project. The literature contains broader inputs and more extensive validation than the current prototype. AgriConnect has not reproduced the cited models or datasets unless explicitly stated in the implementation sections.

#### 2.2.1 Artificial Intelligence for Sustainable Agriculture
Ali et al. review artificial-intelligence methods used in crop production and sustainable agriculture [1]. The paper provides a broad context for applying AI to agricultural planning, including data-driven methods and the practical conditions needed to move from an algorithm to a useful farm tool. For AgriConnect, its value is architectural: decision support is most useful when the data collection, recommendation, and user interface are considered together. The current app is narrower than a full sustainable agriculture platform. It does not monitor sensors, control irrigation, or measure yield outcomes. The review therefore motivates future integration while keeping present project claims appropriately bounded.

#### 2.2.2 Machine-Learning-Enabled Crop Recommendation
Kiran et al. study a machine-learning-enabled system for crop recommendation [2]. Crop-advisory systems commonly map soil and environmental inputs to crop labels, using a labelled dataset and a classifier. AgriConnect's crop module uses a weighted profile match rather than the paper's trained classification approach. This distinction is important: a percentage-like match shown by the app indicates how many configured rules match, not a learned probability or measured classification accuracy. A future comparison could implement a supervised model only after confirming a representative, documented dataset and obtaining domain review for the feature definitions.

#### 2.2.3 IoT Approaches for Crop Recommendation and Yield Prediction
Bouni et al. consider IoT-enabled crop recommendation and yield prediction [3]. Sensor-assisted methods can provide more frequent, field-specific soil and environmental measurements than manually entered categories. AgriConnect currently asks the user for selected soil, season, and rainfall categories; it does not connect a soil sensor or generate yield predictions. The paper helps identify a future extension path: integrate validated local measurements, ensure units and sensor calibration are handled, and then test whether those measurements improve the recommendation beyond the current transparent rule profile.

#### 2.2.4 Agricultural Product Price-Forecasting Methods
Sun et al. review approaches to agricultural product price forecasting [4]. The review underscores that forecasting is an evaluation problem as well as a modelling problem. Time-series methods, machine learning, and hybrid systems should be compared on consistent data splits and suitable baselines. AgriConnect uses a simpler linear extrapolation in its active endpoint, and the repository's offline ARIMA experiment is not that active runtime method. The review motivates documenting this distinction and evaluating the active method with out-of-time observations before reporting its accuracy.

#### 2.2.5 Staple-Crop Price Forecasting Review
Theofilou et al. systematically review machine-learning price-prediction studies for staple crops [5]. The commodity-specific framing is relevant because price patterns differ by crop, market, season, and observation interval. AgriConnect offers several commodity choices, but its current endpoint applies a common simple fitting procedure rather than separately validated models for each crop. Any future model selection should therefore be performed per commodity or justified with pooled evaluation, and the reporting should identify which markets and dates are represented.

#### 2.2.6 Boosting for Fresh Agricultural Product Prices
Zhang et al. examine boosting-ensemble methods for fresh agricultural product price prediction [6]. Ensemble methods may capture nonlinear feature interactions, but they require suitable training examples and a test strategy that respects time. AgriConnect does not currently train or deploy a boosting model for its live estimate. The paper is useful as a possible baseline for later experimentation if additional predictors and adequately sampled market histories become available. It does not establish that a boosting model would outperform the current baseline on AgriConnect's data.

#### 2.2.7 Wholesale-Price Forecasting with Residual Correction
Li and Lian present a forecasting approach for wholesale agricultural product prices using combined residual correction [7]. Residual modelling addresses systematic errors left after an initial forecast. For AgriConnect, this suggests a research question rather than an immediate feature: do forecast residuals show repeatable structure after the simple trend baseline, and does correcting them improve a chronological test set? That question cannot be answered with one stored snapshot or synthetic training series. The runtime should first retain prediction/actual pairs with dates and a stable evaluation protocol.

#### 2.2.8 Hybrid Decomposition and Optimization Framework
Wang et al. describe a hybrid secondary-decomposition and intelligent-optimization framework for agricultural price forecasting [8]. Hybrid models can decompose complex signals and combine specialized predictors, but their added stages also increase data, tuning, and maintenance requirements. AgriConnect's current project goal is a working integrated prototype, so the deployed linear estimate is intentionally easier to inspect. This paper provides context for a later model study after reliable time series have been accumulated and a simple baseline has been measured.

#### 2.2.9 IoT Soil Nutrient Analysis and Crop Recommendation
Senapaty et al. discuss IoT-enabled soil nutrient analysis and crop recommendation [9]. Their focus on NPK and soil properties highlights the gap between a small set of user-selected soil categories and measured soil chemistry. AgriConnect does not read nutrient sensors or ask for a lab soil report in the current recommendation flow. The paper motivates a future enhancement to accept tested $\text{pH}$/NPK values with units and quality checks, but agricultural expertise would still be needed to verify the profiles and explain the advice.

#### 2.2.10 Optimization of Crop Recommendations
Lahza et al. explore optimization techniques for crop recommendations [10]. Hyperparameter search and optimized classifiers can improve a model within its experiment, but optimization does not remove the need for representative labels or field validation. AgriConnect presently uses explicit weighted matching rules. The comparison suggests a disciplined future experiment: freeze a rule baseline, define an approved dataset, separate training and chronological or regional evaluation data as appropriate, and compare useful metrics without describing a rule match score as model accuracy.

#### 2.2.11 Smart Agricultural Production and Yield Recommendations
Vidhya et al. discuss an agricultural farm-production model for smart crop-yield recommendations [11]. Production decisions involve interacting factors such as crop selection, available resources, weather, and expected yield. AgriConnect covers a smaller decision-support scope: market information, price estimation, crop suitability rules, and selling advice. It does not optimize a whole farm plan or predict yield. The paper helps define the boundary of the current system and points to future work that would need more structured farm inputs and domain-reviewed constraints.

#### 2.2.12 Decision Support for Crop Recommendation
Senapaty et al. present a decision-support system for crop recommendation using machine-learning classification algorithms [12]. The paper's decision-support framing is close to AgriConnect's user-facing aim: convert technical calculations into an actionable interface. The implementation methods differ, and the current app's crop score must be interpreted as a rules match. The most useful lesson for this project is to report the decision path clearly, show the inputs used, and make the recommendation understandable to users and evaluators.

#### 2.2.13 Synthesis and Relevance to AgriConnect
Across the twelve works, three themes emerge. First, forecast quality depends on having a sufficiently long and trustworthy sequence of dated market observations. Second, crop recommendations can be based on explicit rules or learned classifiers, but the method and input coverage must be stated accurately. Third, advanced models, sensors, and hybrid pipelines add operational complexity and should be justified by measured benefit over a simpler baseline. AgriConnect follows a staged prototype path: preserve source observations; present market cards; use transparent rules for crop suitability; apply a capped trend estimate at runtime; and treat advanced forecasting and sensor integration as future evaluation work. The literature does not supply a project accuracy figure or prove that AgriConnect improves farmer income.

### 2.3 Crop Advisory Approaches
Published crop-recommendation systems often use soil nutrients, $\text{pH}$, rainfall, temperature, and supervised classifiers. The present prototype accepts a smaller set of inputs and uses a transparent weighted rule score. This improves explainability for a demonstration but is not equivalent to a trained classifier or a validated agronomic recommendation. A rule-based adviser and a machine-learning classifier solve related but different tasks. A classifier learns decision boundaries from labelled examples; its output depends on the coverage and quality of its training labels. A rule-based system applies explicit thresholds or matching conditions. The latter is easier to explain and audit, but its result is only as sound as the profiles and thresholds supplied by the team. A crop score of 100 percent in this interface means all implemented rule factors matched, not a 100 percent chance of yield success. Research on crop recommendation frequently uses nutrient values and soil $\text{pH}$ in addition to weather variables. AgriConnect's current screen asks for a more limited input set, so it cannot claim an equivalent evidence base. The next version should obtain locally appropriate profiles and review them with agricultural specialists.

### 2.4 Identified Gap and Project Contribution
The project focuses on combining market-price access, forecast display, crop suitability, selling advice, and farmer-buyer communication in one mobile workflow. The contribution is an integrated prototype and its data/service flow, not a claim of new forecasting accuracy. The next research step is to obtain validated, dated data and compare the active method with a baseline using a chronological holdout. The design literature also distinguishes a useful prototype from an evaluated service. A screen can demonstrate information hierarchy and a workflow, whereas a field deployment requires operational data quality, uptime, security, usability, and impact evidence. The project therefore treats the current application as a decision-support prototype. Its contribution is the integration of these farmer-oriented modules and the exploration of a data path from an open market dataset to mobile views. The current implementation does not yet establish an economic impact on farm income. A future impact study would need participant consent, a comparison design, and measurements collected over a suitable farming period.

### 2.5 Comparison of Approaches
Table 2.1 compares the methods discussed in the literature with the current prototype. The table describes design differences rather than ranking methods by accuracy.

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
The reviewed research informs design choices at different levels. Work on market-price forecasting motivates keeping observations ordered by date, separating training history from evaluation history, and comparing a model with a simple baseline. Crop recommendation research motivates collecting meaningful environmental inputs and making the decision path inspectable. IoT-based studies identify a possible future source of field-specific measurements, but sensors are not part of the present prototype. Research using boosting, residual correction, decomposition, and deep learning offers candidates for later experiments; these methods should not be inserted simply because they are more complex. They require consistent observations and an evaluation that demonstrates improvement for the commodities and markets AgriConnect serves.

Table 2.2 summarizes how the team's twelve references connect to the implemented prototype. The mapping is interpretive: it does not mean that AgriConnect reproduced the cited paper's model or dataset.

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
AgriConnect was developed as an iterative, user-centred software prototype. The team first identified farmer information tasks from project discussions and the exploratory interviews reported in the Review 2 material. These tasks were converted into feature requirements and a mobile-first screen design. The team then separated the application into a Flutter client, data and authentication services, a market-data synchronization path, and calculation endpoints. Modules were implemented and integrated incrementally so that screens could be demonstrated before every external service was fully operational. Feedback from review walkthroughs was used to refine the interface and identify configuration and data-quality issues.

The work has two related methods. The software-engineering method defines how the system is designed and implemented. The analytical method defines how records are transformed into a displayed estimate, crop ranking, activity summary, or advisory. Keeping these methods distinct prevents a user-interface demonstration from being confused with a model evaluation. The first shows that a workflow can be operated; the second asks whether the data and calculation produce dependable results.

### 3.2 Problem-to-Requirement Method
The team translated the project problem into observable user tasks. A farmer needs to locate a crop and region, compare available market prices, and understand whether the value is an observed record or a calculated estimate. A farmer considering a new crop needs a way to enter basic farm conditions and review matching crop profiles. A user who wants to communicate needs a listing or conversation interface. These tasks led to requirements for filtering, clear units, visible source metadata, explainable recommendation inputs, distinct loading and empty states, and navigation among modules.

Requirements were grouped as functional (what the app lets a user do), quality-related (how it should behave), and operational (what configuration is needed to run it). This classification is useful for validation: a functional check can confirm that a filter changes the results, while an operational check confirms that a service URL, API key, redirect, or database policy is configured. A requirement is not considered validated merely because a corresponding button is visible.

### 3.3 Market Data Acquisition and Preparation
The principal external input is the Agmarknet market-price resource exposed through data.gov.in. A configured server-side route requests a bounded set of records. The route maps provider fields to the application's market-price schema, parses dates and numeric prices, rejects incomplete records, and writes accepted records to Supabase in batches using an upsert strategy. The database then serves the mobile client and calculation service. A source observation date is retained as provenance; the fetch time and user-interface refresh time are separate operational timestamps.

The dataset used by the application is one external market-price resource. The several Supabase tables are not several independent external datasets: they are structured application tables for market observations, profiles, listings, alerts, conversations, messages, and prediction records. The project repository also contains an offline ARIMA training experiment using generated synthetic price histories. Those synthetic histories are not the production market dataset and do not establish real-market model performance.

Data preparation should be repeatable. Each sync run should record the request window, provider response, number of received rows, number accepted, number rejected, and number written. Stable natural keys should make a repeated import idempotent. Validation should verify required identity fields, normalizable dates, parseable prices, expected units, and plausible min/modal/max relationships when the source definition supports those checks. Unknown commodity spellings should be preserved or mapped through a controlled alias table rather than silently discarded. Errors should be reported by stage so an API failure can be distinguished from a database write failure.

### 3.4 Price Estimation Method
For a selected commodity, the current service reads up to 500 recent rows, initially constrained by state and with a wider-state fallback when necessary. It groups modal-price records by observation date and computes a daily mean. At most 30 date groups are used by the active estimator. With at least two dates, a first-degree polynomial is fit to the date-price pairs; its proportional slope is capped at plus or minus two percent per day. The service projects the last reference price forward for the requested horizon and derives a widening interval from recent variability. With only one usable date, the response is a flat reference estimate and carries low confidence rather than an evidence-based trend.

This procedure is deterministic for fixed records and settings. It is not ARIMA, not a learned deep-learning model, and not the saved offline ARIMA artifact. It does not model seasonality, arrivals, weather, policy changes, transport constraints, or market-specific structural breaks. Its interval is a heuristic uncertainty band rather than a statistically calibrated prediction interval. The screen's horizon controls the number of points returned; it does not create additional observed data.

### 3.5 Crop Suitability Method
The crop service evaluates configured crop profiles against soil, temperature, rainfall, and season selections. The implemented weights are 0.35 for soil, 0.25 for temperature, 0.25 for rainfall, and 0.15 for season. Each selected factor contributes its configured match value, after which crop profiles are sorted by descending total and the leading results are returned with basic crop information. This is a deterministic rule-based ranking. It has no training stage, labelled dataset, or learned probability. The score communicates agreement with configured profile rules only.

The method is intentionally inspectable, but its recommendations depend on the quality and local suitability of those profiles. The current inputs do not fully represent nutrient levels, $\text{pH}$, irrigation access, seed variety, pest pressure, farm size, or cost. The rules therefore support preliminary discussion and are not a replacement for agronomist advice. A validation session should check whether input labels are understood and whether the returned reasons correspond to the selected conditions.

### 3.6 Profit Advisor and Activity Methods
Profit Advisor consumes a reference price and projected values from the estimate service. It computes percentage changes at configured horizons, then applies fixed thresholds to choose a sell-now or hold recommendation. The displayed percentage is a projected price change and excludes cultivation, storage, transport, market fees, spoilage, and financing costs. Because the project has not modelled those expenses, the displayed ROI is not net profit or an assured investment return.

The demand screen summarizes the count and distribution of market records and price activity available to the query. It does not receive a complete buyer-order, purchase, inventory, or transaction feed. Consequently, its values are activity proxies and not measured demand. Regional comparisons need consistent filters and clearly defined denominators. A larger count can reflect more source coverage rather than higher commercial demand.

### 3.7 Methodological Boundaries
The project distinguishes an implemented feature from an evaluated outcome. Source inspection can establish that code contains a trend calculation or weighted rules. A successful API response can establish that a request returned data at that time. A UI walkthrough can establish that a user can operate a screen. None of these alone establish forecast accuracy, agricultural suitability, income improvement, continuous data freshness, or buyer trust. Those claims require separate, documented studies with suitable data and participants.

---

## Chapter 4: USES AND PRACTICAL VALUE

### 4.1 How AgriConnect Can Be Used
The primary use case is a farmer reviewing accessible market information before discussing a sale. The user selects a commodity and state, scans market cards, and compares modal values and ranges. The user may then open the estimate screen to see the output of the configured short-horizon calculation. The displayed source date and unit help the user interpret the value. A sound user workflow treats the market observation as an observed record and the estimate as a separate calculation.

A second use is preliminary crop planning. A farmer enters the location and available soil, season, and rainfall categories and reviews ranked crop profiles. The score helps structure a conversation about suitability; it should be paired with local agronomic advice before a planting decision. A third use is comparing the projected price movement with a simple selling rule through Profit Advisor. The farmer can then compare the result with actual local offers and personal costs rather than treating the rule as a guaranteed instruction.

The buyer-listing and chat modules are intended to provide a path for buyer discovery and communication. A listing should be checked for crop, quantity, location, contact permission, and freshness. Until identity and transaction safeguards are fully deployed, these functions should be treated as prototype communication features rather than a verified marketplace. Alerts can help a user notice that a configured threshold condition has been reached when relevant data is available. Analytics can help an evaluator inspect the distribution and summary of returned market rows.

### 4.2 Stakeholders and Value
Farmers are the principal intended users. Buyers are potential participants in listing and communication workflows. Agricultural extension workers or subject-matter experts may review crop profiles and explain local constraints. The project team maintains application logic, data mappings, and service configuration. A guide or evaluator can use the same workflows to inspect whether module outputs are understandable and whether the system handles absent data responsibly.

The practical value sought is reduced effort in locating and comparing information, a single entry point for related decision-support tasks, and a clearer link between a selected input and a displayed result. The current project has not measured time saved, adoption, transaction conversion, crop yield, or farmer income. These are evaluation outcomes for future work, not demonstrated benefits at this stage.

### 4.3 Laptop Demonstration of a Mobile Application
The product is designed as a mobile application, while a laptop is used for development and guide review. An Android emulator or a constrained browser viewport can present the phone-sized interface without changing the application into a desktop product. For demonstration, the evaluator can follow a repeatable scenario: sign in, open the dashboard, filter market prices, inspect an estimate, submit crop conditions, view an advisory, and inspect analytics or alerts. The demonstration should use a configured environment and avoid presenting seeded sample values as a live external update.

---

## Chapter 5: DESIGN THINKING

### 5.1 Empathize and Define
The project review materials describe farmer interviews and identify the need to find crop, price, market, and communication information with less effort. From this need, the design question is: how might a farmer review relevant market and crop guidance through an accessible mobile interface? The Review 2 material records five farmer interviews as primary research input. Interview notes are useful for identifying tasks, language preferences, and barriers, but a small set is exploratory and cannot be treated as a statistically representative survey. The design team should not report percentages from these interviews unless the response coding and denominator are documented. The need statements that informed the prototype were: quickly see a price for a familiar commodity; compare multiple markets; avoid confusing a price observation with a forecast; and reach a buyer without navigating unrelated screens. The team translated these needs into a mobile-first home dashboard and feature navigation.

### 5.2 Ideation
The team grouped features into six user needs: understand current market prices; compare locations; plan a selling horizon; assess crop suitability; receive alerts and summaries; and communicate with buyers. These needs became the market, prediction, profit, crop, demand/analytics, and chat modules.

### 5.3 Solution and Prototype
The dashboard acts as the entry point, with commodity filters and location selection reused across market features. Result cards present modal prices and market identity. Forecast and recommendation screens show selectable inputs and visual summaries. The same Flutter codebase supports mobile and laptop demonstration. The prototype is intentionally organized around the question the farmer is trying to answer rather than a list of backend services. On the market screen the question is "what price records can I compare?"; on the price estimate screen, it is "what does the configured estimator project from the stored history?"; on crop ranking, it is "which crop profiles match my selected conditions?"; on Profit Advisor, it is "how does the configured price change affect a sell-or-wait rule?" These screen-level prompts can help evaluation participants complete a task and describe where they hesitate. During a laptop demonstration, a narrow emulator viewport preserves the intended phone layout.

### 5.4 Personas and Task Scenarios
The project uses role descriptions as design tools, not as real participant identities. A farmer persona may have intermittent connectivity, prefer a familiar language, and need a quick market comparison. A buyer persona may need to identify a commodity and contact a seller. An evaluator persona needs to inspect representative workflows and understand the source and limitations of the displayed results. A typical scenario begins when a farmer selects Rice, chooses a state, checks available market cards, compares modal values, and opens an estimate. Another scenario enters soil, season, and rainfall values and reviews the ranked crop profiles. A communication scenario opens buyer listings, checks available details, and starts a message if the account and backend configuration permit. Each scenario provides observable actions and a clear completion condition for usability review.

### 5.5 Review and Challenges
The review deck records an Android emulator walkthrough and smoke-test activity. Main integration challenges include external API credentials and freshness, Supabase policies, platform-specific sign-in configuration, and handling empty or unavailable responses. A walkthrough demonstrates screens; it does not by itself validate model accuracy or end-to-end performance under all conditions.

### 5.6 Design Decisions
The interface prioritizes a small number of visible choices, reusable commodity selectors, price cards, and persistent bottom navigation. A phone-first layout is retained during laptop demonstration to preserve the intended mobile interaction. The design separates observed prices from calculated outputs and separates data access from the user interface: the client requests records and renders responses, while protected server-side services handle synchronization and calculations. The color and card system is intended to make actions and status easy to scan. A consistent commodity selector reduces the need to relearn controls between screens. The bottom navigation keeps the major destinations visible, while secondary tools remain accessible from the dashboard or feature pages. Information hierarchy places the commodity and price first, then market and geography, and then the minimum/modal/maximum values. A chart is used when a sequence or comparison is meaningful; a chart should not imply daily observations when the underlying dataset contains only one observation date. Where the data does not support a trend, the correct visual treatment is a clear reference value rather than invented variation.

### 5.7 Accessibility Considerations
The intended audience may have different levels of literacy, vision, device familiarity, and network access. Button text should accompany icons, selected states should use more than color alone, font size should remain readable, and touch targets should be large enough for a phone. Screen-reader labels should explain commodity and navigation controls. Language selection should be clear and persistent. Voice input should be described as a convenience feature whose recognition quality depends on device services, language pack availability, microphone permission, and environmental noise. Accessibility checks should include a low-end Android device and a user who is unfamiliar with the application.

---

## Chapter 6: SOFTWARE REQUIREMENTS ANALYSIS

### 6.1 Functional Requirements
1. The user can access the sign-in flow and open the farmer dashboard.
2. The user can browse market-price records and filter by commodity and state.
3. The user can request a price estimate for a selected commodity and horizon.
4. The user can submit soil, season, rainfall, and location inputs for crop ranking.
5. The user can view a selling suggestion derived from the price estimate.
6. The user can view market-activity summaries, analytics, and price alerts.
7. The user can open buyer-listing and chat screens and use available language/voice controls.

### 6.2 Non-Functional Requirements
The app should provide readable mobile layouts, consistent navigation, acceptable response time on ordinary connections, safe credential handling, and understandable loading/empty/error states. Data-dependent screens should not silently substitute missing values with zero. Sample listings and estimated results should be distinguished from verified transactions and observations.

### 6.3 System Requirements

| Category | Requirement |
| :--- | :--- |
| Software | Flutter/Dart SDK for the mobile client; Python environment for Flask service; Supabase project; internet connection for hosted services. |
| Hardware | Android phone or emulator for mobile review; laptop/desktop for development and demonstration. |
| External | Configured Supabase URL/keys, service-side secrets, and data.gov.in API key for market synchronization. |

*Table 6.1: Prototype software and hardware requirements.*

### 6.4 Technology Stack and Rationale
Flutter and Dart provide a single mobile application codebase and a consistent widget-based interface. Riverpod handles client-side state and dependencies. Supabase supplies authentication and PostgreSQL storage that can be queried under configured access policies. Python with Flask provides HTTP endpoints for calculations and ingestion support. The public Agmarknet resource is accessed through data.gov.in. This stack divides presentation, persistence, and server-side processing into understandable components for an academic prototype.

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
Flutter provides the widget framework and build tooling for a shared mobile user interface. Dart is the programming language used by the app. Reusable widgets support commodity chips, cards, navigation, and charts. The client source is organized by features such as home, market, prediction, crop recommendation, profit, demand, analytics, alerts, chat, profile, and voice. Platform plugins provide functions such as HTTP requests, local preferences, charts, speech input, and authentication. A plugin's presence in a dependency list does not by itself establish that its feature has been fully tested on every platform.

#### 6.4.2 Riverpod and Routing
Riverpod coordinates shared state and asynchronous providers used by the screens. It allows a screen to read data without embedding all backend logic in its widget tree. The router maps paths to feature screens and supports a shell layout with persistent bottom navigation. Clear provider boundaries make it easier to test filter selections, loading state, and response mapping. A provider should expose an error distinctly from an empty successful result so that the interface does not misstate the reason for missing cards.

#### 6.4.3 Supabase and PostgreSQL
Supabase combines authentication services with a hosted PostgreSQL database and client libraries. The Flutter client uses public client configuration and relies on database policies for authorized access. Server routes use protected credentials to perform privileged writes such as ingestion. PostgreSQL stores typed columns and supports filters, ordering, constraints, and relational ownership. Supabase Realtime can deliver subscribed changes where configured; the report only describes realtime behavior for screens that actually subscribe and have policies configured.

#### 6.4.4 Node.js, Express, Python, and Flask
The Node/Express server handles configured REST routes, request validation, and market synchronization. Python/Flask hosts the analytical endpoints. This split allows the app to ask one service for market records and another for calculations. The services need consistent JSON field names, explicit timeout behavior, structured error responses, and environment-based configuration. Calls between services should be authenticated where required and must not expose service credentials in the mobile bundle.

#### 6.4.5 External Data and Application Packages
The principal configured market feed is the data.gov.in resource for Agmarknet observations. The application also uses packages for HTTP, charting, localization, and platform functions. Package versions are defined in project manifests and lock files; they can change when dependencies are upgraded. This report does not claim that optional integrations such as weather or maps are active unless their key, route, and screen behavior are verified in the target environment.

### 6.5 Data Requirements and Provenance
The principal external dataset is the Agmarknet market-price resource exposed through data.gov.in. Its records describe commodity, market/location, observation date, and minimum, maximum, or modal price fields. The application database also contains operational tables for users, alerts, buyer listings, chat rooms, messages, and prediction records. These are application data structures and should not be counted as separate external training datasets. A refresh timestamp describes when the app or server last fetched data; it does not change the source observation date. The report and interface should preserve this distinction.

### 6.6 Detailed User Requirements
The market task requires the system to let a user select a commodity and geographic filter, retrieve matching stored records, and show market name, state, price range, modal price, and unit. The forecast task requires a selected commodity and supported horizon, then a response containing forecast points and context from the estimate service. The crop task requires farm-condition selections and a ranked response with profile descriptions. The Profit Advisor task consumes the forecast result and presents its threshold-based decision in terms the user can interpret. These tasks depend on valid backend configuration; the interface should not claim success when the request fails.

Supporting requirements cover registration and sign-in, user profile preferences, alert creation and status, buyer-listing entry, room-based messaging, language selection, and notification presentation where the relevant platform services are configured. Each user-owned record needs an ownership rule. Each network operation needs loading, success, empty, and error states. Each visible price must have a unit and a clear distinction between source observation and calculated output. The app should retain the phone-oriented layout during the laptop demonstration.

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
The project follows an iterative EPICS workflow: identify user needs, define scope, design screens and service boundaries, implement modules, demonstrate on emulator, and refine integration issues. Review findings can send a feature back to implementation or design. The process is iterative rather than a claim that the system has completed production validation. The workflow begins with the community problem and converts it into requirements that can be inspected. The team then develops a small vertical slice: a user selects a feature, the application obtains or calculates its data, and the result is rendered with an appropriate empty or error state. The team reviews the slice on the target screen size, corrects navigation or data mapping, and repeats. Source control keeps the code and deployment configuration changes reviewable. A build that launches is only one checkpoint; a complete release also requires integration tests, platform configuration, data provenance review, privacy safeguards, and guide approval. The lifecycle is iterative because the data provider and mobile services impose constraints that are not fully known at the mock-up stage. For example, the interface may display a date range selector, but a requested period cannot be represented as observed daily history unless the database contains records for those dates. In this case the requirement must be refined, the interface must avoid implying unsupported coverage, and the data pipeline must be improved before a trend is presented. This feedback loop prevents the report from treating an intended feature as a verified capability.

### 7.2 Use-Case Diagram
* **Farmer**
  * Browse and filter market prices
  * Request price estimate
  * Review crop suitability ranking
  * Review sell/hold advice
  * Use alerts, analytics, listings, or chat

*Figure 7.1: Representative farmer workflow through AgriConnect modules.*

### 7.3 Sequence Diagram: Market Price Request
1. Farmer selects commodity and location in the Flutter app.
2. App applies the selected filters and requests authorized market rows.
3. Supabase/PostgreSQL returns matching rows allowed by access policies.
4. App maps fields and displays market cards or an empty/error state.

*Figure 7.2: Market-price request sequence. Forecast calculations additionally call the configured Flask service.*

### 7.4 Activity Diagram: Feature Data State
* Choose feature $\rightarrow$ Request available data $\rightarrow$ Response available?
  * **Yes:** Display returned records/result
  * **No:** Display clear empty/error state

*Figure 7.3: Feature behavior when data is present or unavailable.*

### 7.5 Component and Deployment View
The Flutter client communicates with Supabase for authentication and stored data and with the Flask API for forecast and advisory calculations. The optional ingestion endpoint calls data.gov.in and writes to Supabase using server-side credentials. API keys and service-role credentials must remain server-side; they must not be embedded in the mobile app.

### 7.6 Module Boundaries
The application has a presentation layer, a state/data-access layer, a backend-storage boundary, and calculation services. Presentation widgets should not construct privileged database queries or embed third-party secrets. State providers coordinate loading and results for a screen and expose an error separately from data. Service classes translate between database or HTTP response fields and Dart model objects. The database stores observations and application records. Flask endpoints perform calculation-oriented work; Node/Express routes provide market synchronization and supporting API functions where enabled. The design should make each boundary testable without requiring every external service to be available at once.

### 7.7 Data-Access and Trust Boundaries
The mobile application is a user-controlled client, so any value shipped in it can be inspected. The Supabase anonymous client key is intended to work with row-level security and is not a substitute for table policies. Service-role credentials bypass normal user restrictions and must be kept in server secrets. Requests between services should validate inputs, apply timeouts, handle non-success HTTP responses, and avoid logging tokens or private message bodies. The Agmarknet sync endpoint is a privileged path because it writes records; its access control and input validation should be reviewed before public deployment. These boundaries guide both implementation review and testing.

### 7.8 Data Model Overview
The market-price record is the central entity. It associates a commodity with a market and geographic area, stores price-range values and units, and retains its source date and provenance. User-related records support farmer profiles and preferences. Alert records associate a user with a commodity and threshold; listing records describe an offer; chat-room and message records support conversations; prediction records can retain a requested commodity, horizon, generated values, and creation time. Keys identify rows, while timestamps and ownership relationships support ordering and access control.

---

## Chapter 8: PROPOSED SYSTEM

### 8.1 System Architecture
* **Farmer or evaluator** $\rightarrow$ **Flutter and Dart client / Riverpod state and screens**
  * Queries and reads stored prices $\rightarrow$ **Supabase Auth / PostgreSQL records**
  * Calculation request $\rightarrow$ **Python Flask estimate and rule calculations**
* **data.gov.in Agmarknet resource** $\rightarrow$ Server-side validation via **Node/Express sync route** $\rightarrow$ Validated upsert $\rightarrow$ **PostgreSQL records**

*Figure 8.1: AgriConnect components and principal data paths. External sync requires server configuration.*

### 8.2 Methodology and Data Flow
The market flow begins with a scheduled or user-triggered server request to the public Agmarknet resource. The service parses the returned observation date, commodity, market, state, and price fields, rejects invalid records, checks recency, and upserts rows into Supabase. The mobile app reads the available records and renders them by selected filters. The prediction service reads stored prices and returns estimates. If external data or credentials are unavailable, the system may show stored rows or a feature-specific fallback/empty state. The date shown by the source remains the observation date, even when the interface refreshes later. The pipeline can be understood as six stages:
1. A configured server-side job or operator requests a bounded page of records from the open data endpoint.
2. The service converts the response into a normalized internal shape.
3. It validates required identity fields and numeric values.
4. A stable record key is formed so that repeating the same synchronization updates a record instead of creating duplicates.
5. Valid records are written to PostgreSQL in batches, with errors logged for operations review.
6. The client queries the data using commodity and location filters and presents the record date and price unit.

Each stage can fail independently, so monitoring should distinguish provider failure, validation rejection, database write error, and client query error. For the estimation flow, the app sends a commodity, state, and horizon to the Flask service. The service reads stored rows, parses usable dates and prices, groups price observations by date, and computes the central estimate. It returns the projected points and metadata such as source and last observation date. The interface then renders the output. If no history is available, the correct behavior is a clear empty/error state rather than treating a placeholder as an observed or learned result.

### 8.3 Module 1: Market Price Monitoring
The market screen presents commodity, market, state/district, and minimum/modal/maximum price per quintal. The user can filter commodities and locations. The data model includes the source observation date and source label. The ingestion process and the market screen have separate responsibilities. The server obtains and normalizes external records; the screen reads the stored record set. A record identity is created from stable fields such as state, market, commodity, and normalized observation date so repeated imports can be idempotent. The display layer should preserve the minimum, modal, and maximum values as returned after validation, show a consistent unit, and avoid mixing different commodities or units in a single comparison. Filters should be applied before sorting and rendering. When an area filter has no matching rows, the screen should show an empty result rather than a default price. When rows are available but old, a source-date indicator lets the user judge freshness without changing the underlying source observation date. Important ingestion checks include verifying the expected response shape, requiring a commodity and market, normalizing date formats, parsing price values as numbers, and rejecting values that cannot be interpreted. A zero price should not be created merely because parsing failed. A failed upsert should be logged and counted separately from a successful import. These checks make the update repeatable and help explain why the database may contain fewer records than the API response. A production-ready pipeline would additionally track sync-run status, record counts, provider response codes, and the time of the last successful run.

| Field group | Purpose | Validation consideration |
| :--- | :--- | :--- |
| Record identity | Stable key for market, crop, and source date | Must be deterministic and unique for the chosen granularity |
| Geography | State, district, and market names | Normalize whitespace and preserve source spelling in provenance; Map aliases only with a documented controlled vocabulary |
| Commodity | Name of the crop/product | |
| Prices | Minimum, maximum, and modal values per unit | Parse numeric values; check ordering where the source semantics allow |
| Observation metadata | Source date and source label | Keep separate from fetch time and UI refresh time |

*Table 8.1: Market record fields and validation concerns.*

### 8.4 Module 2: Price Estimate
For a selected commodity and state, the service fetches up to 500 newest rows. If no rows exist for a selected state it retries across all states. It groups modal prices by date, averages each group, uses at most 30 dates, and fits a first-degree polynomial when at least two distinct dates exist. The daily slope rate is capped to plus or minus 2 percent. Forecast values are projected across the chosen horizon and uncertainty bounds increase with observed variability. With one observed date the estimate is flat and confidence is low. This is a heuristic estimate, not a validated prediction model. 

The implementation can be described with the following notation. Let $p_{t}$ denote the mean modal price among stored records on observation date $t$. A straight line is fit to the available date-price pairs using least squares, producing a slope $b$. The proportional daily change is:
$$r = \text{clip}\left(\frac{b}{p_{\text{last}}}, -0.02, 0.02\right)$$
where clipping limits extreme extrapolation. A projected value at horizon $h$ is:
$$\hat{p}_{h} = p_{\text{last}}(1 + r)^{h}$$
Historical adjacent observations are used to estimate a dispersion term, which widens the lower and upper bounds with horizon. The code returns an estimate-only flag when the available history is too short for a trend. These operations are deterministic for fixed input records and configuration, except that generated forecast dates depend on the service clock. This method has known limitations. A linear trend assumes recent changes continue; the cap limits rate but does not model crop seasonality, policy announcements, transportation costs, demand shocks, or differences among mandis. Grouping by date reduces multiple same-day market rows to one average and can hide spatial differences. Selecting only recent rows makes the response bounded but can omit older seasonal patterns. The uncertainty band is heuristic and is not a calibrated coverage interval. A single date cannot support a slope estimate, so a flat reference estimate should not be described as a learned forecast. These constraints should be explained wherever a chart or confidence label is shown. Validation should use time-ordered evaluation. For a chosen commodity and market, reserve the latest observations as a test period, fit on dates before the test window, generate forecasts for horizons that match the intended use, and compare with actuals. Use a naive last-value benchmark. Report the number of dates and markets, the date range, missing-data handling, and metrics such as MAE and RMSE. MAPE is undefined or unstable when actual prices are zero or near zero, so the handling rule must be stated. Repeating the evaluation across more than one time window helps identify a result that depends on a particular season.

### 8.5 Module 3: Crop Recommendation
The service ranks eight crop profiles using soil match (0.35), temperature match (0.25), rainfall match (0.25), and season match (0.15). The highest five scores are returned with crop duration, water requirement, and a reason. The implementation is rule-based and does not use a trained crop-classification model. For each crop profile $c$, the matching score can be expressed as:
$$S(c) = 0.35 I_{\text{soil}} + 0.25 I_{\text{temp}} + 0.25 I_{\text{rain}} + 0.15 I_{\text{season}}$$
where each indicator is one when the selected input falls within the configured profile and zero otherwise. The profiles are ranked in descending order of $S(c)$, and descriptive information is attached to the result. This design is explainable because the score is the sum of visible matches. The weights add to one, but the sum is not a probability. A displayed 100% means all coded conditions matched; it does not mean the crop will succeed in the field. Rule maintenance is a key responsibility. Each profile needs a source, unit, geographic relevance, and review date. Rainfall totals need a defined period; a season value should map to the local cropping calendar; soil categories need farmer-friendly definitions; and temperature range should be connected to a relevant period and location. The current interface's limited inputs mean that irrigation, soil fertility, seed variety, pest pressure, and farm economics are not represented. The application therefore supports preliminary screening, not agronomic approval. A future feedback process should record which profile was used and have a qualified reviewer approve any changed threshold.

### 8.6 Module 4: Profit Advisor
The service obtains a 14-day forecast, calculates projected price changes at day 7 and day 14, and applies fixed thresholds to choose sell now, hold 7 days, or hold 14 days. The displayed ROI is a percentage change in projected price; it does not subtract cultivation or selling costs and is not net profit or a guaranteed return. Let $p_{0}$ be the current reference price and $p_{h}$ the estimated price at horizon $h$. The displayed price change is:
$$100 \frac{p_{h} - p_{0}}{p_{0}}$$
when $p_{0} > 0$. The decision rules compare this change with configured thresholds to choose a sell/hold message. The estimate does not include storage, transport, market fees, spoilage, financing, labor, or the probability of being able to sell at the displayed value. Thus, the interface's ROI wording is a price-change ratio, not an investment return or net-profit calculation. A farmer should be encouraged to compare actual local offers and personal costs before acting. The advisory can also be described in terms of input, transformation, and output. Inputs are the crop selection and the forecast response. The service checks that the base price and forecast values are numeric and positive, selects the relevant horizons, calculates percentage changes, and applies the rule thresholds. The output includes recommendation text, direction, and a comparison value. If the forecast call fails or contains no usable points, the module should expose that condition rather than construct a favourable recommendation from an arbitrary default. For testing, create cases below, at, and above each threshold and cases with missing or zero reference prices.

### 8.7 Module 5: Demand and Market Activity
The service counts markets with observations and compares price movement to produce a weighted activity index and regional summary. Agmarknet market observations do not measure buyer orders; therefore this module represents market-record activity, not verified demand. The available market dataset is designed to report wholesale market observations; it does not contain a complete log of consumer purchases, buyer requests, inventory, or unfilled orders. A screen titled demand therefore requires careful interpretation. In the current implementation the score summarizes record coverage and price activity from available market rows. Regional counts describe the number of observed records or markets represented by the query, not the quantity of crop demanded by buyers. This proxy can help users explore where records exist, but it should not be used to assert demand volume or forecast sales. A true demand model would need a separate transaction or buyer-order dataset with dates, units, locations, and clear definitions. An activity score should be normalized so that regions with more source rows are not automatically presented as more commercially attractive. The user interface should define the time window and counting unit used. If a region has no records, it should not silently receive a zero interpreted as no demand; the reason may be data coverage. When market activity and price change are combined, each component should be documented, scaled to a common range, and checked for duplicate observations. The current report describes only the implemented proxy and treats stronger demand analytics as future work.

### 8.8 Modules 6-8: Analytics, Alerts, and Communication
Analytics summarizes the rows available to the client. Alert logic compares an active threshold with available prices when alerts are loaded. Chat screens provide a communication interface; buyer listing data should be verified before real-world use. Language and voice components provide interface accessibility features, with recognition and translation dependent on device services and implemented translations. Analytics derives summary cards and charts from the currently returned market rows. Every aggregate should name its population, unit, and time frame. A mean of modal prices across several commodities is not a price for a specific crop, and the "highest average price" is only meaningful if there are comparable observations and consistent units. Market-share displays should be labelled as shares of records or selected markets if that is what the query computes. The implementation should guard against empty lists, null numeric values, duplicate records, and a filter that leaves no rows. Alerts store a user's selected commodity and threshold. When market prices are fetched, the client or service compares a valid price with that threshold and marks an alert as triggered if the configured condition is met. The same observation should not trigger duplicate notifications on every refresh; a triggered state or event identifier can be used for idempotency. Alert logic should be tested at boundary values, on missing data, when the user deactivates an alert, and after the same market record is fetched again. Notification permissions and delivery service configuration are separate from evaluating the threshold.

Communication modules connect a listing and a conversation. A listing should identify its owner, crop, quantity/unit, location, asking terms, and creation time. The app should avoid describing an unverified listing as verified. A chat room associates participants and messages; row-level access rules should restrict reads and writes to room members. Message ordering should use server timestamps, and empty/loading states should be handled. User reports, blocking, and moderation policies are future safeguards if the service is opened beyond a classroom demonstration. Multilingual labels and voice controls improve accessibility only when the requested language strings and speech services are actually available on the device.

#### 8.8.1 Dashboard Module
The dashboard is the main entry point and summarizes routes to the app's major functions. It can show selected market cards, alerts, and shortcut tiles. Its responsibility is navigation and concise context; it should not independently calculate market values or hide the source of the data. Reusable screen components help keep commodity names and prices consistent between the dashboard and the market module. Dashboard validation checks that a shortcut opens the correct screen, that summary cards use the same filters and units as the detailed view, and that an empty response does not leave a misleading blank region.

#### 8.8.2 Authentication and Farmer Profile Module
Authentication provides a sign-in identity used by protected application records. Supabase Auth is the identity provider in the configured architecture, with Google sign-in dependent on platform OAuth setup and email OTP dependent on the project's email provider configuration. A successful provider response must result in a valid app session and a profile state; a cancelled or failed sign-in should return the user to a recoverable state. Profile data can hold preferences such as language and location. Authentication alone does not authorize every database operation; row-level security policies must check ownership or membership for each protected table.

#### 8.8.3 Alerts Module
An alert represents a user's chosen commodity, threshold, and enabled state. On evaluation, the system matches the alert to available market data and applies its configured comparison. A triggered alert should be traceable to the record and evaluation time that caused it. Repeated sync of the same record should not produce repeated notifications unless the product intentionally supports reminders. Notification delivery depends on platform permission and configured delivery services; calculating that a threshold is met and delivering a push notification are separate functions.

#### 8.8.4 Buyer Listings and Chat Module
The listing workflow lets a user review or enter a crop offer with fields such as commodity, quantity, unit, location, asking price, and contact route. The chat workflow associates messages with participants through a conversation or room. Supabase tables support persistence, while database policies must restrict who can see or send messages. A demonstrable chat screen does not prove that buyer identity, stock, or payment is verified. Production use would need account verification, listing moderation, reporting/blocking, safe contact rules, and clear dispute handling.

#### 8.8.5 Language and Voice Accessibility
The app's language selector changes the interface strings that are translated in the application. A complete localization path requires translated labels, date/number formatting, plural handling, and persistence of the selected locale. Speech recognition uses platform capabilities or an installed plugin and depends on microphone permission, language availability, device support, and network behavior. Speech-to-text input should be confirmed by the user before it changes a consequential selection. A language button or plugin dependency alone does not mean that every screen or voice command is fully localized.

#### 8.8.6 Analytics Module
Analytics derives summaries and visualizations from records returned by the database query. Charts are suitable for trends only when records have meaningful dates and comparable units. A bar chart can summarize category counts, while a time-series line chart can display ordered dated observations. The aggregation must define the filter, grouping key, and denominator. For example, a market count is not a market share unless a total population is defined. The module should show a useful empty state when the selected filters contain no records and should avoid repeated or misleading date labels.

### 8.9 Security, Privacy, and Availability
The mobile build should contain only public client configuration intended for client use. Privileged database credentials and third-party API secrets belong in a protected server environment. Authentication identifies an account, while database row-level security determines which records it may read or change. OAuth configuration must match the Android package name and signing certificate and, for web sign-in, the registered redirect URL. User profiles and conversations should be protected by access rules. The application should represent loading, successful response, empty result, and service failure as distinct states; an unavailable request must not appear as a valid price, and previously retrieved records should retain their source date.

---

## Chapter 9: RESULTS AND DISCUSSION

### 9.1 Prototype Screens
The supplied project screenshots show the AgriConnect dashboard, market prices, and prediction interface. They demonstrate the planned mobile workflow. Displayed sample values are interface examples and do not, on their own, prove a current live feed or forecast accuracy.

### 9.2 Testing and Validation
The review materials report a debug build installed on an Android emulator and a walkthrough of sign-in, dashboard, market, crop, forecast, alerts, and chat-related screens; they also report a passing smoke test. This evidence verifies basic demonstrability only. It is not a complete system test or an accuracy study.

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
Validation is organized at four levels. Unit-level validation checks small calculations and parsers, such as price normalization, score weights, percentage change, and alert boundaries. Service-level validation checks request fields, database reads, response schemas, and failure handling for Flask and Node routes. Integration validation checks the complete path from the external market API through the server and Supabase to the Flutter screen. User-level validation checks whether intended users can complete tasks and correctly interpret what the screen displays. Evidence from one level does not replace evidence from another.

For market synchronization, a controlled test should use a known response containing valid, missing, malformed, and duplicate records. Valid records should be normalized, repeated imports should not duplicate them, and invalid rows should be counted or logged with a reason. For filters, compare each commodity and geography query with independently inspected Supabase rows. For estimates, verify no rows, one date, two dates, a flat sequence, rising and falling sequences, duplicate records, missing modal values, and each supported horizon using fixed inputs. For crop ranking, calculate weighted scores by hand and confirm the output order. For Profit Advisor, test values below, at, and above every configured threshold and invalid base prices. For alerts, test exact boundaries, inactive alerts, commodity mismatch, unavailable prices, and repeated refreshes. For listings and chat, verify access as an owner, participant, and unrelated account under deployed row-level security policies.

Authentication must be validated separately on Android and web. Android checks should use the actual application package and signing certificate fingerprint for the build. Web checks should use the registered web client and allowed redirect URI. Supabase provider settings, Google OAuth client IDs, redirect URLs, and allowed origins must agree. A passing test on one platform does not establish the other platform works. Network tests should cover slow responses, timeouts, no connectivity, expired credentials, provider errors, and database permission errors. In each case the screen should distinguish failure from an empty successful result and must not label an old value as newly observed.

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
Each executed test should record its ID, build/version, device or browser, environment, configuration, inputs, expected and observed results, pass/fail status, and evidence reference. Defects should be assigned a severity and retested after a fix. The supplied Review 2 presentation reports an emulator walkthrough and smoke-test activity. This verifies basic demonstrability only. This report does not invent per-case pass results where execution evidence has not been supplied. The matrix above is a reproducible plan, not a claim that every case has passed.

#### 9.2.4 Forecast Accuracy Validation
Forecast evaluation requires observations not used to fit the estimate. Sort records by observation date, select a historical cutoff, compute predictions using only dates before that cutoff, and compare each forecast with its actual value at the target horizon. Repeat over several cutoffs and, where possible, multiple commodities and markets. Report the number of forecasts, date range, missing-value handling, and horizon, and include a naive last-observation baseline. Mean absolute error (MAE) is average absolute error in price units; root mean squared error (RMSE) gives greater weight to large errors; mean absolute percentage error (MAPE) expresses error relative to actual values but is undefined at zero and unstable near zero. No chronological holdout results are currently documented, so the report makes no accuracy-percentage claim.

#### 9.2.5 User, Security, and Operational Validation
A usability session should recruit participants representing intended users and obtain consent. Give each participant tasks without explaining the controls: find a local price, compare market cards, identify the source context, request a crop recommendation, and explain the selling advice. Record completion, time, wrong turns, help requests, and comments. Ask whether the participant can distinguish observed records from estimates. An exploratory session can identify usability issues but cannot prove broad adoption or improved income.

Before public deployment, inspect row-level security for user-owned tables, ensure service-role credentials are absent from the client, and check that server routes validate inputs and protect privileged writes. Verify that secrets are environment variables and production redirect domains use HTTPS. Operational checks should record sync timestamps, row counts, provider response codes, database write outcomes, and alert-delivery configuration. This makes an empty result distinguishable from a failed integration.

### 9.3 Usefulness, Interpretation, and Responsible Use
The prototype is useful as an integrated demonstration of how market records and transparent rules can be made accessible through a mobile workflow. A user can review stored prices, explore a simple estimate, compare a crop profile, and inspect a threshold-based selling suggestion in one application. For an evaluator, the modules provide a basis for examining data flow, API integration, mobile interaction, database design, and error handling.

The interface must not imply that an estimate is an observed future market price. Decisions should consider the source context, current local offers, and the farmer's own costs. Crop suitability should be treated as initial screening pending local expert review. The activity screen should be read as record coverage or price activity, not buyer demand. A polished chart or percentage does not make the underlying evidence stronger.

### 9.4 Implementation Status and Remaining Work
AgriConnect is a self-funded academic prototype. The mobile screens, core data model, service paths, and deterministic calculations are present in the repository; the supplied review material provides a walkthrough and smoke-test evidence. Remaining work includes verifying platform-specific OAuth configuration, confirming target Supabase policies and credentials, measuring synchronization in its deployed environment, executing the full test matrix, gathering user feedback, and evaluating forecasts. Completion percentage should not be stated as measured unless the team defines a task inventory and consistently counts completed versus total tasks.

### 9.5 Performance Metrics and Accuracy
No measured forecast accuracy is reported in this project report. A defensible MAPE or RMSE requires a dated, representative dataset, a time-ordered holdout, saved predictions, and reproducible calculations. The confidence label and uncertainty interval currently come from heuristics and should not be interpreted as calibrated statistical confidence. Future evaluation should compare the active method with a naive last-value baseline and report MAE, RMSE, and MAPE where actual prices are nonzero.

### 9.6 Project Stage and Funding
The current stage is a mobile prototype with feature screens, Supabase integration paths, a Python decision service, and emulator demonstration evidence. Work remains to verify deployment settings and data freshness, test each flow end to end, and evaluate the estimates and recommendations. The project is self-funded to date; no external funding is reported in the supplied materials.

### 9.7 Limitations
The market feed is not guaranteed to update continuously; synchronization depends on external publication, API credentials, server configuration, and connectivity. The active forecast is a capped linear extrapolation, while saved ARIMA artifacts are offline training outputs generated from synthetic history and are not used by the active endpoint. Crop scoring is rule-based, profit advice omits farm costs, demand is a market-activity proxy, and sample buyer entries are not verified transactions.

### 9.8 Risks and Mitigation
Stale or incomplete observations can mislead users; mitigation requires preserving provenance, validating fields during ingestion, and monitoring synchronization. Forecast extrapolation may be unreliable during volatile periods; it should be labelled as an estimate and evaluated on chronological holdout data before any accuracy claim. Crop profiles require review by local agronomy experts before field use. Misconfigured access policies can expose user records, so database policies and platform sign-in settings require deployment review. These actions remain part of the work ahead and are not claims that every risk has already been eliminated.

---

## Chapter 10: CONCLUSION AND FUTURE WORK

AgriConnect integrates market browsing, price estimation, crop suitability, selling advice, market activity, analytics, alerts, and farmer-buyer communication in a mobile-first prototype. It demonstrates how a Flutter client, Supabase data services, and a Python API can be combined around farmer-oriented workflows. The system is self-funded and at the prototype/integration-validation stage.

### 10.1 Conclusion
The project brings together a mobile interface, a market observation data path, a structured database, and deterministic decision-support calculations. The market module helps users filter and compare available records. The active estimate calculates a short-horizon extrapolation from recent modal prices. Crop recommendation ranks configured profiles using weighted matching. Profit Advisor applies a threshold rule to projected price changes. Activity and analytics summarize the market records available to the query, while alerts and communication provide supporting workflows. This scope makes AgriConnect a useful EPICS integration prototype and a foundation for additional evaluation.

The report has deliberately separated implementation status from evidence of effectiveness. The active forecast is not the offline ARIMA experiment; no chronological accuracy result is reported. The crop score is not the probability of a successful harvest. Displayed ROI is not net profit. Market-record activity is not measured buyer demand. The supplied emulator walkthrough and smoke test show that a demonstrable workflow exists, but further integration, security, usability, and data-quality validation is required before the app could be relied on for field decisions.

### 10.2 Future Scope

#### 10.2.1 Reliable Market Data Pipeline
The next stage should deploy the synchronization route in a controlled server environment with protected API credentials, scheduled execution, pagination, retries, rate-limit handling, and clear run logs. Each run should preserve source observation date separately from fetch time, report accepted and rejected row counts, and alert maintainers when the external provider or database write fails. Commodity aliases, units, and geography names should be normalized through an auditable mapping. Freshness should be measured from source observations rather than implied by a screen refresh.

#### 10.2.2 Forecast Evaluation and Model Improvement
The active capped linear trend should first be evaluated against a naive last-value baseline using chronological holdouts. Evaluation can then compare ARIMA and suitable regression or ensemble alternatives, but only with real, dated observations and no temporal leakage. Metrics should be reported by commodity, market, horizon, and test period. Prediction intervals should be calibrated empirically. Weather, arrivals, seasonal calendars, and policy variables may be considered if reliable aligned data becomes available. The offline synthetic ARIMA experiment should not be treated as a substitute for this process.

#### 10.2.3 Agronomic Review and Crop Advisory
Crop profiles should be documented with sources, units, regional applicability, and review dates, then checked with local agricultural experts. Future inputs could include soil $\text{pH}$ and nutrient measurements, irrigation availability, farm size, seed varieties, weather forecasts, and pest information. New inputs should only be added when the app can explain their meaning and maintain data quality. A supervised model could be studied after assembling an appropriate labelled dataset and comparing its performance with the current transparent rule baseline.

#### 10.2.4 Economic Decision Support
Profit Advisor can evolve from projected price change to a user-specific margin estimate by asking for costs such as production, storage, transport, fees, and expected quantity. Those values would need clear units and optional defaults, and the output should show assumptions. A recommendation should include uncertainty and alternative market offers. Any ROI claim should be based on a defined investment/cost denominator and actual outcomes, not price change alone.

#### 10.2.5 Verified Marketplace and Communication Safety
Buyer listings could be extended with identity checks, listing expiration, stock confirmation, contact preferences, moderation, reporting, and dispute pathways. Messaging should use access control, abuse reporting, and a clear data-retention policy. Any transaction or payment feature would require a separate security, privacy, and legal review before implementation. These capabilities are not currently claimed as complete.

#### 10.2.6 Usability, Localization, and Accessibility
Future field studies should include farmers with different devices, literacy levels, regions, and language preferences. Translate the full workflow, test screen readers and font scaling, simplify technical terms, and evaluate speech input in realistic environments. Measure task completion and comprehension rather than relying only on visual approval. Feedback should inform repeated design iterations.

#### 10.2.7 Deployment, Monitoring, and Impact Evaluation
A production-oriented version would require managed backend deployment, secure secret rotation, backups, migration management, monitoring, crash reporting, support procedures, and documented recovery steps. A pilot should define adoption, usability, data freshness, forecast error, and decision-support outcomes before collection. To study farm impact, the team would need an ethical evaluation design, suitable comparison group or baseline, adequate time across a farming cycle, consent, and independently measured outcomes. The current prototype has not yet conducted such an impact study.

### 10.3 Final Statement
AgriConnect is a foundation for an agricultural information and decision-support application. Its value at the current stage is the integrated, mobile-first workflow and the opportunity to validate its data and calculations with real users. Completing the proposed future work would move it from a demonstrable academic prototype toward a more dependable field-oriented service.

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
*Official plagiarism/similarity report to be inserted here after it has been generated and approved by the institution.*

### Appendix B: PROJECT TEAM AND CLIENT PHOTOGRAPH
*The photograph shows the AgriConnect student team with the client, Paladugu Amarbabu, Society Bank President, Pedaparupudi, Gudivada.*

### Appendix C: CLIENT SATISFACTION REPORT
* **Certificate of Satisfaction**
  * **Student Names:** Rajulapati Shamitha (24EU04178), Veeramachineni Venkata Navya Sree (24EU04192), Dasari Sri Himaja (24EU04143)
  * **Project Title:** Agriconnect-Real time Market Intelligence & Direct Market Access System for Farmers
  * **Period:** 16/06/2026 to 12/11/2026
  * **Authorized Signatory:** Paladugu Amarbabu, Society Bank President, Pedaparupudi, Gudivada.

### Appendix D: USER GUIDE AND DEMONSTRATION WORKFLOW
* **D.1 Purpose of This Guide:** Explores the implemented prototype with distinct screen operations versus backend configurations.
* **D.2 Prepare the Demonstration Environment:** Check Flutter project build, Supabase client keys, Flask service connectivity, and Android emulator viewport constraints.
* **D.3 Dashboard Walkthrough:** Sign-in and shortcut testing.
* **D.4 Market Price Walkthrough:** Commodity selection, state/district filters, and modal card inspection.
* **D.5 Price Estimate Walkthrough:** Horizon selections and trend/flat reference analysis.
* **D.6 Crop Recommendation Walkthrough:** Inputting location, soil, season, and rainfall conditions.
* **D.7 Profit Advisor Walkthrough:** Checking projected price changes and threshold-based sell/hold rules.
* **D.8 Activity, Analytics, Alerts, and Communication:** Evaluating record activity counts, analytics distributions, alert thresholds, and chat rooms.
* **D.9 Demonstration Record:** Template for logging walkthrough metadata.

### Appendix E: DATA DICTIONARY AND SERVICE CONTRACTS
* **E.1 External Market Record:** Mappings for record key, commodity, market/APMC, state/district, observation date, min/modal/max price, unit, and source metadata.
* **E.2 Application Tables and Their Roles:** `market_prices`, `farmers`, `alerts`, `buyer_listings`, `chat_rooms`, `messages`, `price_predictions`.
* **E.3 Service Boundaries and Payload Expectations:** JSON request/response formats and error-handling behavior for estimation, crops, and advisory services.
* **E.4 Field Ownership and Provenance:** Distinguishing provider observations from application timestamps.

### Appendix F: TECHNOLOGY CONFIGURATION AND OPERATIONS
* **F.1 Flutter and Dart Client:** Client architecture, state management, and public client setup.
* **F.2 Supabase Auth and PostgreSQL:** Session management, database policies, and row-level security.
* **F.3 Node.js and Express Market Synchronization:** Batch upserts, retries, and pagination.
* **F.4 Python and Flask Calculation Service:** Trend calculation, weighted rules, and API routing.
* **F.5 Python Numeric Tools, HTTP, and Charts:** Numerical processing libraries.
* **F.6 OAuth Configuration for Google Sign-In:** Android package/certificate fingerprint matching and web redirects.
* **F.7 Environment Configuration Checklist:** Step-by-step operational setup guide.