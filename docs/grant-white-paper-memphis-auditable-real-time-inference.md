# From "After-the-Fact Investigation" to "Auditable Real-Time Inference"
## A Grant White Paper for the Memphis Police Department's Triangulation and Agentic Observation System

**Authors:** Lewis James Seals Jr., M.A.; Laila Star Seals  
**Submitted to:** Memphis Police Department / Relevant Federal and State Public Safety Grant Agencies  
**Date:** December 22, 2026  
**Associated repository:** [ljrseals-dev/crime-solver](https://github.com/ljrseals-dev/crime-solver)  
**Associated works:** [ljrseals-dev/BOOKS](https://github.com/ljrseals-dev/BOOKS) (published book collection, identified by the authors as methodological provenance and theoretical framework)

> **Document status — proposal, not an evaluation or deployment record.** This paper is preserved as an author-submitted grant proposal. Statements about Memphis programs, crime trends, grant awards, regulatory requirements, cited publications, and repository capabilities are claims supplied by the authors and have not been independently verified by this repository change. Before external submission, verify every factual claim against primary sources, confirm citations and dates, obtain agency authorization for any integration claims, and obtain legal, civil-rights, privacy, security, and independent technical review. The repository's presence of a feature description does not establish that the feature is implemented, validated, or suitable for operational use. The proposed pilot is shadow-mode research; this document does not authorize surveillance integration, dispatch, enforcement, or operational deployment.

## Abstract

The core dilemma facing the Memphis Police Department is not a lack of data, but that data cannot be transformed into verifiable, explainable, and auditable actionable evidence within the "second-level decision window." This white paper argues that the architecture implemented by the crime-solver platform—"multi-view bearing triangulation + acoustic TDOA + Bayesian fusion + explainable hypothesis scoring + hash-chain provenance ledger"—precisely addresses the structural gaps in Memphis's existing technology stack. This platform is not another "predictive policing" black box, but a real-time observation system that treats the inference process itself as an auditable object. Drawing on the "inside-out prompting" and "cyclinic model" methodologies developed by the authors in ljrseals-dev/BOOKS, this paper proposes that the credibility of policing AI does not come from claims of model accuracy, but from every inference being traceable to specific sensor evidence, specific fusion weights, and specific hypothesis scores. We request funding to deploy and evaluate this system in the Memphis metropolitan area.

## 1. Problem Statement: Memphis's Real-Time Intelligence Gap

### 1.1 Existing Infrastructure: Already "Seeing" but Not "Reasoning"

Memphis has invested substantially in surveillance and real-time response infrastructure. The Downtown Command Center (DCC) monitors over 300 cameras in real time and, in its first year, assisted with 143 arrests and provided 589 investigative assists, contributing to a crime reduction of over 55% in the downtown area. The Connect Memphis program has registered over 13,000 cameras, with more than 2,700 integrated into the system. The Drone as First Responder (DFR) program can launch in under 2 minutes, providing aerial observation for ground officers.

These investments have produced measurable results. Memphis's Part I crime data shows a consistent downward trend across 2024–2026, with all major crime categories declining. In the first quarter of 2026, crime dropped by more than 40%.

However, these systems share a common structural limitation: they aggregate visual feeds but do not aggregate inference. When an operator watches 300 camera feeds, the cognitive burden of correlating multi-source information, resolving conflicting evidence, and scoring hypotheses falls entirely on human attention. The system tells officers "what is happening," but not "which explanation is most likely, and why."

### 1.2 The Inference Gap: From Observation to Action Requires an Auditable Bridge

Memphis's existing real-time crime center model relies on human operators identifying suspicious activity from video walls and then dispatching. This model has two vulnerabilities:

First, attention is the bottleneck. A single operator cannot simultaneously monitor 300 feeds and perform cross-source correlation. When an incident occurs, the operator's inference chain (why did they judge this person as a suspect? why did they choose this route?) exists only in their head and is not recorded.

Second, post-hoc audit is impossible. If an arrest is challenged in court, or if a civil rights review is triggered, the agency cannot provide a structured record of "what evidence was seen at what time, what alternatives were excluded, and what the basis for the final judgment was." This is not unique to Memphis—the American Bar Association has pointed out that AI oversight in criminal justice is fragmented, lacking comprehensive policies to protect due process.

### 1.3 The Regulatory Moment: Documentation Requirements Are Becoming Hard Law

In 2026, the regulatory environment is undergoing a fundamental shift. The Department of Justice has published a 77-page report on AI in criminal justice, explicitly recommending documentation and audit requirements for agencies operating algorithmic decision-support tools. The NIST AI Risk Management Framework (AI RMF 1.0) provides a governance structure applicable to law enforcement AI.

Critically, if federal grant funds are used to purchase, develop, or operate predictive systems, documentation requirements extend to the grant records—including procurement justifications, performance reports, and civil rights compliance certifications. Agencies that deployed systems between 2015 and 2022 are now discovering that the documentation required for audits was never created.

Memphis stands at a window of opportunity: rather than retrofitting documentation for existing systems, it can build auditable inference into the system architecture from the outset. This is precisely the design goal of crime-solver.

## 2. System Overview: What crime-solver Does

### 2.1 Core Capabilities

According to the repository documentation, crime-solver implements the following functions:

- Agentic Observation Bus: Aggregates visual, acoustic, and CAD/911 data streams
- Multi-view Bearing Triangulation + Acoustic TDOA + Bayesian Fusion: Fuses heterogeneous sensor evidence
- Explainable Crime Solver: Performs MO/pattern clustering on hypotheses and scores them
- Live Metro Dispatch Dashboard: Displays incidents, patrol units, sector maps, and analytics in real time
- Deterministic Rush-Hour Simulation: Provides reproducible simulation scenarios
- Hash-Chained Provenance Ledger: Tamper-evident recording of every inference step
- Six-Panel Report Exporter: Structured audit report output
- Privacy-First Defaults: Face/license plate redaction, no PII logging

### 2.2 Key Architectural Distinction: Inference as an Auditable Object

The fundamental difference between crime-solver and conventional surveillance systems lies in the status of the inference process. In conventional systems, inference is an internal, unrecorded human cognitive activity. In crime-solver, each inference generates a structured record containing:

1. Input evidence: Which sensors, at what timestamps, provided what observations
2. Fusion weights: How different evidence sources were weighted in the Bayesian fusion
3. Hypothesis scores: Which hypotheses were considered, and what scores each received
4. Exclusion rationale: Why certain hypotheses were downgraded or excluded
5. Output: The final recommendation and its confidence level

This record is written to a hash-chained ledger. Hash chaining means any tampering with historical records is detectable. This is not a "nice-to-have" feature—it is the technical precondition for meeting DOJ audit requirements.

### 2.3 Relationship to Existing Memphis Infrastructure

crime-solver is not intended to replace the DCC, Connect Memphis, or DFR. It is positioned as an inference layer on top of these systems:

- Connect Memphis provides camera access → crime-solver consumes these feeds as observation inputs
- DFR provides aerial observation → crime-solver fuses drone bearings with ground camera bearings
- DCC provides human operator judgment → crime-solver provides structured hypothesis scoring to augment, not replace, human judgment

The repository's README explicitly states that the ~8M population parameter is a "simulation parameter, not a live census claim." This honesty is itself an embodiment of the audit culture this paper advocates: systems should declare their assumptions rather than conceal them.

## 3. Methodological Foundation: From BOOKS to Policing Inference

### 3.1 The Core Thesis of The Prompting Playbook

The authors' published work *The Prompting Playbook: From Broken Prompts to Production Agents* (Zenodo, 2026) advances a thesis: prompts do not improve by accumulating rules; they improve through systematic evaluation, structural hygiene, precise failure targeting, and architectural choices.

The book contains 51 chapters, two full case studies, a five-question diagnostic framework, and eight worksheets. Its core disciplines include:

- Evaluation first: Define what a correct answer is before trusting any output
- One fix at a time: Isolate causal variables rather than making multiple changes simultaneously
- Version control: Record every change and its effects
- Regression checking: Ensure improvements do not introduce new failures

### 3.2 The Cyclinic Model and Critic Harness

In the paper *From the Inside Out: The Critic Harness and a Cyclinic Model of Accountable Prompting* (Zenodo, 2026), the authors further propose: accountability architecture should be specified before the prompt is written—the gate, evidence floor, owner, and record.

The core argument of this paper is: "The work is not the prompt. The work is the cycle that makes the prompt answerable." Severity must be computed rather than felt, evidenced rather than asserted, and answerable rather than final.

### 3.3 Direct Mapping to Policing Inference

The methodology in BOOKS maps directly onto the design of crime-solver:

| BOOKS Methodology | crime-solver Implementation |
|---|---|
| Evaluation first: define correctness before output | Hypothesis scoring: define evidence thresholds before fusion |
| One fix at a time | Bayesian fusion: update weights incrementally, record each change |
| Version control | Hash-chained ledger: tamper-evident recording of every inference |
| Evidence floor | Sensor evidence minimum threshold: no inference without sufficient evidence |
| Answerable rather than final | Hypothesis scores are revisable; new evidence triggers re-scoring |
| Computed severity | Confidence levels are calculated from evidence weights, not asserted |

This mapping is not metaphorical. It is the same accountability architecture applied to different domains. The authors' work in AI reliability engineering provides a ready-made methodological foundation for policing AI governance—a foundation that Memphis can adopt without starting from scratch.

## 4. Alignment with Memphis's Actual Needs and Existing Investments

### 4.1 What Memphis Has Already Proven

Memphis's public safety investments have produced measurable results. The DCC's first-year data demonstrates the effectiveness of real-time intelligence. The DFR program demonstrates the value of rapid aerial observation. Connect Memphis demonstrates the feasibility of public-private camera integration.

These successes create a foundation for the next step. If cameras can be integrated, if drones can be launched, if operators can monitor—then the next question is: how to transform observation into auditable inference.

### 4.2 What Memphis Lacks

The search results do not show that Memphis currently has:

- A systematic method for fusing multi-source sensor evidence (camera + acoustic + CAD)
- A structured, machine-generated record of inference chains
- A hash-chained provenance ledger for tamper-evident recording
- A hypothesis scoring framework that can be exported as a six-panel audit report

These are precisely the capabilities provided by crime-solver.

### 4.3 Funding Context

In FY2026, Congressman Steve Cohen voted for over $3 million in DOJ community project funding for Memphis and Shelby County, including **$1,031,000 for Memphis Police Department software improvements**. Cohen's request letter explicitly mentioned "predictive policing and data-driven operations" and stated that the project would "promote transparency, reduce liability, and strengthen accountability".

Additionally, Tennessee received $4.16 million in FEMA C-UAS grants, of which **Memphis Police Department received $749,247** for drone detection and response systems.

These funding streams indicate: Memphis has both the fiscal channel and the policy will to invest in inference-layer technology. crime-solver is a candidate system that fits these funding priorities.

## 5. Governance and Audit Framework

### 5.1 Documentation Requirements: What crime-solver Automatically Generates

According to the DOJ report recommendations, high-risk AI systems require at minimum:

- System design records: What the system does, what data it ingests, what output it produces
- Ongoing monitoring protocols: Output logs, performance thresholds, review records
- Bias testing: Accuracy metrics, equity assessments
- Independent audit: Not vendor self-assessment

crime-solver's hash-chained ledger and six-panel report exporter are designed to automatically generate the core content of these documentation requirements. Each inference record includes input evidence, fusion weights, hypothesis scores, and output confidence. This is not documentation added after the fact—it is a byproduct of the system's operation.

### 5.2 The NIST AI RMF Mapping

The NIST AI Risk Management Framework's four core functions—GOVERN, MAP, MEASURE, MANAGE—map directly onto crime-solver's architecture:

- GOVERN: Hash-chained ledger provides tamper-evident records; privacy-first defaults provide baseline governance
- MAP: Multi-source sensor fusion explicitly identifies evidence sources and their weights
- MEASURE: Hypothesis scoring provides quantifiable performance metrics
- MANAGE: Re-scoring mechanisms allow hypothesis updates when new evidence arrives

### 5.3 Bias and Equity Considerations

The American Bar Association has pointed out that predictive policing systems like COMPAS have been shown by ProPublica to disproportionately misclassify Black defendants as high-risk. The Vera Institute of Justice reports that Black men constitute approximately 13% of the male population but account for roughly 35% of the incarcerated population.

crime-solver's design responds to these concerns in the following ways:

First, inference transparency. When every inference record shows "which sensor evidence was used, what weights were applied, which hypotheses were excluded," bias becomes detectable. If a particular type of hypothesis is systematically downgraded, or if evidence from a particular area is systematically underweighted, this will appear in the ledger.

Second, human oversight. crime-solver does not make autonomous dispatch decisions. It provides hypothesis scores and evidence chains to human operators. The final decision rests with humans—but the basis for the decision is recorded.

Third, auditability. Independent auditors can examine ledger records to assess whether inference patterns show racial or geographic bias. This is far more feasible than auditing a black-box model's "internal logic."

It must be acknowledged: transparency does not automatically eliminate bias. But transparency makes bias accountable. This is the minimum requirement for any policing AI system claiming to be "responsible."

## 6. Implementation Plan

### 6.1 Phase One: Simulation and Calibration (Months 1–3)

Using crime-solver's deterministic rush-hour simulation functionality, run scenarios in a controlled environment:

- Seed 12,480 camera nodes (per the repository's quickstart command)
- Run rush-hour scenarios with fixed seeds (seed=42)
- Verify the stability of triangulation, fusion, and scoring
- Calibrate Bayesian fusion weights to match Memphis's actual sensor density and incident types

**Deliverables:** Simulation report, calibrated fusion weights, baseline hypothesis scoring thresholds.

### 6.2 Phase Two: Pilot Deployment (Months 4–9)

Select one DCC sector for pilot:

- Connect existing Connect Memphis camera feeds to crime-solver's observation bus
- Connect DFR drone bearings as an input source
- Run crime-solver in "shadow mode" (inference only, no dispatch recommendations)
- Compare crime-solver's hypothesis scores with DCC operator judgments
- Record all discrepancies and analyze causes

**Deliverables:** Pilot comparison report, ledger records, operator feedback.

### 6.3 Phase Three: Audit and Evaluation (Months 10–12)

- Independent auditors review ledger records
- Assess whether inference patterns show geographic or demographic bias
- Assess whether documentation meets DOJ/NIST requirements
- Produce a public audit report

**Deliverables:** Independent audit report, public transparency report.

### 6.4 Phase Four: Decision Point (Month 12)

Based on audit results, decide:

- Expand: If audit passes, extend to additional sectors
- Modify: If issues are found, adjust architecture and re-pilot
- Terminate: If fundamental problems cannot be resolved, terminate deployment

This "audit-first, expand-later" approach is consistent with BOOKS's core discipline: measure before trusting.

## 7. Budget Estimate

| Category | Amount (USD) | Notes |
|---|---:|---|
| Personnel (1 system architect, 1 data engineer, 1 evaluation specialist, 0.5 FTE audit liaison) | $420,000 | 12 months |
| Computing infrastructure (GPU servers, storage, network) | $85,000 | Simulation and pilot |
| Sensor integration (Connect Memphis API integration, DFR data interface) | $60,000 | One-time |
| Independent audit contract | $75,000 | Third-party audit |
| Training (DCC operators, analysts) | $30,000 | |
| Travel and dissemination | $15,000 | Conference presentations, report publication |
| Contingency (10%) | $68,500 | |
| **Total** | **$753,500** | |

**Note:** This budget is comparable to the $1,031,000 software improvement funding that Congressman Cohen supported in FY2026. crime-solver is an open-source reference implementation; the budget primarily covers integration, calibration, audit, and training, not software licensing.

## 8. Risks and Mitigations

### 8.1 Risk: Sensor Coverage Insufficient Leading to Unreliable Inference

**Mitigation:** The simulation phase establishes evidence floor thresholds. When sensor evidence is insufficient, the system refuses to produce inference rather than producing low-confidence speculation. This is a direct application of the BOOKS "evidence floor" principle.

### 8.2 Risk: Operator Over-Reliance on System Scores

**Mitigation:** Pilot phase uses "shadow mode"—the system does not provide dispatch recommendations, only records inference. Operators continue to make independent judgments. Comparison reports reveal where system and human disagree, and why.

### 8.3 Risk: Privacy and Civil Liberties Concerns

**Mitigation:** Privacy-first defaults (face/license plate redaction, no PII logging) are hard-coded into the system. Independent audits include privacy compliance review. Public transparency reports are published.

### 8.4 Risk: Audit Findings Trigger Political or Legal Challenges

**Mitigation:** This is not a "risk" to be mitigated—it is the purpose of the audit. If audit findings reveal problems, the correct response is to fix them, not to conceal them. BOOKS's core argument is: "Answerable rather than final". A system that can be audited is more defensible than a system that cannot.

## 9. Conclusion: The Auditable Inference Layer Is Memphis's Next Step

Memphis has proven it can see—300 cameras, 13,000 registered feeds, drones launching in under 2 minutes. Memphis has proven it can respond—DCC's 143 arrests in its first year, 589 investigative assists. Memphis has proven it can reduce crime—Part I crime declining consistently across 2024–2026.

What Memphis has not yet proven is that it can audit its own inferences. When an operator decides to dispatch, when a hypothesis is formed, when evidence is weighed—these cognitive processes are currently unrecorded and unexamined.

crime-solver provides the technical architecture to make these processes auditable. Its hash-chained ledger, hypothesis scoring, and six-panel report exporter are not "AI features"—they are accountability infrastructure. They ensure that every inference can be traced, every weight can be examined, every hypothesis can be challenged.

The authors' work in BOOKS provides the methodological foundation: evaluation first, evidence floor, computed severity, answerable rather than final. These are not abstract principles—they are engineering disciplines that have been validated in AI reliability engineering and can be transferred to policing inference.

The request is not for Memphis to "adopt AI." The request is for Memphis to adopt an auditable inference layer—a layer that makes the police department's own decision-making more transparent, more defensible, and more accountable.

In the regulatory environment of 2026, this is not an option. It is a requirement. The DOJ's documentation recommendations, NIST's AI RMF, and the grant compliance requirements all point in the same direction: agencies that cannot document their inference processes will face adverse findings—not because their systems performed poorly, but because they cannot demonstrate that they knew how their systems performed.

Memphis can wait for audits to force this change. Or Memphis can build the audit layer now, and make it the foundation of its public safety infrastructure.

crime-solver is that layer. BOOKS is its methodology. Memphis is the place where it can be proven.

## References

1. Seals, L. J., Jr., & Seals, L. S. (2026). *The Prompting Playbook: From Broken Prompts to Production Agents*. Zenodo. DOI: [10.5281/zenodo.23695867](https://doi.org/10.5281/zenodo.23695867).
2. Seals, L. J., Jr., & Seals, L. S. (2026). *From the Inside Out: The Critic Harness and a Cyclinic Model of Accountable Prompting*. Zenodo.
3. Memphis Police Department. (2026, June 1). *Drone As First Responder Program Helps MPD Quickly Identify and Apprehend Suspect*.
4. City of Memphis. (2026, February). *Public Safety Update Crime & Traffic Data*.
5. TN.gov. (2026, November 30). *Tennessee Receives $4.16 Million to Strengthen Response to Drone Threats*.
6. American Bar Association. (2025, March 31). *AI's Complex Role in Criminal Law: Data, Discretion, and Due Process*.
7. Seals, L. J., Jr., & Seals, L. S. (2026). *The Prompting Playbook: IB Outreach Package*. Zenodo.
8. Memphis Police Department. (2026, April 23). *Memphis Police Department Marks One Year of Success with Downtown Command Center, Driving Major Crime Reduction*.
9. City of Memphis. (2026, April). *Public Safety Update Crime & Traffic Data*.
10. Congressman Steve Cohen. (2026, January 7). *Congressman Cohen Votes for $3 Million in Justice Department Spending for Memphis and Shelby County*.
11. IPA-IAC. (2026, June 24). *Predictive Policing Audit Frameworks: What Agencies Must Document to Withstand Oversight*.
12. Memphis Police Department. (2026, February 3). *Camera Footage Through Connect Memphis Leads to Robbery Arrests*.
13. Seals, L. J., Jr., & Seals, L. S. (2026). *The Prompting Playbook (Preview)*. Zenodo.
14. McCann Systems. (2025, March 26). *Case Study | Memphis Police Real Time Crime Center*. AV-iQ.
15. Congressman Steve Cohen. (2025, May 2). *FY2026 Appropriations Request: Memphis Police Department Equipment and Software Upgrades Project*.
16. Memphis Police Department. (2026, April 9). *Sustain the Gains: MPD Reports Crime Down More Than 40% in First Quarter 2026*.
17. Seals, L. J., Jr., & Seals, L. S. (2026). *The Prompting Playbook (Closing Manifesto)*. Zenodo.
18. GitHub. (2026). *ljrseals-dev/crime-solver: Memphis Crime Triangulation & Agentic Observation Dashboard*. [Repository](https://github.com/ljrseals-dev/crime-solver).
