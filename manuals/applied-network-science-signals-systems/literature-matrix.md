# Literature Matrix

**Manual:** *Applied Network Science*  
**Status:** Initial scoping matrix, 2026-11-30  
**Purpose:** Support the canonical air–ground avionics chapter architecture. Existing general network and signal literature is retained as foundational material, not the primary thematic spine.

This is a curated starting matrix, not a systematic review. “Priority A” means the work should shape the core narrative; “B” means a key methods or context source; “C” means a technical reference to consult as the relevant chapter is written. Availability and current documentation should be rechecked at drafting.

## A. Network science foundations

| Priority | Source | Contribution to the book | Best use / cautions |
|---|---|---|---|
| A | National Research Council. *Network Science*. National Academies Press, 2005. [DOI 10.17226/11516](https://doi.org/10.17226/11516) | Early consensus framing of network science, its interdisciplinary foundations, and research challenges. | Historical foundation and “why a field?” opening. Read as a period document; pair with newer synthesis. |
| A | Newman, M. E. J. *Networks*, 2nd ed. Oxford University Press, 2018. [DOI](https://doi.org/10.1093/oso/9780198805090.001.0001) | Broad mathematical treatment: empirical networks, graph theory, measures, algorithms, models, and processes. | Main technical spine. Use selected chapters and distinguish mathematical elegance from empirical warrant. |
| A | Barabási, A.-L. and Pósfai, M. *Network Science*. Cambridge University Press, 2016. [Open textbook](https://networksciencebook.com/) | Accessible, visual, interdisciplinary introduction with online material. | Core companion text and first pass for readers. Pair with critical sources on sampling and model assumptions. |
| A | Wasserman, S. and Faust, K. *Social Network Analysis: Methods and Applications*. Cambridge University Press, 1994. [DOI](https://doi.org/10.1017/CBO9780511815478) | Social network analysis concepts, relational data, methods, and applications. | Establish the social-science lineage and formal vocabulary. Older examples require updating, but the intellectual foundation remains valuable. |
| B | Easley, D. and Kleinberg, J. *Networks, Crowds, and Markets*. Cambridge University Press, 2010. [Open text](https://www.cs.cornell.edu/home/kleinber/networks-book/) | Network formation, strategic behavior, diffusion, and markets. | Useful bridge from structure to behavior and institutions. |
| B | Newman, M. E. J. “The Structure and Function of Complex Networks.” *SIAM Review* 45(2), 2003. [DOI](https://doi.org/10.1137/S003614450342480) | Influential synthesis of small worlds, degree distributions, clustering, models, and dynamics. | Historical synthesis; teach as a map of the field at that time, not a final consensus. |
| B | Watts, D. J. *Small Worlds: The Dynamics of Networks between Order and Randomness*. Princeton University Press, 1999. [Publisher](https://press.princeton.edu/books/paperback/9780691005416/small-worlds) | Small-world model and the movement between local structure and global connectivity. | Historical/theoretical case study; pair with empirical validation and later network-science treatments. |
| B | Granovetter, M. “The Strength of Weak Ties.” *American Journal of Sociology* 78(6), 1973. [DOI](https://doi.org/10.1086/225469) | Classic relational argument connecting local ties to wider social structure. | Shows how substantive theory can motivate a network measure; avoid reducing the argument to a single metric. |
| B | Freeman, L. C. “A Set of Measures of Centrality Based on Betweenness.” *Sociometry* 40(1), 1977. [DOI](https://doi.org/10.2307/3033543) | Formalizes centrality measures and their distinct interpretations. | Teach centrality as question-dependent, not as an intrinsic ranking of importance. |
| B | Newman, M. E. J. “Modularity and community structure in networks.” *PNAS* 103(23), 2006. [DOI](https://doi.org/10.1073/pnas.0601602103) | Influential modularity framing and community-detection method. | Pair with resolution limits, degeneracy, and validation concerns; community labels are model outputs. |
| B | Fortunato, S. “Community detection in graphs.” *Physics Reports* 486(3–5), 2010. [DOI](https://doi.org/10.1016/j.physrep.2009.11.002) | Survey of community-detection approaches and challenges. | Methods chapter reference; update with later literature during manuscript development. |
| B | Holme, P. and Saramäki, J. “Temporal networks.” *Physics Reports* 519(3), 2012. [DOI](https://doi.org/10.1016/j.physrep.2012.03.001) | Time-varying networks and temporal processes. | Essential bridge between signals, events, and dynamic graphs. |
| B | Kivelä, M. et al. “Multilayer networks.” *Journal of Complex Networks* 2(3), 2014. [DOI](https://doi.org/10.1093/comnet/cnu016) | Formal framework for networks with multiple relation or system layers. | Supports cross-layer signal/social/infrastructure examples while discouraging collapsed graphs. |

## B. Systems, signals, and measurement

| Priority | Source | Contribution to the book | Best use / cautions |
|---|---|---|---|
| A | Meadows, D. H. *Thinking in Systems: A Primer*. Chelsea Green, 2008. [Publisher](https://www.chelseagreen.com/product/thinking-in-systems/) | Stocks, flows, feedback, delays, leverage points, and system boundaries. | Reader-friendly systems foundation; use to make clear that a network diagram is not automatically a causal model. |
| A | von Bertalanffy, L. *General System Theory*. George Braziller, 1968. [WorldCat](https://search.worldcat.org/title/181670) | Historical general-systems argument across disciplines. | Intellectual history and vocabulary; contextualize its broad claims rather than presenting them as a modern empirical method. |
| A | Shannon, C. E. “A Mathematical Theory of Communication.” *Bell System Technical Journal* 27, 1948. [DOI](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | Mathematical foundations for information, coding, and communication channels. | Distinguish information-theoretic uncertainty from meaning, truth, or intelligence. |
| A | Kay, S. M. *Fundamentals of Statistical Signal Processing, Volume II: Detection Theory*. Prentice Hall, 1998. [Publisher search](https://www.pearson.com/en-us/search.html?aq=Fundamentals%20of%20Statistical%20Signal%20Processing%20Detection%20Theory) | Detection, hypothesis testing, likelihood ratios, and performance. | Core signal-detection reference. Focus on assumptions, false alarms, missed detections, and operating conditions. |
| B | Oppenheim, A. V. and Schafer, R. W. *Discrete-Time Signal Processing*, 3rd ed. Pearson, 2009. [Publisher search](https://www.pearson.com/en-us/search.html?aq=Discrete-Time%20Signal%20Processing) | Sampling, transforms, filtering, and digital signal representation. | Technical bridge for SDR chapters; assume or teach a concise math primer. |
| B | Richards, M. A. *Fundamentals of Radar Signal Processing*, 2nd ed. McGraw Hill, 2014. [Publisher](https://www.mheducation.com/highered/product/fundamentals-radar-signal-processing-richards.html) | Applied detection and estimation in a radar context. | Use only as a technical example of signal processing; maintain focus on general measurement principles. |
| B | Skolnik, M. I., ed. *Radar Handbook*, 3rd ed. McGraw-Hill, 2008. [Publisher](https://www.mheducation.com/highered/mhp/product/radar-handbook-third-edition.html) | Broad reference on radar subsystems, receivers, antennas, processing, and applications. | Reference work, not a linear student text; select chapters and check edition-specific details. |
| B | MacKay, D. J. C. *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press, 2003. [Author-hosted text](https://www.inference.org.uk/itprnn/book.html) | Connects information theory, inference, and learning with accessible derivations. | Useful for a shared language of evidence and uncertainty. |
| B | JCGM 100:2008. *Evaluation of Measurement Data—Guide to the Expression of Uncertainty in Measurement*. [BIPM](https://www.bipm.org/en/committees/jc/jcgm/publications) | Formal measurement uncertainty principles. | Establishes uncertainty as part of measurement, not a footnote; adapt notation for intended audience. |

## C. Collection systems and spectrum monitoring

| Priority | Source | Contribution to the book | Best use / cautions |
|---|---|---|---|
| A | International Telecommunication Union. *Handbook on Spectrum Monitoring*, 2011 edition. [ITU publication record](https://www.itu.int/pub/R-HDB-23-2011) | Monitoring system architecture, equipment, operational concepts, and spectrum-management context. | Primary institutional account of spectrum monitoring. Confirm current edition and recommendations before detailed technical claims. |
| A | ITU-R Recommendation SM.1392-3. *Essential requirements for a spectrum monitoring system for developing countries*, 2021. [Official PDF](https://www.itu.int/dms_pubrec/itu-r/rec/sm/R-REC-SM.1392-3-202102-I%21%21PDF-E.pdf) | System requirements, monitoring configurations, and identification challenges. | Concrete architecture case study. Teach its regulatory and institutional context, not as a universal blueprint. |
| A | National Academies Press. *Network Science* (2005). [DOI](https://doi.org/10.17226/11516) | Discusses relationships among social-cognitive, information, and communication networks as a research agenda. | Bridge collection systems to interacting network types; clearly label the report’s historical and sponsoring context. |
| B | ITU. *Handbook on National Spectrum Management*, 2015 edition. [Official PDF](https://www.itu.int/en/ITU-R/seminars/rrs/2021-Americas/Preseminar%20web%20tutorial/ITU%20Manuales%20GE/ITU%20Handbook%20on%20National%20Spectrum%20Management-Ed%202015-E-PDF.pdf) | Spectrum-management institutions and monitoring as one part of a larger regulatory system. | Useful for showing that collection is embedded in governance, allocation, inspection, and enforcement. |
| B | Federal Communications Commission. *Over-the-Air Spectrum Observation Capabilities*. [FCC](https://www.fcc.gov/over-air-spectrum-observation-capabilities) | Public description of regulatory spectrum observation capabilities. | Use for a U.S. institutional example; verify the page and current program details during drafting. |
| B | National Institute of Standards and Technology. *NIST Special Publication 800-53 Rev. 5: Security and Privacy Controls for Information Systems and Organizations*. [DOI](https://doi.org/10.6028/NIST.SP.800-53r5) | Controls for security, privacy, logging, access, and system governance. | Adapt selected controls to collection pipelines; a control catalog is not an ethics framework. |
| B | NIST. *NIST Privacy Framework 1.0*. [Official page](https://www.nist.gov/privacy-framework) | Risk-based privacy management for data systems. | Use to structure governance questions alongside law, ethics, and community context. |
| B | Bowker, G. C. and Star, S. L. *Sorting Things Out: Classification and Its Consequences*. MIT Press, 1999. [Publisher](https://mitpress.mit.edu/9780262522953/sorting-things-out/) | Classification systems, infrastructure, and the consequences of categories. | Important conceptual foundation for entity resolution, labels, and data schemas. |
| B | Gitelman, L., ed. *“Raw Data” Is an Oxymoron*. MIT Press, 2013. [Publisher](https://mitpress.mit.edu/9780262518284/raw-data-is-an-oxymoron/) | Essays on how data are produced, framed, and interpreted. | Supports the book’s claim that collection and preprocessing are theory-laden. |
| B | boyd, d. and Crawford, K. “Critical questions for big data.” *Information, Communication & Society* 15(5), 2012. [DOI](https://doi.org/10.1080/1369118X.2012.678878) | Critical analysis of scale, access, method, and ethics in data-intensive research. | Pair with engineering sources to prevent technical capacity from standing in for validity or legitimacy. |
| B | Salganik, M. J. *Bit by Bit: Social Research in the Digital Age*. Princeton University Press, 2017. [Open text](https://www.bitbybitbook.com/) | Research design, digital trace data, experiments, ethics, and reproducibility. | Practical research-methods companion; distinguish its social-science examples from RF sensing. |

## D. Software-defined radio

| Priority | Source | Contribution to the book | Best use / cautions |
|---|---|---|---|
| A | GNU Radio Project. *GNU Radio Manual and Usage Manual*. [API/manual](https://www.gnuradio.org/doc/doxygen/) · [Usage Manual](https://wiki.gnuradio.org/index.php/Usage_Manual) | Maintained documentation for flowgraphs, blocks, runtime, and implementation. | Primary software documentation; pin the version used in labs and recheck pages at release. |
| A | GNU Radio Project. *Guided Tutorial: Introduction*. [Official tutorial](https://wiki.gnuradio.org/index.php/Guided_Tutorial_Introduction) | Introduces the software radio workflow and block-based processing. | Practical entry point. Hardware, drivers, and package versions can alter steps. |
| A | Ettus Research. *USRP Hardware Driver and USRP Manual*. [Official documentation](https://files.ettus.com/manual/) | Hardware architecture, device configuration, timing, and host integration for USRP systems. | Primary vendor documentation; explain vendor-specific scope and hardware limitations. |
| B | Tuttlebee, W. H. W., ed. *Software Defined Radio: Origins, Drivers and International Perspectives*. Wiley, 2002. [Wiley](https://www.wiley.com/en-us/Software+Defined+Radio%3A+Origins%2C+Drivers+and+International+Perspectives-p-9780471492316) | Historical and architectural perspectives on software radio. | Historical anchor; pair with current implementation documentation. |
| B | Mitola, J. “The Software Radio Architecture.” *IEEE Communications Magazine* 33(5), 1995. [DOI search](https://doi.org/10.1109/35.393001) | Early software-radio architecture. | Historical primary source; obtain full text through legitimate library access and verify bibliographic metadata. |
| B | Mitola, J. and Maguire, G. Q. “Cognitive radio: making software radios more personal.” *IEEE Personal Communications* 6(4), 1999. [DOI](https://doi.org/10.1109/98.788210) | Connects software radio to adaptive, context-aware radio concepts. | Treat “cognitive” as a proposal and research program, not a capability guaranteed by an SDR. |
| B | Haykin, S. “Cognitive radio: brain-empowered wireless communications.” *IEEE Journal on Selected Areas in Communications* 23(2), 2005. [DOI](https://doi.org/10.1109/JSAC.2004.839380) | Influential overview of cognitive radio and spectrum sensing. | Useful survey; update with contemporary literature and distinguish communications from passive monitoring. |
| B | Lyon, R. F. *Understanding Digital Signal Processing*, 3rd ed. Prentice Hall, 2010. [Publisher search](https://www.pearson.com/en-us/search.html?aq=Understanding%20Digital%20Signal%20Processing) | Practical DSP explanations and examples. | Friendly supplementary reference, not a replacement for formal signal-processing foundations. |
| C | Ettus Research. USRP product-specific manuals and application notes. [Documentation index](https://www.ettus.com/documentation/) | Hardware-specific setup and performance detail. | Select only after choosing lab hardware; avoid coupling the book to a single vendor. |
| C | Analog Devices. *AD9361 Reference Manual* and related evaluation-board documentation. [Documentation](https://www.analog.com/en/products/ad9361.html) | RF transceiver architecture and configurable front-end behavior. | Useful for explaining gain, bandwidth, and front-end limits; device-specific. |

## E. How the literatures connect

| Book question | Primary reading path | Synthesis goal |
|---|---|---|
| What is a network, and why use this abstraction? | NRC; Newman; Barabási; Wasserman & Faust; Granovetter | Present network science as a meeting of traditions, then ask what a chosen boundary and tie mean. |
| How do systems change over time? | Meadows; Watts; Newman; Holme & Saramäki; Kivelä et al. | Connect feedback and dynamics to temporal and multilayer graphs without equating correlation with mechanism. |
| What does a measurement say? | Shannon; Kay; JCGM; Oppenheim & Schafer | Separate signal, observation, detection, estimate, and interpretation; make error visible. |
| How does collection shape the data? | ITU monitoring sources; Bowker & Star; Gitelman; boyd & Crawford; NIST | Treat sensor placement, thresholds, categories, retention, and access as design decisions with consequences. |
| What can SDR teach? | GNU Radio; Ettus manuals; Tuttlebee; Mitola; Kay; ITU | Make an inspectable signal chain a concrete laboratory for sampling, uncertainty, and system integration. |
| When may a relational claim be made? | Newman; Wasserman & Faust; Fortunato; Salganik; NIST privacy sources | Require provenance, null models, sensitivity analysis, validation, and responsible governance. |

## Priority reading sequence for drafting

1. NRC, *Network Science*; Wasserman & Faust, selected foundational chapters.
2. Newman, *Networks*, and Barabási & Pósfai, *Network Science*.
3. Meadows, *Thinking in Systems*; Shannon; Kay, *Detection Theory*.
4. ITU spectrum-monitoring handbook and SM.1392-3.
5. GNU Radio tutorials/manual and selected hardware documentation.
6. Bowker & Star; Gitelman; boyd & Crawford; NIST privacy/security frameworks.
7. Topic-specific papers on temporal networks, multilayer networks, community detection limits, spectrum sensing, and measurement uncertainty.

## Gaps for the next literature pass

- Add foundational graph theory and probability texts appropriate to the audience, plus a clearly scoped mathematical prerequisite pathway.
- Review modern work on network sampling, missing edges/nodes, link prediction, entity resolution, temporal inference, and causal network methods.
- Identify peer-reviewed spectrum-occupancy and distributed-sensing studies, emphasizing calibration, reproducibility, and limits of generalization.
- Decide which legal jurisdictions the manual addresses; do not imply that receiving, recording, or redistributing every signal is lawful everywhere.
- Add primary literature on privacy, surveillance studies, dual use, community harm, and research governance so the critical perspective is not confined to one isolated chapter.
- Confirm edition, access, and current version details before locking citations into a finished manuscript.

## Validation register

See [ANS-V01](validation/README.md) for checked records and two additional foundational primary papers.

## Aviation-first reading path

Start with the [aviation source register](validation/aviation-sources.tsv), then select network and signal foundations for each chapter. See [canonical architecture](book-architecture.md) and [alignment pass](validation/ANS-V03.md). Standards, primary research and reproducible datasets take priority over generic surveys for aviation-specific claims.

## Aviation foundations reading path

Begin from system architecture and observation, not from a list of protocols.
Read the OpenSky network paper as a documented example of distributed,
volunteer-supported sensing; read current FAA material as U.S.-specific service
and regulatory evidence; use peer-reviewed reception studies to interrogate
coverage as a probability, not a footprint guarantee. Then connect these
sources to temporal and multilayer network theory, signal detection, and
measurement uncertainty.

1. **Distributed collection:** Schäfer et al. 2014 (AV006) describes the
   OpenSky ADS-B receiver network and its research purpose. It is an
   architecture/history source, not evidence of current coverage.
2. **Coverage as a measurement process:** Rahman, Ellerbroek, and Hoekstra
   (AV004) model ADS-B reception probability using OpenSky data. The publisher
   page gives a 2024 issue label and 2025 publication date. Inspect the full
   model, data period, assumptions, and validation before teaching equations
   or generalizing beyond the study.
3. **System semantics:** FAA “Ins and Outs” (AV001), ADS-B FAQ (AV005), and
   DataComm (AV002) describe U.S. services and programs. Pair them with
   applicable regulations and standards; do not collapse service labels into
   network edges.
4. **Regulatory boundary:** current U.S. 14 CFR §§ 91.225–.227 (AV008–009)
   establish specific operating and performance requirements. Cite the annual
   edition used and keep these legal claims separate from global technical
   descriptions.
5. **Network interpretation:** use Schäfer et al. (AV006), Newman, Holme &
   Saramäki, and Kivelä et al.
   to represent directed communication, observation, time, and multiple
   service layers without inferring causality from co-observation.
6. **Signal interpretation:** use Kay, Oppenheim & Schafer, and JCGM to explain
   sampling, detection, false alarms, missed detections, and uncertainty.

The [teaching crosswalk](teaching-crosswalk.md) assigns these readings and
exercise directions chapter by chapter.
