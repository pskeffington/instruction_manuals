# Applied Network Science: Signals & Systems

**Author: Paul Skeffington, with assistance from OpenAI.**

## Scope revision

The controlling thematic direction is [air–ground avionics networking](aviation-scope.md). The original architecture below is retained as a historical baseline until chapter mappings are reconciled.

## Working purpose

Teach readers to reason from observable signals to defensible models of connected systems. The book joins network science, systems thinking, measurement, and software-defined radio (SDR), while making the limits and governance of collection explicit.

## Intended reader and prerequisites

An interdisciplinary reader with basic algebra and comfort reading plots. The core path should be accessible without prior graph theory or RF engineering; optional mathematical notes can extend the treatment for advanced readers. Provide a short bridge on probability, logarithms/decibels, complex numbers, sampling, and matrix notation.

## Provisional parts and chapters

### Part I — Seeing relations

1. **What counts as a network?** Nodes, ties, boundaries, and the history of relational thought; graph theory and social network analysis as distinct traditions that later converge.
2. **The system before the graph.** Stocks, flows, feedback, scale, time, and the danger of mistaking a diagram for a mechanism.
3. **From observation to data.** Units, events, identities, missingness, measurement error, provenance, and the choices that construct a network.

### Part II — The mathematics of structure and change

4. **Representations and basic structure.** Directed, weighted, bipartite, temporal, and multilayer networks; adjacency matrices and edge lists.
5. **Measures, null models, and uncertainty.** Degree, paths, centrality, clustering, assortativity, baselines, sampling, and sensitivity.
6. **Communities, diffusion, and dynamics.** Community detection, contagion, information flow, robustness, and the difference between pattern and cause.
7. **Inference and explanation.** Generative models, statistical tests, causal claims, prediction, validation, and model failure.

### Part III — Collection as a measurement system

8. **The collection architecture.** Questions, sensors, sampling frames, coverage, tasking, transport, storage, processing, and audit trails.
9. **Signals, metadata, and observability.** What a sensor can measure, calibration, detection thresholds, false alarms, non-detection, and uncertainty propagation.
10. **From records to relational data.** Entity resolution, event construction, temporal alignment, linkage error, and how collection choices reshape graph topology.
11. **Governance and the human stakes.** Authority, consent, minimization, security, retention, bias, accountability, and community harms.

### Part IV — SDR as a case study in sensing

12. **Radio as a signal.** Spectrum, antennas, modulation, bandwidth, noise, propagation, and lawful receive-only observation.
13. **The SDR signal chain.** RF front end, ADC, I/Q samples, sample rate, filtering, FFT/spectrograms, demodulation, and GNU Radio flowgraphs.
14. **Detection and classification.** Hypotheses, matched filtering, energy detection, thresholds, ROC curves, interference, and uncertainty.
15. **Distributed sensing.** Multiple receivers, synchronization, localization limits, sensor networks, fusion, and provenance.
16. **A reproducible observatory.** Design a small, passive, permission-aware sensing project; publish calibration, data dictionary, code, and limitations.

### Part V — Integration and practice

17. **Networked signals.** Connect time-stamped observations to dynamic, multilayer graphs without treating co-occurrence as proof of interaction.
18. **Case studies and failure analysis.** Reconstruct decisions from sources, identify blind spots, and compare competing models.
19. **Field manual.** Checklists, lab protocols, data schemas, review rubrics, and reproducible project templates.

## Recurring chapter pattern

Each chapter should include: (1) motivating question and short historical vignette; (2) core concept; (3) worked example; (4) reproducible exercise; (5) assumptions and failure modes; (6) ethics and governance note where relevant; (7) readings mapped to the literature matrix.

## Scope decisions to revisit

- Define whether “collection systems” means general scientific sensing, spectrum monitoring, intelligence collection, or a comparative treatment. The present architecture takes the comparative, sociotechnical route.
- Keep operational examples public, lawful, and non-sensitive. No procedures for targeting private individuals or bypassing access controls.
- Develop case studies only after a source review and explicit data provenance.
