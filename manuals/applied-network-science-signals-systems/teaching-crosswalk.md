# Applied Network Science — Teaching Crosswalk

This crosswalk turns the canonical aviation chapter architecture into a
teaching plan. It is a planning document, not a claim that each chapter's
technical content has passed full-text or standards validation.

## Teaching principle

The book follows evidence through a chain:

**system → signal → observation → record → relation → model → decision**

At each transition, ask what was measured, what was inferred, what is missing,
and which assumptions enter. “Network” describes a representation; it does not
by itself establish a communication path, causal relationship, operational
dependency, or safety consequence.

## Chapter-by-chapter crosswalk

| Ch. | Teaching question | Core concept and learning outcome | Reading anchors | Exercise direction |
|---:|---|---|---|---|
| 1 | How can aviation be understood as a networked system? | Identify actors, infrastructure, services, and boundaries; distinguish a system map from a graph and from a causal model. | NRC *Network Science*; Meadows; OpenSky network history (AV006). | Draw competing network boundaries for one public aviation service; list what each boundary excludes. |
| 2 | Which networks coexist in avionics? | Separate communications, navigation, and surveillance; distinguish physical link, protocol, information flow, and organizational relation. | Newman; FAA DataComm (AV002); Strohmeier et al. on ADS-B dependencies (AV007). | Classify a set of public system descriptions by layer and direction; identify ambiguous uses of “network.” |
| 3 | How does an observation become evidence? | Separate transmitted message, receiver observation, decoded record, and analytic claim; preserve provenance and time semantics. | Shannon; JCGM 100; OpenSky API documentation (AV010). | Trace one synthetic observation through a data dictionary and provenance record. |
| 4 | What graph representation fits the question? | Construct directed, temporal, and multilayer graphs; explain node/edge definitions and time aggregation. | Newman; Wasserman & Faust; Holme & Saramäki; Kivelä et al. | Build two alternative graphs from the same toy event log and compare the claims they permit. |
| 5 | How do coverage and missingness change network measures? | Interpret degree, path, and centrality under incomplete and biased observation; use null models and sensitivity checks. | Newman; Freeman; Chung & Staab reception model (AV012); OpenSky reception probability (AV004). | Mask synthetic receiver observations by range and terrain proxy; measure how summaries change. |
| 6 | How does information move through connected systems? | Distinguish topology from dynamics; model diffusion and dependency without assuming that adjacency implies influence. | Easley & Kleinberg; Newman; Watts & Strogatz. | Compare simulated propagation on two graphs; identify assumptions and non-identifiable mechanisms. |
| 7 | What supports an inference about an aviation network? | Define a target claim, baseline, validation strategy, and limits; distinguish explanation, prediction, and causal inference. | Newman; Salganik; Fortunato; peer-reviewed aviation case studies. | Pre-register a narrow synthetic-data claim and a falsification check. |
| 8 | How is air–ground collection organized? | Map sensors, receivers, transport, processing, storage, users, and governance; assess coverage and failure points. | ITU spectrum monitoring; OpenSky architecture (AV006); FAA service records. | Compare an illustrative centralized and crowdsourced sensor architecture with a stated research question. |
| 9 | What do propagation and receiver performance permit us to observe? | Explain line of sight, antenna pattern, sensitivity, interference, calibration, detection probability, and uncertainty. | Kay; Oppenheim & Schafer; JCGM; AV004; AV012. | Use synthetic signal and receiver parameters to estimate detection outcomes; label assumptions rather than imply operational range. |
| 10 | How should records be joined across time and source? | Address identifiers, clock alignment, duplicate events, entity resolution, and schema provenance. | OpenSky API docs (AV010); Bowker & Star; Gitelman. | Join synthetic message and receiver logs; quantify false links under an intentionally ambiguous identifier. |
| 11 | What makes aviation data research responsible? | Identify authority, privacy, retention, security, safety, and secondary-use constraints; explain jurisdictional scope. | NIST Privacy Framework; NIST SP 800-53; applicable public law and policy. | Conduct a data-management and risk review for a proposed public-data exercise. |
| 12 | What does ADS-B Out/In communicate and what does a receiver observe? | Explain broadcast surveillance and service semantics; keep transmitter direction distinct from receiver observation. | FAA ADS-B FAQ (AV005); FAA 14 CFR §§ 91.225–.227 (AV008–009); RTCA/FAA references after edition review. | Decode supplied synthetic or authorized recorded messages; no transmission and no operational use. |
| 13 | How are broadcast services related? | Distinguish TIS-B, FIS-B, ADS-R, their service roles, and the limits of the U.S. service example. | FAA “Ins and Outs” (AV001); relevant official system documentation. | Draw a service/data-flow diagram and annotate source, relay, intended recipient, and what the diagram does not prove. |
| 14 | How do aircraft and ground services exchange data? | Compare ACARS, CPDLC, and VDL at a conceptual level; distinguish application, link, and service. | FAA AC 90-117 (AV003); FAA DataComm (AV002); current standards catalogues. | Interpret a public architecture diagram; map message direction separately from the inferred graph. |
| 15 | How do surveillance, navigation, radar, and space links complement or differ? | Compare measurement mechanisms and failure modes; avoid treating unlike observations as interchangeable. | FAA and ICAO official materials; ITU; Richards/Skolnik as technical references. | Make a capability/limitation matrix from public documentation and synthetic scenarios. |
| 16 | What can a receive-only SDR lab establish? | Trace RF front end → I/Q samples → DSP → detection → record; report hardware, software, calibration, and limits. | GNU Radio docs; Ettus manuals; Mitola/Tuttlebee history; lawful dataset terms. | Process synthetic I/Q or an authorized public recording with a pinned software environment; reproduce a spectrogram and detection threshold. |
| 17 | How can observations form an integrated aviation model? | Combine time-indexed layers while preserving source, uncertainty, and edge semantics; prevent co-occurrence from becoming a causal claim. | Kivelä et al.; Holme & Saramäki; OpenSky source documentation. | Construct a small multilayer graph from synthetic events and report sensitivity to time window and edge rule. |
| 18 | What do coverage gaps and failures do to conclusions? | Analyze missingness, sensor geography, system changes, model uncertainty, and failure cascades. | AV004, AV006, AV007, AV011, AV012; Newman; NIST risk framework. | Compare a synthetic “complete” network with a receiver-biased view and write a bounded conclusion. |
| 19 | How can another reader reproduce and audit the work? | Publish data provenance, code/environment, definitions, assumptions, checks, and acceptance criteria. | OpenSky data terms/docs (AV010); Salganik; GNU Radio docs; this repository’s validation register. | Complete the project checklist and independently rerun a synthetic-data pipeline. |

## Source discipline by chapter

- **Standards and regulations:** establish applicability, jurisdiction, edition,
  amendment status, and licensed-access limits before technical interpretation.
- **Official service documentation:** describes the operator's stated service;
  do not use it alone to infer independent performance or universal behavior.
- **Peer-reviewed research:** record data provenance, study period, sensor
  distribution, model assumptions, validation design, and generalizability.
- **Vendor/software manuals:** pin product and version; use for implementation,
  not independent evidence of system-level effectiveness.
- **Historical sources:** retain their original context and separate influence
  from present-day requirements.

## Evidence boundaries

All labs should use synthetic signals, authorized recordings, or public
research datasets under their terms. A decoded message is an observation, not
an authoritative operational picture. Coverage is conditional on geography,
altitude, propagation, equipment, configuration, and data access. The book
does not support operational navigation, air traffic control decisions, or
transmission into operational aviation systems.
