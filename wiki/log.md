# Wiki Audit Log

> Structured log of all wiki operations. Each entry is a YAML block.
> Ingest and maintenance operations append entries here.

```yaml
- timestamp: 2026-04-07T04:00:00Z
  operation: setup
  agent: system
  targets:
    - wiki/index.md
    - wiki/log.md
  source: initial-setup
  status: success
  notes: "Wiki initialized — directory structure, schema, skills, scripts, docs, and ingest API created."

- timestamp: 2026-04-07T18:17:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/llm-wiki.md
    - wiki/concepts/llm-wiki.md
    - wiki/concepts/schema-for-llm-wiki.md
    - wiki/concepts/ingest-operation-llm-wiki.md
    - wiki/concepts/query-operation-llm-wiki.md
    - wiki/concepts/lint-operation-llm-wiki.md
    - wiki/entities/obsidian.md
    - wiki/entities/qmd.md
    - wiki/entities/vannevar-bush.md
    - wiki/entities/memex.md
  source: raw/2026-04-07-llm-wiki.md
  status: success
  notes: "Auto-ingested 10 pages (5 concepts, 4 entities)"

- timestamp: 2026-04-07T18:20:13+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/transformer-architecture-note.md
    - wiki/concepts/transformer-architecture.md
    - wiki/concepts/self-attention-mechanism.md
    - wiki/concepts/multi-head-attention.md
    - wiki/concepts/positional-encoding.md
    - wiki/entities/attention-is-all-you-need.md
  source: raw/2026-04-07-transformer-architecture-note.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities)"

- timestamp: 2026-04-07T19:52:47+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/htmx-html-over-the-wire.md
    - wiki/concepts/html-over-the-wire.md
    - wiki/entities/htmx.md
    - wiki/entities/intercooler-js.md
  source: raw/2026-04-07-test-github-repo.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities)"

- timestamp: 2026-04-07T19:52:49+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/test-tweet-with-image.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 1 pages (0 concepts, 0 entities)"

- timestamp: 2026-04-07T19:54:17+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system.md
    - wiki/entities/andrej-karpathy.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities)"

- timestamp: 2026-04-07T19:55:23+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system.md
    - wiki/entities/andrej-karpathy.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities)"

- timestamp: 2026-04-07T19:57:16+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system.md
    - wiki/concepts/embedding-based-filesystem.md
    - wiki/concepts/context-window.md
    - wiki/entities/llm-os.md
    - wiki/entities/openai-gpt-4-turbo.md
    - wiki/entities/ada002.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities)"

- timestamp: 2026-04-07T23:03:46+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/custom-agents-in-vs-code.md
    - wiki/concepts/custom-agent.md
    - wiki/concepts/handoffs.md
    - wiki/concepts/agent-file-structure.md
    - wiki/concepts/agent-skills.md
    - wiki/concepts/subagents.md
    - wiki/concepts/hooks.md
    - wiki/entities/visual-studio-code.md
    - wiki/entities/github-copilot.md
  source: raw/2026-04-07-custom-agents-in-vs-code.md
  status: success
  notes: "Auto-ingested 9 pages (6 concepts, 2 entities)"

- timestamp: 2026-04-07T23:17:13+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/jbl306homelab.md
    - wiki/concepts/homelab.md
    - wiki/entities/jbl306.md
  source: raw/2026-04-07-jbl306homelab.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities)"

- timestamp: 2026-04-07T23:30:04+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/jbl306homelab.md
    - wiki/concepts/homelab-infrastructure.md
    - wiki/concepts/cloudflare-tunnel.md
    - wiki/concepts/adguard-dns-rewrites.md
    - wiki/concepts/resource-limits-docker.md
    - wiki/concepts/automated-deployment-github-actions.md
    - wiki/concepts/service-monitoring-notifications.md
    - wiki/concepts/tailscale-vpn-setup.md
    - wiki/concepts/riven-vfs-fuse-mount.md
    - wiki/entities/beelink-gti13-ultra.md
    - wiki/entities/cloudflare-tunnel-entity.md
    - wiki/entities/caddy.md
    - wiki/entities/adguard-home.md
    - wiki/entities/tailscale.md
    - wiki/entities/riven.md
    - wiki/entities/uptime-kuma.md
    - wiki/entities/grafana.md
    - wiki/entities/ntfy.md
  source: raw/2026-04-07-jbl306homelab.md
  status: success
  notes: "Auto-ingested 18 pages (8 concepts, 9 entities)"

- timestamp: 2026-04-08T00:43:50+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/top-15-machine-learning-algorithms-every-data-scientist-should-know-in-2025.md
    - wiki/concepts/machine-learning-algorithm.md
    - wiki/concepts/supervised-learning.md
    - wiki/concepts/unsupervised-learning.md
    - wiki/concepts/reinforcement-learning.md
    - wiki/concepts/semi-supervised-learning.md
    - wiki/concepts/linear-regression.md
    - wiki/concepts/logistic-regression.md
    - wiki/concepts/decision-trees.md
    - wiki/concepts/k-nearest-neighbours.md
    - wiki/concepts/naive-bayes-classifier.md
    - wiki/concepts/k-means-clustering.md
    - wiki/concepts/support-vector-machine.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/concepts/random-forests.md
    - wiki/concepts/artificial-neural-networks.md
    - wiki/concepts/principal-component-analysis.md
    - wiki/concepts/adaboost-adaptive-boosting.md
    - wiki/concepts/long-short-term-memory-networks.md
    - wiki/concepts/lightgbm.md
    - wiki/concepts/xgboost.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-top-15-machine-learning-algorithms-every-data-scientist-shou.md
  status: success
  notes: "Auto-ingested 22 pages (20 concepts, 1 entities)"

- timestamp: 2026-04-08T01:04:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/top-15-machine-learning-algorithms-every-data-scientist-should-know-in-2025.md
    - wiki/concepts/linear-regression-algorithm.md
    - wiki/concepts/logistic-regression-algorithm.md
    - wiki/concepts/decision-trees-algorithm.md
    - wiki/concepts/k-nearest-neighbours-algorithm.md
    - wiki/concepts/naive-bayes-classifier-algorithm.md
    - wiki/concepts/k-means-clustering-algorithm.md
    - wiki/concepts/support-vector-machine-algorithm.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/concepts/random-forests-algorithm.md
    - wiki/concepts/artificial-neural-networks-algorithm-ann.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-top-15-machine-learning-algorithms-every-data-scientist-shou.md
  status: success
  notes: "Auto-ingested 12 pages (10 concepts, 1 entities)"

- timestamp: 2026-04-08T01:10:49+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/linear-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/linear-regression-algorithm.md
    - wiki/concepts/least-squares-method.md
    - wiki/concepts/gradient-descent.md
    - wiki/concepts/mean-squared-error.md
    - wiki/concepts/assumptions-of-linear-regression.md
    - wiki/concepts/regularization-techniques-linear-models.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-linear-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 8 pages (6 concepts, 1 entities)"

- timestamp: 2026-04-08T01:11:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/logistic-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/logistic-regression-algorithm.md
    - wiki/concepts/sigmoid-function.md
    - wiki/concepts/softmax-function.md
    - wiki/concepts/maximum-likelihood-estimation-logistic-regression.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-logistic-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities)"

- timestamp: 2026-04-08T01:12:32+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/decision-tree-geeksforgeeks.md
    - wiki/concepts/decision-tree-structure.md
    - wiki/concepts/splitting-criteria-decision-trees.md
    - wiki/concepts/pruning-in-decision-trees.md
    - wiki/concepts/types-of-decision-trees.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-decision-tree-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities)"

- timestamp: 2026-04-08T01:12:51+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/k-nearest-neighborknn-algorithm-geeksforgeeks.md
    - wiki/concepts/k-nearest-neighbours-algorithm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-k-nearest-neighborknn-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities)"

- timestamp: 2026-04-08T01:14:06+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/naive-bayes-classifiers-geeksforgeeks.md
    - wiki/concepts/naive-bayes-classifier-algorithm.md
    - wiki/concepts/bayes-theorem.md
    - wiki/concepts/gaussian-naive-bayes.md
    - wiki/concepts/multinomial-naive-bayes.md
    - wiki/concepts/bernoulli-naive-bayes.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-naive-bayes-classifiers-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 7 pages (5 concepts, 1 entities)"

- timestamp: 2026-04-08T01:14:17+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/apriori-algorithm-geeksforgeeks.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/concepts/association-rule-metrics.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-apriori-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities)"

- timestamp: 2026-04-08T01:14:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/support-vector-machine-svm-algorithm-geeksforgeeks.md
    - wiki/concepts/support-vector-machine-algorithm.md
    - wiki/concepts/kernel-trick.md
    - wiki/concepts/hinge-loss.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-support-vector-machine-svm-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities)"

- timestamp: 2026-04-08T01:14:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/random-forest-regression-in-python-geeksforgeeks.md
    - wiki/concepts/random-forest-regression.md
    - wiki/concepts/bagging-bootstrap-aggregating.md
    - wiki/entities/randomforestregressor.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-random-forest-regression-in-python-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 2 entities)"

- timestamp: 2026-04-08T01:18:42+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/implementing-the-adaboost-algorithm-from-scratch-geeksforgeeks.md
    - wiki/concepts/adaboost-algorithm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-implementing-the-adaboost-algorithm-from-scratch-geeksforgee.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities)"

- timestamp: 2026-04-08T01:18:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/artificial-neural-networks-and-its-applications-geeksforgeeks.md
    - wiki/concepts/artificial-neural-networks-architecture.md
    - wiki/concepts/artificial-neurons-vs-biological-neurons.md
    - wiki/concepts/activation-functions-in-neural-networks.md
    - wiki/concepts/types-of-artificial-neural-networks.md
    - wiki/concepts/optimization-algorithms-in-ann-training.md
    - wiki/concepts/applications-of-artificial-neural-networks.md
    - wiki/concepts/challenges-in-artificial-neural-networks.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-artificial-neural-networks-and-its-applications-geeksforgeek.md
  status: success
  notes: "Auto-ingested 9 pages (7 concepts, 1 entities)"

- timestamp: 2026-04-08T01:19:33+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/principal-component-analysis-pca-geeksforgeeks.md
    - wiki/concepts/principal-component-analysis-pca.md
    - wiki/concepts/covariance-matrix.md
    - wiki/concepts/eigenvectors-eigenvalues.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-principal-component-analysis-pca-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities)"

- timestamp: 2026-04-08T01:19:33+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/what-is-lstm-long-short-term-memory-geeksforgeeks.md
    - wiki/concepts/long-short-term-memory-lstm.md
    - wiki/concepts/forget-gate-lstm.md
    - wiki/concepts/input-gate-lstm.md
    - wiki/concepts/output-gate-lstm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-what-is-lstm-long-short-term-memory-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities)"

- timestamp: 2026-04-08T01:20:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
    - wiki/concepts/lightgbm-framework.md
    - wiki/concepts/lightgbm-core-parameters.md
    - wiki/concepts/lightgbm-boosting-algorithms.md
    - wiki/concepts/lightgbm-feature-importance-visualization.md
    - wiki/concepts/lightgbm-parallel-gpu-training.md
    - wiki/entities/lightgbm.md
    - wiki/entities/microsoft.md
    - wiki/entities/shap-shapley-additive-explanations.md
  source: raw/2026-04-08-lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 9 pages (5 concepts, 3 entities)"

- timestamp: 2026-04-08T01:20:15+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introduction-to-recurrent-neural-networks-geeksforgeeks.md
    - wiki/concepts/recurrent-neural-networks-rnns.md
    - wiki/concepts/backpropagation-through-time-bptt.md
    - wiki/concepts/variants-of-recurrent-neural-networks.md
    - wiki/concepts/types-of-recurrent-neural-networks.md
    - wiki/concepts/vanishing-exploding-gradient-problems-rnns.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-introduction-to-recurrent-neural-networks-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 7 pages (5 concepts, 1 entities)"

- timestamp: 2026-04-08T01:21:55+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/tracing-the-thoughts-of-a-large-language-model.md
    - wiki/concepts/ai-microscope-language-model-interpretability.md
    - wiki/concepts/conceptual-universality-multilingual-models.md
    - wiki/concepts/planning-parallel-reasoning-language-models.md
    - wiki/concepts/faithful-unfaithful-reasoning-language-models.md
    - wiki/concepts/hallucination-refusal-mechanisms-language-models.md
    - wiki/concepts/jailbreaks-safety-mechanisms-language-models.md
    - wiki/entities/anthropic.md
    - wiki/entities/claude.md
  source: raw/2026-04-08-httpswwwanthropiccomresearchtracing-thoughts-language-model.md
  status: success
  notes: "Auto-ingested 9 pages (6 concepts, 2 entities)"

- timestamp: 2026-04-08T01:21:58+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning.md
    - wiki/concepts/nested-learning-paradigm.md
    - wiki/concepts/hope-architecture.md
    - wiki/concepts/continuum-memory-system.md
    - wiki/entities/hope.md
    - wiki/entities/titans-architecture.md
  source: raw/2026-04-08-httpsresearchgoogleblogintroducing-nested-learning-a-new-ml-.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities)"

- timestamp: 2026-04-08T01:22:08+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/vision-language-action-vla-models-concepts-progress-applications-and-challenges.md
    - wiki/concepts/vision-language-action-vla-models.md
    - wiki/concepts/multimodal-alignment-vla-models.md
    - wiki/concepts/benchmark-datasets-vla-models.md
    - wiki/entities/ai2-thor.md
    - wiki/entities/habitat.md
  source: raw/2026-04-08-httpsarxivorgpdf250504769.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities)"

- timestamp: 2026-04-08T01:31:11+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/vision-language-action-vla-models-concepts-progress-applications-and-challenges.md
    - wiki/concepts/vision-language-action-vla-models.md
    - wiki/concepts/multimodal-integration-vla-models.md
    - wiki/concepts/tokenization-representation-vla-models.md
    - wiki/entities/robotic-transformer-2-rt-2.md
    - wiki/entities/cliport.md
    - wiki/entities/vima.md
  source: raw/2026-04-08-httpsarxivorgpdf250504769.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities)"

- timestamp: 2026-04-08T01:36:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-hardening-principle-10-claude-code-principles.md
    - wiki/concepts/the-hardening-principle.md
    - wiki/entities/claude.md
    - wiki/entities/obsidian.md
    - wiki/entities/ffmpeg.md
    - wiki/entities/whisper.md
  source: raw/2026-04-08-the-hardening-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 4 entities)"

- timestamp: 2026-04-08T01:36:35+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/10-claude-code-principles-what-the-research-actually-says.md
    - wiki/concepts/the-hardening-principle.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/concepts/the-living-documentation-principle.md
    - wiki/concepts/the-disposable-blueprint-principle.md
    - wiki/concepts/the-institutional-memory-principle.md
    - wiki/concepts/the-specialized-review-principle.md
    - wiki/concepts/the-observability-imperative.md
    - wiki/concepts/the-strategic-human-gate-principle.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/concepts/the-toolkit-principle.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
    - wiki/entities/metagpt.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/prism-persona-research-framework.md
  source: raw/2026-04-08-10-claude-code-principles-what-the-research-actually-says-10.md
  status: success
  notes: "Auto-ingested 16 pages (10 concepts, 5 entities)"

- timestamp: 2026-04-08T01:36:36+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-context-hygiene-principle-10-claude-code-principles.md
    - wiki/concepts/context-hygiene-principle.md
    - wiki/concepts/u-shaped-attention-curve.md
    - wiki/concepts/progressive-disclosure-context-loading.md
    - wiki/concepts/context-poisoning.md
    - wiki/entities/claude.md
    - wiki/entities/anthropic.md
    - wiki/entities/rotary-position-embedding.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-context-hygiene-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities)"

- timestamp: 2026-04-08T01:36:47+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-living-documentation-principle-10-claude-code-principles.md
    - wiki/concepts/living-documentation-principle.md
    - wiki/concepts/documentation-freshness-ci-pipeline.md
    - wiki/concepts/few-shot-context-documentation.md
    - wiki/concepts/structured-documentation-formats.md
    - wiki/concepts/architecture-decision-records-adrs.md
    - wiki/entities/claude-code.md
  source: raw/2026-04-08-the-living-documentation-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (5 concepts, 1 entities)"

- timestamp: 2026-04-08T01:36:52+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-disposable-blueprint-principle-10-claude-code-principles.md
    - wiki/concepts/the-disposable-blueprint-principle.md
    - wiki/entities/metagpt-framework.md
    - wiki/entities/claude.md
    - wiki/entities/anthropic.md
  source: raw/2026-04-08-the-disposable-blueprint-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities)"

- timestamp: 2026-04-08T01:37:04+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-institutional-memory-principle-10-claude-code-principles.md
    - wiki/concepts/the-institutional-memory-principle.md
    - wiki/entities/chi-2023-why-johnny-cant-prompt.md
    - wiki/entities/anthropic-skill-creator-documentation.md
    - wiki/entities/mast-failure-taxonomy.md
  source: raw/2026-04-08-the-institutional-memory-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities)"

- timestamp: 2026-04-08T01:37:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-observability-imperative-10-claude-code-principles.md
    - wiki/concepts/the-observability-imperative.md
    - wiki/concepts/mast-failure-taxonomy.md
    - wiki/concepts/structured-artifact-approach.md
    - wiki/entities/metagpt.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/anthropic-building-effective-agents-guide.md
  source: raw/2026-04-08-the-observability-imperative-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities)"

- timestamp: 2026-04-08T01:37:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-specialized-review-principle-10-claude-code-principles.md
    - wiki/concepts/the-specialized-review-principle.md
    - wiki/concepts/vocabulary-routing-embedding-space.md
    - wiki/concepts/prism-persona-science.md
    - wiki/concepts/rubber-stamp-reviews-mast-fm-3-1.md
    - wiki/entities/forge.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/prism-persona-research-framework.md
  source: raw/2026-04-08-the-specialized-review-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities)"

- timestamp: 2026-04-08T01:38:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-strategic-human-gate-principle-10-claude-code-principles.md
    - wiki/concepts/the-strategic-human-gate-principle.md
    - wiki/concepts/rubber-stamp-approval-failure-mode.md
    - wiki/concepts/gate-placement-decision-matrix.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/prism-persona-research-framework.md
  source: raw/2026-04-08-the-strategic-human-gate-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities)"

- timestamp: 2026-04-08T01:38:56+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-token-economy-principle-10-claude-code-principles.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/concepts/cascade-escalation-pattern.md
    - wiki/concepts/adaptive-team-composition.md
    - wiki/entities/deepmind.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
    - wiki/entities/captain-agent.md
  source: raw/2026-04-08-the-token-economy-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities)"

- timestamp: 2026-04-08T01:39:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-toolkit-principle-10-claude-code-principles.md
    - wiki/concepts/the-toolkit-principle.md
    - wiki/concepts/forge-agent-assembly-framework.md
    - wiki/concepts/jig-selective-tool-loading-context-hygiene.md
    - wiki/concepts/skill-design-framework-ai-agents.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-toolkit-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities)"

- timestamp: 2026-04-08T02:54:46+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/custom-agents-in-vs-code.md
    - wiki/concepts/custom-agents-in-vs-code.md
    - wiki/concepts/agent-handoffs-in-vs-code.md
    - wiki/concepts/custom-agent-file-structure.md
    - wiki/entities/visual-studio-code.md
    - wiki/entities/github-copilot.md
  source: raw/2026-04-07-custom-agents-in-vs-code.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:16:35+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/llm-wiki.md
    - wiki/concepts/llm-maintained-persistent-wiki-pattern.md
    - wiki/concepts/llm-wiki-architecture.md
    - wiki/entities/obsidian.md
    - wiki/entities/qmd.md
    - wiki/entities/obsidian-web-clipper.md
    - wiki/entities/marp.md
    - wiki/entities/dataview.md
  source: raw/2026-04-07-llm-wiki.md
  status: success
  notes: "Auto-ingested 8 pages (2 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:22:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/htmx-html-over-the-wire.md
    - wiki/concepts/html-over-the-wire-with-htmx.md
    - wiki/concepts/htmx-attribute-api.md
    - wiki/entities/htmx.md
  source: raw/2026-04-07-test-github-repo.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:24:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system-architecture.md
    - wiki/entities/openai-gpt-4-turbo.md
    - wiki/entities/ada002.md
    - wiki/synthesis/llm-centric-architectures-operating-systems-vs-persistent-wiki-environments.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:25:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/transformer-architecture-note.md
    - wiki/concepts/transformer-architecture.md
    - wiki/concepts/self-attention-mechanism.md
    - wiki/concepts/multi-head-attention.md
    - wiki/concepts/positional-encoding.md
  source: raw/2026-04-07-transformer-architecture-note.md
  status: success
  notes: "Auto-ingested 5 pages (4 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:34:15+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/10-claude-code-principles-what-the-research-actually-says.md
    - wiki/concepts/the-hardening-principle.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/concepts/the-disposable-blueprint-principle.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-10-claude-code-principles-what-the-research-actually-says-10.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:35:10+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/apriori-algorithm-geeksforgeeks.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/concepts/association-rule-mining.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-apriori-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:36:47+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/artificial-neural-networks-and-its-applications-geeksforgeeks.md
    - wiki/concepts/artificial-neural-network-architecture.md
    - wiki/concepts/backpropagation-learning-mechanism.md
    - wiki/concepts/activation-functions-in-neural-networks.md
    - wiki/concepts/types-of-artificial-neural-networks.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-artificial-neural-networks-and-its-applications-geeksforgeek.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:37:56+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/decision-tree-geeksforgeeks.md
    - wiki/concepts/decision-tree-algorithm.md
    - wiki/concepts/pruning-in-decision-trees.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-decision-tree-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:39:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/vision-language-action-vla-models-concepts-progress-applications-and-challenges.md
    - wiki/concepts/vision-language-action-vla-models.md
    - wiki/concepts/tokenization-and-representation-in-vla-models.md
    - wiki/concepts/multimodal-integration-in-vla-models.md
    - wiki/entities/rt-2-robotic-transformer-2.md
    - wiki/entities/cliport.md
    - wiki/entities/vima.md
  source: raw/2026-04-08-httpsarxivorgpdf250504769.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:40:27+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning.md
    - wiki/concepts/nested-learning-paradigm.md
    - wiki/concepts/hope-architecture.md
    - wiki/concepts/continuum-memory-system.md
    - wiki/entities/hope.md
    - wiki/entities/titans.md
    - wiki/entities/google-research.md
    - wiki/synthesis/transformer-vs-hope-architecture-memory-continual-learning-and-long-context-hand.md
  source: raw/2026-04-08-httpsresearchgoogleblogintroducing-nested-learning-a-new-ml-.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:41:52+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/tracing-the-thoughts-of-a-large-language-model.md
    - wiki/concepts/circuit-tracing-in-language-models.md
    - wiki/concepts/conceptual-universality-in-multilingual-language-models.md
    - wiki/concepts/faithful-vs-motivated-reasoning-in-language-models.md
    - wiki/entities/anthropic.md
    - wiki/entities/claude.md
    - wiki/synthesis/transformer-interpretability-traditional-methods-vs-circuit-tracing.md
  source: raw/2026-04-08-httpswwwanthropiccomresearchtracing-thoughts-language-model.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:42:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/implementing-the-adaboost-algorithm-from-scratch-geeksforgeeks.md
    - wiki/concepts/adaboost-algorithm.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/adaboost-vs-standalone-decision-trees-performance-and-limitations.md
  source: raw/2026-04-08-implementing-the-adaboost-algorithm-from-scratch-geeksforgee.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:43:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introduction-to-recurrent-neural-networks-geeksforgeeks.md
    - wiki/concepts/recurrent-neural-network-architecture.md
    - wiki/concepts/backpropagation-through-time-bptt.md
    - wiki/concepts/variants-of-recurrent-neural-networks.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/rnns-vs-transformers-handling-sequential-data-memory-and-long-term-dependencies.md
  source: raw/2026-04-08-introduction-to-recurrent-neural-networks-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:44:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/k-nearest-neighborknn-algorithm-geeksforgeeks.md
    - wiki/concepts/k-nearest-neighbor-algorithm.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/knn-vs-decision-tree-comparative-approaches-to-classification-and-regression.md
  source: raw/2026-04-08-k-nearest-neighborknn-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:46:36+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
    - wiki/concepts/lightgbm-leaf-wise-tree-growth.md
    - wiki/concepts/gradient-based-one-side-sampling-goss.md
    - wiki/concepts/histogram-based-learning-in-lightgbm.md
    - wiki/concepts/lightgbm-feature-importance-and-shap-values.md
    - wiki/entities/lightgbm.md
    - wiki/entities/microsoft.md
    - wiki/entities/shap-shapley-additive-explanations.md
    - wiki/synthesis/comparing-boosting-strategies-lightgbm-leaf-wise-adaboost-and-xgboost.md
  source: raw/2026-04-08-lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:47:53+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/linear-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/linear-regression.md
    - wiki/concepts/gradient-descent-in-linear-regression.md
    - wiki/concepts/regularization-techniques-in-linear-regression.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/linear-regression-vs-decision-tree-algorithms-for-regression-tasks-interpretabil.md
  source: raw/2026-04-08-linear-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:49:22+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/logistic-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/logistic-regression.md
    - wiki/concepts/sigmoid-function.md
    - wiki/concepts/maximum-likelihood-estimation-in-logistic-regression.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/linear-regression-vs-logistic-regression-mathematical-formulation-assumptions-an.md
  source: raw/2026-04-08-logistic-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:51:02+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/naive-bayes-classifiers-geeksforgeeks.md
    - wiki/concepts/naive-bayes-classifier.md
    - wiki/concepts/bayes-theorem.md
    - wiki/concepts/gaussian-naive-bayes.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/naive-bayes-vs-decision-tree-assumptions-interpretability-and-performance-in-cla.md
  source: raw/2026-04-08-naive-bayes-classifiers-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:51:44+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/principal-component-analysis-pca-geeksforgeeks.md
    - wiki/concepts/principal-component-analysis.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-principal-component-analysis-pca-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-08T03:53:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/random-forest-regression-in-python-geeksforgeeks.md
    - wiki/concepts/random-forest-regression.md
    - wiki/entities/randomforestregressor.md
    - wiki/entities/labelencoder.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/random-forest-regression-vs-decision-tree-algorithm-a-comparative-synthesis.md
  source: raw/2026-04-08-random-forest-regression-in-python-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:54:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/support-vector-machine-svm-algorithm-geeksforgeeks.md
    - wiki/concepts/support-vector-machine-algorithm.md
    - wiki/concepts/kernel-functions-in-svm.md
    - wiki/concepts/soft-margin-svm.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/svm-vs-decision-tree-approaches-to-classification-robustness-interpretability-an.md
  source: raw/2026-04-08-support-vector-machine-svm-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T03:57:48+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-context-hygiene-principle.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/entities/claude.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-context-hygiene-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-08T04:03:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-disposable-blueprint-principle-10-claude-code-principles.md
    - wiki/concepts/the-disposable-blueprint-principle.md
    - wiki/synthesis/structured-plan-artifacts-vs-context-management-complementary-strategies-for-err.md
  source: raw/2026-04-08-the-disposable-blueprint-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:07:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-hardening-principle-10-claude-code-principles.md
    - wiki/concepts/the-hardening-principle.md
    - wiki/entities/claude.md
    - wiki/entities/ffmpeg.md
    - wiki/entities/whisper.md
    - wiki/entities/obsidian.md
  source: raw/2026-04-08-the-hardening-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-08T04:10:09+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-institutional-memory-principle-10-claude-code-principles.md
    - wiki/concepts/the-institutional-memory-principle.md
    - wiki/entities/claude.md
    - wiki/entities/anthropic.md
    - wiki/synthesis/persistent-knowledge-codification-vs-aggressive-context-pruning-in-ai-agent-work.md
  source: raw/2026-04-08-the-institutional-memory-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:12:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-living-documentation-principle-10-claude-code-principles.md
    - wiki/concepts/the-living-documentation-principle.md
    - wiki/entities/claude.md
    - wiki/entities/architecture-decision-record-adr.md
    - wiki/synthesis/structured-automated-documentation-vs-institutional-memory-in-agentic-workflows.md
  source: raw/2026-04-08-the-living-documentation-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:19:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-observability-imperative-10-claude-code-principles.md
    - wiki/concepts/the-observability-imperative.md
    - wiki/concepts/mast-failure-taxonomy.md
    - wiki/concepts/structured-artifact-chains.md
    - wiki/entities/metagpt.md
    - wiki/entities/mast-framework.md
    - wiki/entities/anthropic-building-effective-agents-guide.md
  source: raw/2026-04-08-the-observability-imperative-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-08T04:22:06+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-specialized-review-principle-10-claude-code-principles.md
    - wiki/concepts/the-specialized-review-principle.md
    - wiki/entities/forge.md
    - wiki/entities/prism-persona-science.md
    - wiki/entities/mast-failure-taxonomy.md
  source: raw/2026-04-08-the-specialized-review-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-08T04:25:20+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-strategic-human-gate-principle-10-claude-code-principles.md
    - wiki/concepts/the-strategic-human-gate-principle.md
    - wiki/entities/mast-framework.md
    - wiki/entities/prism-persona-science.md
    - wiki/synthesis/strategic-human-gates-vs-specialized-review-roles-mechanisms-for-preventing-qual.md
  source: raw/2026-04-08-the-strategic-human-gate-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:29:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-token-economy-principle-10-claude-code-principles.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/entities/deepmind.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
    - wiki/synthesis/token-economy-vs-context-hygiene-optimizing-multi-agent-ai-workflows.md
  source: raw/2026-04-08-the-token-economy-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:33:57+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-toolkit-principle-10-claude-code-principles.md
    - wiki/concepts/the-toolkit-principle.md
    - wiki/concepts/skill-design-framework-for-ai-agents.md
    - wiki/concepts/selective-tool-loading-and-context-hygiene.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-toolkit-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-08T04:35:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/top-15-machine-learning-algorithms-every-data-scientist-should-know-in-2025.md
    - wiki/concepts/linear-regression-algorithm.md
    - wiki/concepts/decision-tree-algorithm.md
    - wiki/concepts/k-means-clustering-algorithm.md
    - wiki/concepts/adaboost-adaptive-boosting.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/adaboost-vs-random-forests-ensemble-learning-approaches-and-practical-trade-offs.md
  source: raw/2026-04-08-top-15-machine-learning-algorithms-every-data-scientist-shou.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-08T04:36:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/what-is-lstm-long-short-term-memory-geeksforgeeks.md
    - wiki/concepts/long-short-term-memory-lstm.md
    - wiki/entities/geeksforgeeks.md
    - wiki/synthesis/lstms-vs-traditional-rnns-memory-retention-and-gradient-stability.md
  source: raw/2026-04-08-what-is-lstm-long-short-term-memory-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-10T12:25:44+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-lottery-ticket-hypothesis-finding-sparse-trainable-neural-networks.md
    - wiki/concepts/lottery-ticket-hypothesis.md
    - wiki/concepts/iterative-pruning-technique.md
    - wiki/concepts/initialization-sensitivity-in-sparse-neural-networks.md
    - wiki/entities/jonathan-frankle.md
    - wiki/entities/michael-carbin.md
  source: raw/2026-04-10-180303635v5pdf.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-10T12:43:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/large-language-model-reasoning-failures.md
    - wiki/concepts/taxonomy-of-llm-reasoning-failures.md
    - wiki/concepts/cognitive-biases-in-large-language-models.md
    - wiki/concepts/theory-of-mind-in-large-language-models.md
    - wiki/entities/awesome-llm-reasoning-failures-repository.md
    - wiki/synthesis/comparing-reasoning-failures-in-llms-and-human-cognitive-biases-origins-manifest.md
  source: raw/2026-04-10-260206176v1pdf.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis)"

- timestamp: 2026-04-10T12:47:06+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/axi-agent-experience-interface-github-repository.md
    - wiki/concepts/axi-design-principles-for-agent-ergonomic-cli-tools.md
    - wiki/concepts/toon-token-oriented-object-notation-format.md
    - wiki/entities/axi-agent-experience-interface.md
    - wiki/entities/toon-token-oriented-object-notation.md
    - wiki/entities/gh-axi.md
    - wiki/entities/chrome-devtools-axi.md
  source: raw/2026-04-10-httpsgithubcomkunchenguidaxi.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-10T12:48:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoskills-github-repository.md
    - wiki/concepts/automated-ai-skill-stack-installation.md
    - wiki/concepts/supply-chain-security-hardening-for-ai-agent-projects.md
    - wiki/concepts/claude-code-skill-summarization.md
    - wiki/entities/autoskills.md
    - wiki/entities/skills-sh.md
    - wiki/entities/claude-code.md
  source: raw/2026-04-10-httpsgithubcommidudevautoskills.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-10T17:25:20+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/recursive-language-models.md
    - wiki/concepts/recursive-language-models.md
    - wiki/entities/rlm-qwen3-8b.md
    - wiki/entities/gpt-5.md
    - wiki/entities/qwen3-coder-480b-a35b.md
  source: raw/2026-04-10-251224601v2pdf.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-11T02:53:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/mempalace-github-repository.md
    - wiki/concepts/palace-memory-architecture.md
    - wiki/concepts/aaak-compression-dialect.md
    - wiki/concepts/contradiction-detection-utility.md
    - wiki/entities/mempalace.md
    - wiki/entities/aaak-compression-dialect.md
    - wiki/entities/chromadb.md
    - wiki/entities/mcp-mempalace-control-protocol.md
    - wiki/synthesis/spatially-organized-memory-vs-llm-maintained-persistent-wiki-long-term-ai-recall.md
  source: raw/2026-04-11-httpsgithubcommilla-jovovichmempalace.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 4 entities, 1 synthesis)"

- timestamp: 2026-04-12T00:44:42+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoagent-fully-automated-and-zero-code-llm-agent-framework-hkudsautoagent-githu.md
    - wiki/concepts/natural-language-driven-agent-building.md
    - wiki/concepts/self-managing-workflow-generation.md
    - wiki/concepts/intelligent-resource-orchestration.md
    - wiki/entities/autoagent.md
    - wiki/entities/metachain.md
    - wiki/synthesis/democratizing-agent-customization-automated-skill-stack-installation-vs-natural-.md
  source: raw/2026-04-12-httpsgithubcomhkudsautoagent.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-12T00:44:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoagent-fully-automated-and-zero-code-llm-agent-framework-github-repository.md
    - wiki/concepts/natural-language-driven-agent-creation.md
    - wiki/concepts/self-managing-workflow-generation.md
    - wiki/concepts/intelligent-resource-orchestration-for-llm-agents.md
    - wiki/entities/autoagent.md
    - wiki/entities/hkuds.md
    - wiki/synthesis/comparing-axis-cli-ergonomics-with-autoagents-natural-language-driven-agent-crea.md
  source: raw/2026-04-12-httpsgithubcomhkudsautoagent-1.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-13T13:32:01+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/chrome-devtools-mcp-github-repository.md
    - wiki/concepts/model-context-protocol-mcp-server-for-chrome-devtools.md
    - wiki/concepts/agent-ergonomic-tool-design-principles.md
    - wiki/concepts/chrome-devtools-mcp-cli-interface.md
    - wiki/entities/chrome-devtools-mcp.md
    - wiki/entities/puppeteer.md
    - wiki/entities/chrome-devtools.md
    - wiki/synthesis/comparing-chrome-devtools-mcp-and-axi-for-agentic-tool-integration-protocol-vs-e.md
  source: raw/2026-04-13-httpsgithubcomchromedevtoolschrome-devtools-mcp.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-13T16:35:11+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/amitshekhariitbhullm-internals-learn-llm-internals-step-by-step.md
    - wiki/concepts/byte-pair-encoding-bpe-in-large-language-models.md
    - wiki/concepts/attention-mechanism-in-large-language-models.md
    - wiki/concepts/kv-cache-and-paged-attention-in-large-language-models.md
    - wiki/concepts/flash-attention-in-large-language-models.md
    - wiki/entities/amit-shekhar.md
    - wiki/entities/outcome-school.md
    - wiki/entities/llm-internals.md
    - wiki/synthesis/standard-attention-vs-flash-attention-in-llms-efficiency-scalability-and-deploym.md
  source: raw/2026-04-13-amitshekhariitbhullm-internals-learn-llm-internals-step-by-s.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-13T17:25:49+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/timesfm-time-series-foundation-model-google-researchtimesfm.md
    - wiki/concepts/time-series-foundation-model-architecture.md
    - wiki/concepts/agent-skill-integration-for-time-series-forecasting.md
    - wiki/concepts/continuous-quantile-forecasting-in-time-series-models.md
    - wiki/entities/timesfm.md
    - wiki/entities/google-research.md
  source: raw/2026-04-13-httpsgithubcomgoogle-researchtimesfm.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-13T17:58:02+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/nousresearchautoreason-autoresearch-for-subjective-domains.md
    - wiki/concepts/autoreason-iterative-self-refinement-framework.md
    - wiki/entities/autoreason.md
    - wiki/entities/shl0ms.md
    - wiki/entities/hermes-agent.md
    - wiki/synthesis/autoreason-vs-critique-and-revise-structural-approaches-to-bias-scope-creep-and-.md
  source: raw/2026-04-13-nousresearchautoreason-autoresearch-for-subjective-domains.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-13T18:01:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/hope-a-memory-architecture-for-continual-learning-with-long-contexts.md
    - wiki/concepts/hope-architecture.md
  source: raw/2026-04-13-260406231v1pdf.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-14T00:23:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/legal-rag-hallucinations.md
    - wiki/concepts/hallucinations-in-legal-retrieval-augmented-generation-rag-systems.md
  source: raw/2026-04-14-legal_rag_hallucinationspdf.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-16T19:27:53+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/entities/ace-agentic-context-engineering.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-17T15:37:23+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/watcher-e2e-validation.md
    - wiki/concepts/end-to-end-validation-in-live-memory-loops.md
    - wiki/entities/mempalace-watcher.md
    - wiki/entities/mempalace.md
  source: raw/2026-04-17-watcher-e2e-validation.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"
- timestamp: 2026-04-24T01:18:03Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-24-copilot-session-beddybyes-rt-ingest-drm-wall-179cf44c.md
  targets:
    - wiki/sources/copilot-session-checkpoint-beddybyes-rte-ingest-drm-wall.md
    - wiki/concepts/anonymous-token-ip-bound-manifest-handoff.md
    - wiki/concepts/drm-wall-broadcaster-extraction-workflows.md
    - wiki/synthesis/broadcaster-extractor-fallback-vs-drm-constrained-broadcaster-extraction.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4; reused existing broadcaster-fallback, debrid-first, homelab, docker, ffmpeg, knightcrawler, and durable-checkpoint pages"
```

## [2026-04-17] curator-merge | duplicate concept consolidation
- targets:
  - wiki/concepts/linear-regression.md (canonical, absorbed linear-regression-algorithm)
  - wiki/concepts/llm-wiki-architecture.md (canonical, absorbed llm-maintained-persistent-wiki-pattern)
- removed:
  - wiki/concepts/linear-regression-algorithm.md (same algorithm, different source)
  - wiki/concepts/llm-maintained-persistent-wiki-pattern.md (same source_hash dc3efe98…)
- rewired all `[[Linear Regression Algorithm]]` and `[[LLM-Maintained Persistent Wiki Pattern]]` references across 9 pages
- added bidirectional `[[Attention Mechanism in Large Language Models]]` ↔ `[[Transformer Architecture]]` link to merge graph communities 2 and 9
- agent: copilot-cli (manual graph review)
- status: success
- notes: index.md regeneration + graph rebuild to follow

## [2026-04-17] curator-merge | wiki review + graph hardening (Karpathy LLM-wiki alignment)

Findings → fixes across the wiki + graph stack to align with Karpathy's
[gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) on
LLM-maintained persistent wikis (compile-once, file-back, lateral linking).

**Phase 1 — manual merges + missing cross-refs**
- Merged duplicate concepts: `linear-regression-algorithm` → `linear-regression`,
  `llm-maintained-persistent-wiki-pattern` → `llm-wiki-architecture` (both pairs
  shared an identical `source_hash`). All references swept via sed across 9
  files. Two duplicate files deleted.
- Added bidirectional `[[Transformer Architecture]] ↔ [[Attention Mechanism in
  Large Language Models]]` cross-link plus Flash-Attention / KV-Cache /
  Positional-Encoding `related:` entries.

**Phase 2 — graph builder bug fix**
- `wiki-graph-api/graph_builder.py`: previously parsed `[[wikilinks]]` from the
  body only, **silently dropping every `related:` frontmatter link**. Now
  regex-scans the frontmatter section too. After cache-bust + rebuild,
  Transformer & Attention land in the same community for the first time.

**Phase 3 — auto-ingest fuzzy dedup**
- `scripts/auto_ingest.py`: added `rapidfuzz` (≥3.0) gate before creating any
  new concept/entity page. If `token_set_ratio >= 85` against an existing title,
  the new content is merged into the existing page instead of forking.
- Tested in container: `"linear regression"` vs `"linear regression algorithm"`
  → 100.0. Future ingests will not recreate the dups we just merged.

**Phase 4 — agent prompt upgrades**
- `wiki-curator.agent.md`: graph-aware gap analysis (uses /graph/communities,
  /graph/god-nodes, /graph/surprises), bridge-detection between communities,
  publisher-smell warning, canonical log-prefix convention
  `## [YYYY-MM-DD] op | Title`.
- `wiki-lint.agent.md`: new error classes (duplicate `source_hash`, fuzzy-dup
  titles ≥85), new warnings (graph orphans degree=0, implicit concepts, missing
  `related:` body mentions, god-node publishers).
- `wiki-query.agent.md`: file-back loop — every answer that exposes a wiki gap
  drafts a capture target or proposes a `related:` cross-link, logged as
  `query-fileback`. Read-only → read-and-compound, per Karpathy.

**Phase 5 — publisher demotion**
- `graph_builder.py`: edges touching publisher entities (geeksforgeeks, arxiv,
  github, youtube, …) get weight 0.1 instead of 1.0. Hosting links no longer
  pull unrelated topics into the same modularity cluster. Communities split
  more naturally (18 → 20).

**Operational also:** chowned 56 root-owned wiki files back to `jbl:jbl`
(auto-ingest container had been writing as root — fixable later with
`user:` directive in compose).

**Verify with:** `curl -s http://graph-api.jbl-lab.com/graph/stats | jq` and
`grep "^## \[" wiki/log.md | tail -10`.

- timestamp: 2026-04-18T01:37:52+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-mobile-graph-ui-wiki-dedup.md
    - wiki/concepts/mobile-first-graph-ui-design-for-wiki-systems.md
    - wiki/concepts/wiki-concept-deduplication-and-canonicalization.md
    - wiki/concepts/agentic-wiki-optimization-karpathy-compile-once-principles.md
    - wiki/entities/karpathy-compile-once-wiki-principle.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-18-copilot-session-mobile-graph-ui-wiki-dedup-39a4d74e.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:38:48+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-56-no-retrain-fixes-planning.md
    - wiki/concepts/artifact-registry-validation-in-ml-pipelines.md
    - wiki/concepts/stat-exclusion-policy-in-ml-prediction-pipelines.md
    - wiki/entities/nba-ml-model-registry.md
    - wiki/entities/pra-composite-prediction.md
  source: raw/2026-04-18-copilot-session-sprint-56-no-retrain-fixes-planning-895454cb.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:38:50+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-mobile-graph-ui-wiki-dedup.md
    - wiki/concepts/mobile-first-graph-ui-design-for-wiki-systems.md
    - wiki/concepts/wiki-deduplication-and-concept-merging-in-llm-wikis.md
    - wiki/concepts/agentic-workflow-optimization-for-llm-wikis.md
    - wiki/entities/graph-jbl-lab.md
    - wiki/entities/labs-wiki.md
    - wiki/synthesis/complementarity-and-competition-exact-source-hash-deduplication-vs-fuzzy-concept.md
  source: raw/2026-04-18-copilot-session-mobile-graph-ui-wiki-dedup-39a4d74e.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 2 entities, 1 synthesis)"

- timestamp: 2026-04-18T01:38:56+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-homepage-overhaul-and-resource-tuning.md
    - wiki/concepts/homelab-service-inventory-and-dashboard-synchronization.md
    - wiki/concepts/container-resource-tuning-and-performance-remediation.md
    - wiki/concepts/database-indexing-for-performance-optimization.md
    - wiki/entities/mempalace.md
    - wiki/entities/qdrant.md
    - wiki/entities/knightcrawler.md
  source: raw/2026-04-18-copilot-session-homepage-overhaul-and-resource-tuning-79cdb38d.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:39:43+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-57-ensemble-save-diagnosis.md
    - wiki/concepts/ensemble-model-save-round-trip-validation-gate.md
    - wiki/concepts/root-cause-analysis-silent-ensemble-model-save-failures.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/ensemblemodel.md
    - wiki/entities/labs-wiki.md
  source: raw/2026-04-18-copilot-session-sprint-57-ensemble-save-diagnosis-e2943da5.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:39:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-nba-ml-oom-fix-and-docs-cleanup.md
    - wiki/concepts/container-resource-tuning-and-performance-remediation.md
    - wiki/concepts/agent-documentation-hygiene-and-migration.md
    - wiki/entities/nba-ml-model-registry.md
    - wiki/entities/mempalace.md
    - wiki/entities/openmemory.md
  source: raw/2026-04-18-copilot-session-nba-ml-oom-fix-and-docs-cleanup-52d24b9f.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:39:56+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-57-ensemble-save-diagnosis.md
    - wiki/concepts/atomic-model-artifact-saving-in-ml-training-loops.md
    - wiki/concepts/ensemble-model-save-round-trip-validation-gate.md
    - wiki/concepts/root-cause-analysis-of-silent-model-artifact-save-failures.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/ensemblemodel.md
    - wiki/entities/minutesmodel.md
  source: raw/2026-04-18-copilot-session-sprint-57-ensemble-save-diagnosis-e2943da5.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:40:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-58-shap-bug-planning.md
    - wiki/concepts/shap-analysis-bug-resolution-in-nba-ml-engine.md
    - wiki/concepts/atomic-save-pattern-for-model-artifacts.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/modelregistry.md
    - wiki/entities/ensemblemodel.md
    - wiki/synthesis/shap-explainability-across-tree-based-linear-and-ensemble-models-in-production-m.md
  source: raw/2026-04-18-copilot-session-sprint-58-shap-bug-planning-dfccfb5c.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-18T01:41:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-55-implementation-and-deployment.md
    - wiki/concepts/parallel-agent-coordination-ml-sprint-implementation.md
    - wiki/concepts/calibration-leakage-mitigation-ml-model-training.md
    - wiki/concepts/edge-gating-stat-specific-thresholds-ml-prediction-pipelines.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/labs-wiki.md
  source: raw/2026-04-18-copilot-session-sprint-55-implementation-and-deployment-2d04e4e0.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:42:11+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-59-shap-coverage-implementation.md
    - wiki/concepts/shap-coverage-extension-for-ridge-and-ensemble-models.md
    - wiki/concepts/atomic-model-artifact-saving-via-atomic-pickle-dump.md
    - wiki/concepts/registry-health-snapshot-tracking-and-dashboard-integration.md
    - wiki/entities/shap-shapley-additive-explanations.md
    - wiki/entities/ensemblemodel.md
    - wiki/entities/ridgemodel.md
  source: raw/2026-04-18-copilot-session-sprint-59-shap-coverage-implementation-9a231f70.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:42:31+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-58-shap-bug-planning.md
    - wiki/concepts/shap-analysis-bug-root-cause-and-remediation.md
    - wiki/concepts/atomic-save-pattern-for-model-artifacts.md
    - wiki/concepts/registry-health-validation-via-scheduled-cron.md
    - wiki/entities/shap-shapley-additive-explanations.md
    - wiki/entities/modelregistry.md
    - wiki/entities/nba-ml-engine.md
    - wiki/synthesis/shap-explainability-standard-lightgbm-vs-custom-serialized-models-in-production.md
  source: raw/2026-04-18-copilot-session-sprint-58-shap-bug-planning-dfccfb5c.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 3 entities, 1 synthesis)"

- timestamp: 2026-04-18T01:43:36+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-55-planning-and-exploration.md
    - wiki/concepts/parallel-agent-coordination-ml-sprint-implementation.md
    - wiki/concepts/context-aware-imputation-ml-pipelines.md
    - wiki/concepts/calibration-leakage-mitigation-ml-model-training.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/mlflow-api.md
    - wiki/entities/nba-ml-model-registry.md
  source: raw/2026-04-18-copilot-session-sprint-55-planning-and-exploration-be98e3c5.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T01:45:15+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-training-status-tracker-and-oom-fix.md
    - wiki/concepts/training-pipeline-status-tracking-ml-systems.md
    - wiki/concepts/oom-failure-diagnosis-remediation-ml-containers.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/nba-ml-api.md
    - wiki/entities/minutesmodel.md
    - wiki/entities/qdrant.md
  source: raw/2026-04-18-copilot-session-training-status-tracker-and-oom-fix-6c60a486.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T02:16:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-session-wiki-promotion.md
    - wiki/concepts/durable-copilot-session-checkpoint-promotion.md
    - wiki/concepts/source-aware-model-routing-wiki-ingestion-pipelines.md
    - wiki/entities/mempalace.md
    - wiki/entities/karpathy-compile-once-wiki-principle.md
  source: raw/2026-04-18-copilot-session-session-wiki-promotion-405414ae.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T02:52:52+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-fixing-mempalace-timeouts.md
    - wiki/concepts/mempalace-timeout-database-lock-remediation.md
    - wiki/concepts/durable-copilot-session-checkpoint-promotion.md
    - wiki/entities/mempalace.md
    - wiki/entities/chromadb.md
    - wiki/entities/mempalace-watcher.md
    - wiki/entities/mcp-mempalace-control-protocol.md
  source: raw/2026-04-18-copilot-session-fixing-mempalace-timeouts-d94dbf3b.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:24:31+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-auto-ingest-pipeline-built-and-docs-updated.md
    - wiki/concepts/auto-ingest-pipeline-for-wiki-markdown-processing.md
    - wiki/entities/github-models-api.md
    - wiki/entities/docker.md
    - wiki/entities/python-watchdog-library.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-auto-ingest-pipeline-built-and-docs-updated-f3b54c4f.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:28:04+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-fixing-android-share-ingest-api.md
    - wiki/concepts/universal-ingest-endpoint-for-flexible-api-request-parsing.md
    - wiki/concepts/http-shortcuts-android-app-scripting-api-quirks.md
    - wiki/concepts/auto-type-detection-in-api-ingest-requests.md
    - wiki/entities/http-shortcuts.md
    - wiki/entities/labs-wiki-ingest-api.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-fixing-android-share-ingest-api-bbff237c.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:35:05+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-mempalace-phase-3-4-and-autoagent-research.md
    - wiki/concepts/mempalace-phase-3-4-features-and-implementation.md
    - wiki/concepts/autoagent-framework-research.md
    - wiki/entities/mempalace.md
    - wiki/entities/autoagent.md
    - wiki/entities/chromadb.md
    - wiki/entities/litellm.md
    - wiki/entities/docker.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-mempalace-phase-3-4-and-autoagent-research-5bfd2570.md
  status: success
  notes: "Auto-ingested 8 pages (2 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:36:35+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-nba-ml-agents-and-homelab-fixes.md
    - wiki/concepts/nba-ml-specialized-prediction-agents.md
    - wiki/concepts/sprint-workflow-integration-for-ai-agents.md
    - wiki/concepts/adguard-memory-oom-diagnosis-and-fix.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/copilot-cli.md
    - wiki/entities/adguard.md
    - wiki/entities/knightcrawler.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-nba-ml-agents-and-homelab-fixes-646cf99a.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:37:25+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-ntfy-notifications-galloping-bot-alerts-monitor-fixes.md
    - wiki/concepts/ntfy-push-notifications-for-service-monitoring.md
    - wiki/concepts/caddy-handle-path-directive-and-url-token-injection.md
    - wiki/concepts/docker-container-resource-auditing-and-optimization.md
    - wiki/concepts/uptime-kuma-monitor-authentication-and-notification-integration.md
    - wiki/entities/ntfy.md
    - wiki/entities/caddy.md
    - wiki/entities/uptime-kuma.md
    - wiki/entities/knightcrawler.md
    - wiki/entities/galloping-bot.md
    - wiki/entities/docker.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-ntfy-notifications-galloping-bot-alerts-monitor--27e974be.md
  status: success
  notes: "Auto-ingested 11 pages (4 concepts, 6 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:38:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-odds-api-quota-optimization-sgo-investigation.md
    - wiki/concepts/odds-api-quota-optimization.md
    - wiki/concepts/cascading-pipeline-failure-diagnosis-and-resilience.md
    - wiki/concepts/sportsgameodds-sgo-api-data-extraction-challenges.md
    - wiki/entities/odds-api.md
    - wiki/entities/sportsgameodds-sgo-api.md
    - wiki/entities/mlflow-api.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-odds-api-quota-optimization-sgo-investigation-f4c98efb.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:38:22+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-optimizing-snipe-book-then-retry-flow.md
    - wiki/concepts/book-then-retry-booking-flow-optimization.md
    - wiki/entities/galloping-bot.md
    - wiki/entities/ezlinks-api.md
    - wiki/entities/durable-copilot-session-checkpoint.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-optimizing-snipe-book-then-retry-flow-a86837aa.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:38:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-phases-1-4-implementation-and-deployment.md
    - wiki/concepts/batch-prediction-optimization-nba-ml-engine.md
    - wiki/concepts/dashboard-expansion-player-profile-waiver-wire-data-health.md
    - wiki/concepts/database-query-performance-hardening-nba-ml-platform.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/ensemblemodel.md
    - wiki/entities/streamlit-dashboard.md
    - wiki/entities/timescaledb.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-phases-1-4-implementation-and-deployment-16041f82.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:39:37+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-pipeline-enhancements-and-vision-support-deployed.md
    - wiki/concepts/auto-ingest-pipeline-for-llm-powered-knowledge-wiki.md
    - wiki/concepts/smart-url-handlers-twitter-x-github-repositories.md
    - wiki/concepts/vision-support-in-llm-knowledge-ingestion-using-gpt-4-1.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/github-models-api.md
    - wiki/entities/fxtwitter-api.md
    - wiki/entities/gpt-4-1.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-pipeline-enhancements-and-vision-support-deploye-5028ddea.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:41:16+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-pipeline-resilience-fixes-dashboard-metrics-investiga.md
    - wiki/concepts/pipeline-resilience-in-machine-learning-systems.md
    - wiki/concepts/dashboard-metrics-consistency-and-hit-rate-discrepancy-analysis.md
    - wiki/concepts/mlflow-resilience-and-fallback-mechanisms-in-model-training.md
    - wiki/entities/mlflow-api.md
    - wiki/entities/nba-ml-prediction-pipeline.md
    - wiki/entities/odds-api.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-pipeline-resilience-fixes-dashboard-metrics-inve-3ea0d6d8.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:41:50+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-planning-and-progress-tracking-complete.md
    - wiki/concepts/llm-wiki-architecture.md
    - wiki/concepts/multi-device-source-ingestion-architecture.md
    - wiki/concepts/phased-implementation-planning-progress-tracking-llm-wikis.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/claude.md
    - wiki/entities/obra-superpowers-skills.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-planning-and-progress-tracking-complete-d09b537d.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:42:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-props-db-query-and-chart-refinement.md
    - wiki/concepts/backend-for-frontend-pattern-in-modern-dashboard-architecture.md
    - wiki/concepts/handling-postgresql-numeric-type-in-nodejs-pg-library.md
    - wiki/concepts/dashboard-chart-strategy-and-data-driven-refinement.md
    - wiki/concepts/replacing-fastapi-proxy-with-direct-postgresql-query-for-historical-props-data.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/express-js.md
    - wiki/entities/fastapi.md
    - wiki/entities/postgresql.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-props-db-query-and-chart-refinement-402d70da.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:43:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-rankings-page-and-performance-optimization.md
    - wiki/concepts/backend-for-frontend-pattern-in-modern-dashboard-architecture.md
    - wiki/concepts/replacing-lateral-joins-with-regular-join-case-for-performance-optimization.md
    - wiki/concepts/server-side-in-memory-caching-with-ttl-for-api-performance.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/express-js.md
    - wiki/entities/postgresql.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-rankings-page-and-performance-optimization-8063e05f.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:43:42+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-react-dashboard-scaffold-and-pages-built.md
    - wiki/concepts/backend-for-frontend-pattern-in-modern-dashboard-architecture.md
    - wiki/concepts/react-dashboard-redesign-typescript-tailwindcss.md
    - wiki/concepts/taste-skill-design-system-ui-consistency.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/express-5.md
    - wiki/entities/fastapi.md
    - wiki/entities/tailwind-css-4.md
    - wiki/entities/vite.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-react-dashboard-scaffold-and-pages-built-2fe5dac8.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:44:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-researching-mempalace-for-comparison-doc.md
    - wiki/concepts/mempalace-memory-system.md
    - wiki/concepts/comparison-mempalace-labs-wiki-openmemory.md
    - wiki/entities/mempalace.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/openmemory.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-researching-mempalace-for-comparison-doc-50987160.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:44:46+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-resource-optimization-opencode-bash-fix.md
    - wiki/concepts/caddy-handle-path-directive-and-its-impact-on-upstream-url-construction.md
    - wiki/concepts/opencode-bash-shell-configuration-posix-spawn-enoent-fix.md
    - wiki/concepts/docker-container-resource-auditing-and-optimization.md
    - wiki/entities/knightcrawler.md
    - wiki/entities/opencode.md
    - wiki/entities/caddy.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-resource-optimization-opencode-bash-fix-c00d8543.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:45:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-retrained-models-deploying-improvements.md
    - wiki/concepts/nba-ml-prediction-platform-sprint-workflow.md
    - wiki/concepts/ensemblemodel-stacking-meta-learner.md
    - wiki/concepts/edge-gating-stat-specific-thresholds-ml-prediction-pipelines.md
    - wiki/concepts/homelab-server-deployment-nba-ml-platform.md
    - wiki/entities/ensemblemodel.md
    - wiki/entities/homelab.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-retrained-models-deploying-improvements-59ba9a6c.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:46:25+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-reworking-docs-for-copilotopencode.md
    - wiki/concepts/mempalace-architecture-and-migration.md
    - wiki/concepts/copilot-cli-opencode-integration-with-mempalace.md
    - wiki/concepts/homelab-infrastructure-patterns-for-ai-memory-migration.md
    - wiki/entities/mempalace.md
    - wiki/entities/copilot-cli.md
    - wiki/entities/opencode.md
    - wiki/entities/openmemory.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/homelab.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-reworking-docs-for-copilot-opencode-4710bc64.md
  status: success
  notes: "Auto-ingested 10 pages (3 concepts, 6 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:46:48+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sgo-data-extraction-fix-and-quality-audit.md
    - wiki/concepts/sportsgameodds-sgo-api-data-extraction-challenges.md
    - wiki/entities/sportsgameodds-sgo-api.md
    - wiki/entities/durable-copilot-session-checkpoint.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sgo-data-extraction-fix-and-quality-audit-76644cc8.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:47:25+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-complete-and-deployed.md
    - wiki/concepts/feature-engineering-nba-ml-engine-sprint-10.md
    - wiki/concepts/warmstarting-hyperparameter-tuning-optuna.md
    - wiki/concepts/quantile-crossing-fix-xgboost-lightgbm.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/optuna.md
    - wiki/entities/docker.md
    - wiki/entities/lightgbm.md
    - wiki/entities/xgboost.md
    - wiki/entities/catboost.md
    - wiki/entities/ensemblemodel.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-complete-and-deployed-cb380016.md
  status: success
  notes: "Auto-ingested 11 pages (3 concepts, 7 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:48:12+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-implementation-and-deployment.md
    - wiki/concepts/quantile-crossing-fix-gradient-boosting-models.md
    - wiki/concepts/warmstarting-hyperparameter-tuning-optuna.md
    - wiki/concepts/target-encoding-shifted-expanding-mean-time-series.md
    - wiki/concepts/feature-engineering-nba-ml-engine-sprint-10.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/optuna.md
    - wiki/entities/xgboost.md
    - wiki/entities/lightgbm.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-implementation-and-deployment-693c9264.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:48:57+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-retrain-in-progress.md
    - wiki/concepts/feature-engineering-nba-player-performance-modeling.md
    - wiki/concepts/warmstarting-hyperparameter-tuning-optuna.md
    - wiki/concepts/quantile-crossing-fix-uncertainty-prediction.md
    - wiki/entities/optuna.md
    - wiki/entities/xgboost.md
    - wiki/entities/lightgbm.md
    - wiki/entities/nba-ml-engine.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-retrain-in-progress-742b0d94.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:49:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-retrain-in-progress.md
    - wiki/concepts/quantile-crossing-fix-gradient-boosting-models.md
    - wiki/concepts/warmstarting-hyperparameter-tuning-optuna.md
    - wiki/concepts/target-encoding-shifted-expanding-mean-time-series.md
    - wiki/concepts/per-stat-model-selection-and-ensemble-learning-nba-ml-engine.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/optuna.md
    - wiki/entities/lightgbm.md
    - wiki/entities/xgboost.md
    - wiki/entities/catboost.md
    - wiki/entities/modelregistry.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-retrain-in-progress-742b0d94.md
  status: success
  notes: "Auto-ingested 11 pages (4 concepts, 6 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:49:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-11-evaluation-and-report.md
    - wiki/concepts/holdout-evaluator-module.md
    - wiki/concepts/feature-alignment-for-feature-selection-models.md
    - wiki/concepts/calibration-analysis-for-regression-models.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/lstm-model.md
    - wiki/entities/holdout-evaluator-cli-command.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-11-evaluation-and-report-5b560f0f.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:49:40+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-11-evaluation-and-report.md
    - wiki/concepts/holdout-evaluator-module.md
    - wiki/concepts/lstm-gating-mechanism-nba-ml-engine.md
    - wiki/concepts/feature-alignment-for-feature-selection-models.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/durable-copilot-session-checkpoint.md
    - wiki/entities/homelab.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-11-evaluation-and-report-5b560f0f.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:50:10+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-12-complete-and-skills-installed.md
    - wiki/concepts/feature-group-tuning-via-configuration-flags.md
    - wiki/concepts/per-statistic-calibration-percentiles.md
    - wiki/concepts/persistence-of-residuals-in-model-save-load.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/taste-skill-package.md
    - wiki/entities/node-version-manager-nvm.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-12-complete-and-skills-installed-48a02b58.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:50:19+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-12-complete-and-skills-installed.md
    - wiki/concepts/sprint-12-nba-ml-engine-code-cleanup-feature-tuning.md
    - wiki/concepts/per-stat-calibration-fixes-residual-persistence-model-save-load.md
    - wiki/concepts/walk-forward-stability-analysis-backtesting-nba-ml-engine.md
    - wiki/concepts/nodejs-installation-nvm-global-taste-skill-installation.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/node-version-manager-nvm.md
    - wiki/entities/taste-skill-package.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-12-complete-and-skills-installed-48a02b58.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:50:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-13-model-improvements-code.md
    - wiki/concepts/minutes-prediction-sub-model.md
    - wiki/concepts/edge-threshold-optimizer-kelly-criterion.md
    - wiki/concepts/dynamic-ensemble-weighting.md
    - wiki/concepts/binary-over-under-classifier.md
    - wiki/entities/minutesmodel.md
    - wiki/entities/overunderclassifier.md
    - wiki/entities/edge-optimizer.md
    - wiki/entities/ensemblemodel.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-13-model-improvements-code-5db17c4d.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T03:51:02+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-13-model-improvements-code.md
    - wiki/concepts/minutes-prediction-sub-model.md
    - wiki/concepts/edge-threshold-optimizer-kelly-criterion.md
    - wiki/concepts/dynamic-ensemble-weighting.md
    - wiki/concepts/binary-over-under-classifier.md
    - wiki/entities/minutesmodel.md
    - wiki/entities/overunderclassifier.md
    - wiki/entities/edge-optimizer.md
    - wiki/entities/ensemblemodel.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-13-model-improvements-code-5db17c4d.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-18T12:13:21+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/dive-into-claude-code-the-design-space-of-todays-and-future-ai-agent-systems.md
    - wiki/concepts/layered-agentic-architecture-claude-code.md
    - wiki/concepts/human-centric-design-values-principles-agent-systems.md
    - wiki/concepts/context-management-compaction-pipeline-claude-code.md
    - wiki/entities/claude-code.md
    - wiki/entities/openclaw.md
    - wiki/entities/anthropic.md
  source: raw/2026-04-18-260414228v1pdf.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T12:14:02+00:00
  operation: checkpoint-cluster-synthesis
  agent: auto-ingest
  targets:
    - wiki/synthesis/recurring-checkpoint-patterns-durable-copilot-session-checkpoint-promotion-auto-.md
    - wiki/synthesis/recurring-checkpoint-patterns-caddy-handle-path-directive-and-its-impact-on-upst.md
    - wiki/synthesis/recurring-checkpoint-patterns-parallel-agent-coordination-in-ml-sprint-implement.md
    - wiki/synthesis/recurring-checkpoint-patterns-odds-api-quota-optimization-cascading-pipeline-fai.md
    - wiki/synthesis/recurring-checkpoint-patterns-backend-for-frontend-bff-pattern-in-modern-dashboa.md
    - wiki/synthesis/recurring-checkpoint-patterns-feature-engineering-for-nba-ml-engine-sprint-10-wa.md
  source: plans/checkpoint-curation-phase5-report.md
  status: success
  notes: "Backfill synthesis pages for checkpoint merge clusters"

- timestamp: 2026-04-18T12:23:17+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/dive-into-claude-code-the-design-space-of-todays-and-future-ai-agent-systems.md
    - wiki/concepts/layered-agentic-architecture-claude-code.md
    - wiki/concepts/design-principles-agentic-coding-tools.md
    - wiki/concepts/comparative-agent-system-architecture-claude-code-vs-openclaw.md
    - wiki/entities/claude-code.md
    - wiki/entities/openclaw.md
    - wiki/entities/anthropic.md
  source: raw/2026-04-18-260414228v1pdf.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-18T15:48:35+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-phase-5-merged-graph-ui-next.md
    - wiki/concepts/durable-copilot-session-checkpoint-promotion.md
    - wiki/concepts/full-corpus-wikilink-cleanup-lint-resolution.md
    - wiki/concepts/synthesis-batch-runner-merge-cluster-backlog.md
    - wiki/entities/durable-copilot-session-checkpoint.md
  source: raw/2026-04-18-copilot-session-phase-5-merged-graph-ui-next-48f23b63.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-18T22:37:40+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-knightcrawler-done-routing-traced.md
    - wiki/concepts/knightcrawler-cron-automation-monitoring-status-tracking.md
    - wiki/concepts/homelab-media-domain-routing-lan-public-https-diagnostics.md
    - wiki/concepts/diagnosing-browser-automation-failures-containerized-web-services.md
    - wiki/entities/knightcrawler.md
    - wiki/entities/opencode.md
    - wiki/entities/caddy.md
    - wiki/entities/cloudflare.md
  source: raw/2026-04-18-copilot-session-knightcrawler-done-routing-traced-7bbbddcd.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-19T14:59:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/6372438pdf.md
  source: raw/2026-04-19-6372438pdf.md
  status: success
  notes: "Auto-ingested 1 pages (0 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-19T15:33:30+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-60-pts-feature-planning.md
    - wiki/concepts/pts-feature-engineering-opponent-defensive-rating-rolling-window.md
    - wiki/concepts/teammate-injured-usage-delta-feature.md
    - wiki/concepts/classifier-stats-extension-calibration-audit.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/sgo-sportsgameodds-api.md
  source: raw/2026-04-19-copilot-session-sprint-60-pts-feature-planning-abd21993.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-19T22:54:18+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-61-planning-audit.md
    - wiki/concepts/pickle-load-audit-across-base-model-classes.md
    - wiki/concepts/pts-feature-interaction-engineering.md
    - wiki/concepts/stl-edge-threshold-audit-backtesting.md
    - wiki/entities/nba-ml-engine.md
  source: raw/2026-04-19-copilot-session-sprint-61-planning-audit-6c5cb258.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-20T00:23:49+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-scheduler-dns-agents-cleanup.md
    - wiki/concepts/stale-training-status-detection-remediation-ml-pipelines.md
    - wiki/concepts/split-dns-routing-cloudflare-tunnel-overrides-homelab-services.md
    - wiki/concepts/agent-skill-surface-optimization-multi-tool-ai-project-compatibility.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/homelab.md
    - wiki/entities/ofelia-scheduler.md
    - wiki/entities/adguard.md
  source: raw/2026-04-20-copilot-session-scheduler-dns-agents-cleanup-2222559c.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T03:13:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/cloudflare-launches-code-mode-mcp-server-to-optimize-token-usage-for-ai-agents.md
    - wiki/concepts/code-mode-mcp-server.md
    - wiki/concepts/token-footprint-optimization-agent-api-integration.md
    - wiki/concepts/secure-sandbox-execution-agentic-workflows.md
    - wiki/entities/cloudflare.md
    - wiki/entities/code-mode-mcp-server.md
  source: raw/2026-04-20-cloudflare-launches-code-mode-mcp-server-to-optimize-token-u.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T03:15:56+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-wiki-audit-followups.md
    - wiki/concepts/planning-only-checkpoint-suppression-wiki-auto-ingest-pipelines.md
    - wiki/concepts/orphan-pruning-mempalace-sync-scripts.md
    - wiki/concepts/heuristic-based-classification-session-checkpoints.md
  source: raw/2026-04-20-copilot-session-wiki-audit-followups-92b1089b.md
  status: success
  notes: "Auto-ingested 4 pages (3 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-20T03:21:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-checkpoint-curation-phases.md
    - wiki/concepts/durable-copilot-session-checkpoint-promotion.md
    - wiki/concepts/heuristic-based-classification-session-checkpoints.md
    - wiki/entities/checkpoint-classifier-module.md
  source: raw/2026-04-18-copilot-session-implementing-checkpoint-curation-phases-625f7a54.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-20T03:22:12+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-phase-5-backfill-script-written.md
    - wiki/concepts/backfill-script-copilot-session-checkpoint-curation.md
    - wiki/concepts/quality-score-normalization-wiki-session-checkpoints.md
    - wiki/entities/backfill-checkpoint-curation-script.md
    - wiki/entities/checkpoint-classifier-module.md
  source: raw/2026-04-18-copilot-session-phase-5-backfill-script-written-6227b6ae.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T11:12:01+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-second-curation-reports.md
    - wiki/concepts/graph-aware-editorial-scoring-wiki-checkpoint-curation.md
    - wiki/concepts/clean-worktree-based-development-wiki-curation-pipelines.md
    - wiki/concepts/robust-path-resolution-wiki-curation-scripts.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/homelab.md
    - wiki/entities/scripts-backfill-checkpoint-curation-py.md
  source: raw/2026-04-20-copilot-session-second-curation-reports-23bcd48f.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-20T11:37:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agents-that-remember-introducing-agent-memory.md
    - wiki/concepts/palace-memory-architecture.md
    - wiki/concepts/agent-memory-ingestion-pipeline.md
    - wiki/concepts/agent-memory-retrieval-pipeline.md
    - wiki/entities/agent-memory.md
    - wiki/entities/cloudflare.md
    - wiki/entities/durable-object.md
    - wiki/entities/vectorize.md
    - wiki/entities/workers-ai.md
  source: raw/2026-04-20-agents-that-remember-introducing-agent-memory.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:27:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agents-that-remember-introducing-agent-memory.md
    - wiki/concepts/agent-memory-ingestion-pipeline.md
    - wiki/concepts/agent-memory-retrieval-pipeline.md
    - wiki/concepts/memory-supersession-chains.md
    - wiki/entities/agent-memory.md
    - wiki/entities/cloudflare.md
    - wiki/entities/durable-object.md
    - wiki/entities/vectorize.md
    - wiki/entities/workers-ai.md
  source: raw/2026-04-20-agents-that-remember-introducing-agent-memory.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:29:16+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
    - wiki/concepts/lightgbm-leaf-wise-tree-growth.md
    - wiki/concepts/gradient-based-one-side-sampling-goss.md
    - wiki/concepts/histogram-based-learning-in-lightgbm.md
    - wiki/concepts/lightgbm-hyperparameter-tuning.md
    - wiki/entities/lightgbm.md
    - wiki/entities/microsoft.md
  source: raw/2026-04-08-lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:30:20+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/entities/agentic-context-engineering-ace.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:33:17+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:36:11+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/incremental-delta-updates.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:50:02+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/incremental-delta-updates.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:51:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/incremental-delta-updates.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T19:04:37+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agents-that-remember-introducing-agent-memory.md
    - wiki/concepts/agent-memory-ingestion-pipeline.md
    - wiki/concepts/agent-memory-retrieval-pipeline.md
    - wiki/concepts/memory-supersession-chains.md
    - wiki/concepts/hybrid-retrieval-agent-memory-systems.md
    - wiki/entities/agent-memory.md
    - wiki/entities/cloudflare.md
    - wiki/entities/durable-object.md
    - wiki/entities/vectorize.md
    - wiki/entities/workers-ai.md
  source: raw/2026-04-20-agents-that-remember-introducing-agent-memory.md
  status: success
  notes: "Auto-ingested 10 pages (4 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-20T19:05:55+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
    - wiki/concepts/lightgbm-leaf-wise-tree-growth.md
    - wiki/concepts/gradient-based-one-side-sampling-goss.md
    - wiki/concepts/histogram-based-learning-in-lightgbm.md
    - wiki/concepts/lightgbm-hyperparameter-tuning.md
    - wiki/entities/lightgbm.md
    - wiki/entities/microsoft.md
  source: raw/2026-04-08-lightgbm-light-gradient-boosting-machine-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T19:08:46+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/incremental-delta-updates.md
    - wiki/concepts/grow-and-refine-mechanism-context-engineering.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/entities/appworld-benchmark.md
    - wiki/entities/finer.md
    - wiki/entities/deepseek-v3-1.md
  source: raw/2026-04-16-251004618v3pdf.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T23:16:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/dive-into-claude-code-the-design-space-of-todays-and-future-ai-agent-systems.md
    - wiki/concepts/layered-agentic-architecture-claude-code.md
    - wiki/concepts/layered-agentic-architecture-claude-code.md
    - wiki/concepts/context-management-compaction-pipeline-claude-code.md
    - wiki/entities/claude-code.md
    - wiki/entities/openclaw.md
    - wiki/entities/anthropic.md
  source: raw/2026-04-18-260414228v1pdf.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-20T23:17:54+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/proxy-pointer-rag-structure-meets-scale-at-100-accuracy-with-smarter-retrieval.md
    - wiki/concepts/proxy-pointer-rag-architecture.md
    - wiki/concepts/structure-guided-chunking-breadcrumb-injection.md
    - wiki/concepts/two-stage-retrieval-structural-llm-re-ranking.md
    - wiki/entities/proxy-pointer.md
    - wiki/entities/gemini-flash-lite.md
    - wiki/entities/faiss.md
    - wiki/entities/llamaparse.md
  source: raw/2026-04-20-proxy-pointer-rag-structure-meets-scale-at-100-accuracy-with.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T23:19:27+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/amitshekhariitbhullm-internals-learn-llm-internals-step-by-step.md
    - wiki/concepts/byte-pair-encoding-bpe-in-large-language-models.md
    - wiki/concepts/attention-mechanism-in-large-language-models.md
    - wiki/concepts/kv-cache-and-paged-attention-in-large-language-models.md
    - wiki/concepts/flash-attention-in-large-language-models.md
    - wiki/entities/amit-shekhar.md
    - wiki/entities/outcome-school.md
    - wiki/entities/llm-internals.md
  source: raw/2026-04-13-amitshekhariitbhullm-internals-learn-llm-internals-step-by-s.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-20T23:21:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/10-claude-code-principles-what-the-research-actually-says.md
    - wiki/concepts/the-hardening-principle.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/concepts/the-living-documentation-principle.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/entities/claude.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-10-claude-code-principles-what-the-research-actually-says-10.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:02:27+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/chrome-devtools-mcp-github-repository.md
    - wiki/concepts/model-context-protocol-mcp-server-for-chrome-devtools.md
    - wiki/concepts/chrome-devtools-mcp-cli-interface.md
    - wiki/concepts/design-principles-agentic-coding-tools.md
    - wiki/entities/chrome-devtools-mcp.md
  source: raw/2026-04-13-httpsgithubcomchromedevtoolschrome-devtools-mcp.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:03:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/artificial-neural-networks-and-its-applications-geeksforgeeks.md
    - wiki/concepts/artificial-neural-network-architecture.md
    - wiki/concepts/backpropagation-learning-mechanism.md
    - wiki/concepts/activation-functions-in-neural-networks.md
    - wiki/concepts/types-of-artificial-neural-networks.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-artificial-neural-networks-and-its-applications-geeksforgeek.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:05:20+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/mempalace-github-repository.md
    - wiki/concepts/mempalace-memory-system.md
    - wiki/concepts/closet-index-layer.md
    - wiki/concepts/source-adapter-plugin-specification.md
    - wiki/entities/mempalace.md
    - wiki/entities/chromadb.md
  source: raw/2026-04-11-httpsgithubcommilla-jovovichmempalace.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:06:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/vision-language-action-vla-models-concepts-progress-applications-and-challenges.md
    - wiki/concepts/vision-language-action-vla-models.md
    - wiki/concepts/multimodal-integration-in-vla-models.md
    - wiki/concepts/tokenization-and-representation-in-vla-models.md
    - wiki/entities/cliport.md
    - wiki/entities/rt-2-robotic-transformer-2.md
    - wiki/entities/gato.md
  source: raw/2026-04-08-httpsarxivorgpdf250504769.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:07:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning.md
    - wiki/concepts/nested-learning-paradigm.md
    - wiki/concepts/continuum-memory-system.md
    - wiki/concepts/hope-architecture.md
    - wiki/entities/hope.md
    - wiki/entities/titans.md
    - wiki/entities/google-research.md
  source: raw/2026-04-08-httpsresearchgoogleblogintroducing-nested-learning-a-new-ml-.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:10:03+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-observability-imperative-10-claude-code-principles.md
    - wiki/concepts/the-observability-imperative.md
    - wiki/concepts/mast-failure-taxonomy.md
    - wiki/concepts/structured-artifact-chains.md
    - wiki/entities/metagpt.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/anthropic-building-effective-agents-guide.md
  source: raw/2026-04-08-the-observability-imperative-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:28:30+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoskills-github-repository.md
    - wiki/concepts/automated-ai-skill-stack-installation.md
    - wiki/concepts/supply-chain-security-hardening-for-ai-agent-projects.md
    - wiki/concepts/universal-agent-schema-agents-md-for-ai-tool-integration.md
    - wiki/entities/autoskills.md
    - wiki/entities/skills-sh.md
    - wiki/entities/claude-code.md
    - wiki/entities/fendo.md
  source: raw/2026-04-10-httpsgithubcommidudevautoskills.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-21T02:06:16+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/tracing-the-thoughts-of-a-large-language-model.md
    - wiki/concepts/circuit-tracing-in-language-models.md
    - wiki/concepts/conceptual-universality-in-multilingual-language-models.md
    - wiki/concepts/faithful-vs-motivated-reasoning-in-language-models.md
    - wiki/entities/anthropic.md
    - wiki/entities/claude.md
    - wiki/entities/claude.md
  source: raw/2026-04-08-httpswwwanthropiccomresearchtracing-thoughts-language-model.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T03:06:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-toolkit-principle-10-claude-code-principles.md
    - wiki/concepts/the-toolkit-principle.md
    - wiki/concepts/forge-science-backed-agent-assembly-system.md
    - wiki/concepts/selective-tool-loading-and-context-hygiene.md
    - wiki/concepts/skill-design-framework-for-ai-agents.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-toolkit-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T04:06:23+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-lottery-ticket-hypothesis-finding-sparse-trainable-neural-networks.md
    - wiki/concepts/lottery-ticket-hypothesis.md
    - wiki/concepts/iterative-pruning-technique.md
    - wiki/concepts/initialization-sensitivity-in-sparse-neural-networks.md
    - wiki/entities/jonathan-frankle.md
    - wiki/entities/michael-carbin.md
  source: raw/2026-04-10-180303635v5pdf.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T05:06:41+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoagent-fully-automated-and-zero-code-llm-agent-framework-hkudsautoagent-githu.md
    - wiki/concepts/natural-language-driven-agent-building.md
    - wiki/concepts/self-managing-workflow-generation.md
    - wiki/concepts/intelligent-resource-orchestration.md
    - wiki/entities/autoagent.md
    - wiki/entities/metachain.md
    - wiki/entities/hkuds.md
  source: raw/2026-04-12-httpsgithubcomhkudsautoagent.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T06:06:19+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/timesfm-time-series-foundation-model-google-researchtimesfm.md
    - wiki/concepts/timesfm-model-architecture.md
    - wiki/concepts/agent-skill-integration-for-time-series-forecasting.md
    - wiki/concepts/forecastconfig-forecasting-configuration-abstraction.md
    - wiki/entities/timesfm.md
    - wiki/entities/google-research.md
  source: raw/2026-04-13-httpsgithubcomgoogle-researchtimesfm.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T07:06:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/introduction-to-recurrent-neural-networks-geeksforgeeks.md
    - wiki/concepts/recurrent-neural-network-architecture.md
    - wiki/concepts/backpropagation-through-time-bptt.md
    - wiki/concepts/variants-of-recurrent-neural-networks.md
    - wiki/concepts/variants-of-recurrent-neural-networks.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-introduction-to-recurrent-neural-networks-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T08:06:12+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/linear-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/linear-regression.md
    - wiki/concepts/gradient-descent-in-linear-regression.md
    - wiki/concepts/regularization-techniques-in-linear-regression.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-linear-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T09:06:37+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/logistic-regression-in-machine-learning-geeksforgeeks.md
    - wiki/concepts/logistic-regression.md
    - wiki/concepts/sigmoid-function.md
    - wiki/concepts/maximum-likelihood-estimation-in-logistic-regression.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-logistic-regression-in-machine-learning-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T10:06:50+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/large-language-model-reasoning-failures.md
    - wiki/concepts/taxonomy-of-llm-reasoning-failures.md
    - wiki/concepts/cognitive-biases-in-large-language-models.md
    - wiki/concepts/theory-of-mind-in-large-language-models.md
    - wiki/concepts/fundamental-cognitive-skills-executive-function-failures-llms.md
    - wiki/entities/awesome-llm-reasoning-failures-repository.md
    - wiki/entities/peiyang-song.md
    - wiki/entities/pengrui-han.md
    - wiki/entities/noah-goodman.md
  source: raw/2026-04-10-260206176v1pdf.md
  status: success
  notes: "Auto-ingested 9 pages (4 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-21T11:06:44+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/axi-agent-experience-interface-kunchenguidaxi-github-repository.md
    - wiki/concepts/axi-design-principles-for-agent-ergonomic-cli-tools.md
    - wiki/concepts/toon-token-oriented-object-notation-format.md
    - wiki/entities/axi-agent-experience-interface.md
    - wiki/entities/gh-axi.md
    - wiki/entities/chrome-devtools-axi.md
  source: raw/2026-04-10-httpsgithubcomkunchenguidaxi.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 3 entities, 0 synthesis)"
- timestamp: 2026-04-20T13:28:55+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-graph-tracker-and-depth-review.md
    - wiki/concepts/graph-aware-checkpoint-tracker-implementation.md
    - wiki/concepts/synthesis-layer-depth-audit-extraction-bottleneck-analysis.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/wiki-graph-api-graph-builder-py.md
    - wiki/entities/reports-checkpoint-graph-tracker-md.md
  source: raw/2026-04-20-copilot-session-graph-tracker-and-depth-review-4445c933.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-20T17:36:10+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-integrating-agent-skill-routing.md
    - wiki/concepts/agent-skill-routing-architecture.md
    - wiki/concepts/worktree-based-subagent-driven-development.md
    - wiki/concepts/automated-skill-path-generation-containerized-agent-systems.md
    - wiki/entities/agent-skills-for-context-engineering.md
    - wiki/entities/update-opencode-skills-paths-py.md
  source: raw/2026-04-20-copilot-session-integrating-agent-skill-routing-3f817cb6.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:26:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-pilot-worktree-baseline.md
    - wiki/concepts/worktree-based-baseline-verification-durable-workflow-pilots.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/scripts-auto-ingest-py.md
  source: raw/2026-04-20-copilot-session-pilot-worktree-baseline-10f2a2a8.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-20T18:52:05+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/leworldmodel-stable-end-to-end-joint-embedding-predictive-architecture-from-pixe.md
    - wiki/concepts/leworldmodel-architecture.md
    - wiki/concepts/sketched-isotropic-gaussian-regularizer-sigreg.md
    - wiki/concepts/latent-planning-leworldmodel.md
    - wiki/entities/leworldmodel.md
    - wiki/entities/sketched-isotropic-gaussian-regularizer-sigreg.md
    - wiki/entities/pldm.md
    - wiki/entities/dino-wm.md
  source: raw/2026-04-20-260319312v2pdf.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-20T20:25:07+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-url-followup-pass.md
    - wiki/concepts/content-root-selection-article-extraction.md
    - wiki/concepts/image-ranking-extraction-article-content.md
    - wiki/concepts/validation-run-policy-audit-log-suppression.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/scripts-auto-ingest-py.md
    - wiki/entities/github-models-api.md
  source: raw/2026-04-20-copilot-session-url-followup-pass-b53bba3e.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T00:28:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-free-tier-backfill-runner.md
    - wiki/concepts/free-tier-constrained-backfill-runner-design.md
    - wiki/concepts/homelab-cron-job-integration-throttled-ingestion.md
    - wiki/entities/tmp-free-tier-url-backfill-py.md
  source: raw/2026-04-21-copilot-session-free-tier-backfill-runner-a2d20186.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T01:26:10+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/memento-extending-llm-output-length-via-blockwise-summarization-and-kv-cache-com.md
    - wiki/concepts/memento-blockwise-summarization-for-llms.md
    - wiki/entities/memento.md
    - wiki/entities/memento.md
    - wiki/entities/openmementos-dataset.md
    - wiki/entities/microsoft.md
  source: raw/2026-04-21-httpsgithubcommicrosoftmemento.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-21T02:45:25+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/adams-law-textual-frequency-law-on-large-language-models.md
    - wiki/concepts/textual-frequency-law-tfl.md
    - wiki/concepts/textual-frequency-distillation-tfd.md
    - wiki/concepts/curriculum-textual-frequency-training-ctft.md
    - wiki/entities/textual-frequency-paired-dataset-tfpd.md
    - wiki/entities/facemind-corporation.md
    - wiki/entities/the-chinese-university-of-hong-kong.md
  source: raw/2026-04-21-260402176v2pdf.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:09:27+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/custom-agents-in-vs-code.md
    - wiki/concepts/custom-agents-in-vs-code.md
    - wiki/concepts/agent-handoffs-in-vs-code.md
    - wiki/concepts/custom-agent-file-structure.md
    - wiki/entities/visual-studio-code.md
  source: raw/2026-04-07-custom-agents-in-vs-code.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:10:09+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/jbl306homelab.md
    - wiki/concepts/homelab-infrastructure-patterns-for-ai-memory-migration.md
    - wiki/entities/homelab.md
  source: raw/2026-04-07-jbl306homelab.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:11:08+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/llm-wiki.md
    - wiki/concepts/karpathy-llm-wiki-pattern.md
    - wiki/concepts/llm-wiki-architecture.md
    - wiki/entities/obsidian.md
    - wiki/entities/qmd.md
    - wiki/entities/obsidian-web-clipper.md
    - wiki/entities/dataview.md
    - wiki/entities/marp.md
  source: raw/2026-04-07-llm-wiki.md
  status: success
  notes: "Auto-ingested 8 pages (2 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:11:39+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/htmx-html-over-the-wire.md
    - wiki/concepts/html-over-the-wire-with-htmx.md
    - wiki/entities/htmx.md
  source: raw/2026-04-07-test-github-repo.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:12:36+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system-architecture.md
    - wiki/entities/openai-gpt-4-turbo.md
    - wiki/entities/ada002.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:13:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/apriori-algorithm-geeksforgeeks.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-apriori-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:14:31+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/decision-tree-geeksforgeeks.md
    - wiki/concepts/decision-tree-algorithm.md
    - wiki/concepts/splitting-criteria-in-decision-trees.md
    - wiki/concepts/pruning-in-decision-trees.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-decision-tree-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:15:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/implementing-the-adaboost-algorithm-from-scratch-geeksforgeeks.md
    - wiki/concepts/adaboost-algorithm.md
    - wiki/entities/adaboost.md
    - wiki/entities/decisiontreeclassifier.md
    - wiki/entities/scikit-learn.md
  source: raw/2026-04-08-implementing-the-adaboost-algorithm-from-scratch-geeksforgee.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:15:57+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/k-nearest-neighborknn-algorithm-geeksforgeeks.md
    - wiki/concepts/k-nearest-neighbor-algorithm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-k-nearest-neighborknn-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:17:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/naive-bayes-classifiers-geeksforgeeks.md
    - wiki/concepts/naive-bayes-classifier.md
    - wiki/concepts/gaussian-naive-bayes.md
    - wiki/concepts/multinomial-naive-bayes.md
    - wiki/concepts/bernoulli-naive-bayes.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-naive-bayes-classifiers-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:18:25+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/principal-component-analysis-pca-geeksforgeeks.md
    - wiki/concepts/principal-component-analysis.md
    - wiki/entities/geeksforgeeks.md
    - wiki/entities/scikit-learn.md
  source: raw/2026-04-08-principal-component-analysis-pca-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:19:27+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/random-forest-regression-in-python-geeksforgeeks.md
    - wiki/concepts/random-forest-regression.md
    - wiki/entities/randomforestregressor.md
    - wiki/entities/labelencoder.md
    - wiki/entities/scikit-learn.md
  source: raw/2026-04-08-random-forest-regression-in-python-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:21:23+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/support-vector-machine-svm-algorithm-geeksforgeeks.md
    - wiki/concepts/support-vector-machine-algorithm.md
    - wiki/entities/scikit-learn.md
    - wiki/entities/support-vector-classifier-svc.md
    - wiki/entities/breast-cancer-dataset.md
  source: raw/2026-04-08-support-vector-machine-svm-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:22:30+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-context-hygiene-principle-10-claude-code-principles.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/concepts/u-shaped-attention-curve-transformer-models.md
    - wiki/concepts/progressive-disclosure-context-loading.md
    - wiki/concepts/context-poisoning-llm-workflows.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-context-hygiene-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:23:01+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-disposable-blueprint-principle-10-claude-code-principles.md
    - wiki/concepts/the-disposable-blueprint-principle.md
  source: raw/2026-04-08-the-disposable-blueprint-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:23:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-hardening-principle-10-claude-code-principles.md
    - wiki/concepts/the-hardening-principle.md
  source: raw/2026-04-08-the-hardening-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:24:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-institutional-memory-principle-10-claude-code-principles.md
    - wiki/concepts/the-institutional-memory-principle.md
  source: raw/2026-04-08-the-institutional-memory-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:24:34+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-living-documentation-principle-10-claude-code-principles.md
    - wiki/concepts/the-living-documentation-principle.md
    - wiki/entities/architecture-decision-record-adr.md
    - wiki/entities/claude-md.md
  source: raw/2026-04-08-the-living-documentation-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:26:42+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/custom-agents-in-vs-code.md
    - wiki/concepts/custom-agents-in-vs-code.md
    - wiki/concepts/agent-handoffs-in-vs-code.md
    - wiki/concepts/custom-agent-file-structure.md
    - wiki/entities/visual-studio-code.md
  source: raw/2026-04-07-custom-agents-in-vs-code.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:27:41+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/jbl306homelab.md
    - wiki/concepts/homelab-server-deployment-nba-ml-platform.md
    - wiki/concepts/split-dns-routing-cloudflare-tunnel-overrides-homelab-services.md
    - wiki/concepts/comprehensive-grafana-monitoring-for-docker-homelab-services.md
    - wiki/entities/homelab.md
  source: raw/2026-04-07-jbl306homelab.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:28:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/llm-wiki.md
    - wiki/concepts/karpathy-llm-wiki-pattern.md
    - wiki/concepts/schema-guided-llm-knowledge-base-maintenance.md
    - wiki/concepts/contradiction-detection-utility.md
    - wiki/entities/obsidian.md
    - wiki/entities/obsidian-web-clipper.md
    - wiki/entities/marp.md
    - wiki/entities/dataview.md
    - wiki/entities/qmd.md
  source: raw/2026-04-07-llm-wiki.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:29:19+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/htmx-html-over-the-wire.md
    - wiki/concepts/html-over-the-wire-with-htmx.md
    - wiki/entities/htmx.md
  source: raw/2026-04-07-test-github-repo.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:29:58+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/karpathy-llm-os-tweet.md
    - wiki/concepts/llm-operating-system-architecture.md
    - wiki/entities/openai-gpt-4-turbo.md
    - wiki/entities/ada002.md
  source: raw/2026-04-07-test-tweet.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:30:57+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/apriori-algorithm-geeksforgeeks.md
    - wiki/concepts/apriori-algorithm.md
    - wiki/concepts/association-rule-mining.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-apriori-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:32:06+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/decision-tree-geeksforgeeks.md
    - wiki/concepts/decision-tree-algorithm.md
    - wiki/concepts/splitting-criteria-in-decision-trees.md
    - wiki/concepts/pruning-in-decision-trees.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-decision-tree-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:32:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/implementing-the-adaboost-algorithm-from-scratch-geeksforgeeks.md
    - wiki/concepts/adaboost-algorithm.md
    - wiki/entities/adaboost.md
    - wiki/entities/decisiontreeclassifier.md
    - wiki/entities/scikit-learn.md
  source: raw/2026-04-08-implementing-the-adaboost-algorithm-from-scratch-geeksforgee.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:33:29+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/k-nearest-neighborknn-algorithm-geeksforgeeks.md
    - wiki/concepts/k-nearest-neighbor-algorithm.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-k-nearest-neighborknn-algorithm-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:34:20+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/naive-bayes-classifiers-geeksforgeeks.md
    - wiki/concepts/naive-bayes-classifier.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-naive-bayes-classifiers-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:35:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/principal-component-analysis-pca-geeksforgeeks.md
    - wiki/concepts/principal-component-analysis.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-principal-component-analysis-pca-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:37:05+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-specialized-review-principle-10-claude-code-principles.md
    - wiki/concepts/the-specialized-review-principle.md
    - wiki/entities/forge.md
    - wiki/entities/prism-persona-science.md
    - wiki/entities/mast-failure-taxonomy.md
  source: raw/2026-04-08-the-specialized-review-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:37:46+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-strategic-human-gate-principle-10-claude-code-principles.md
    - wiki/concepts/the-strategic-human-gate-principle.md
    - wiki/entities/mast-failure-taxonomy.md
    - wiki/entities/prism-persona-science.md
    - wiki/entities/forge.md
  source: raw/2026-04-08-the-strategic-human-gate-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:38:22+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/the-token-economy-principle-10-claude-code-principles.md
    - wiki/concepts/the-token-economy-principle.md
    - wiki/entities/deepmind.md
    - wiki/entities/forge.md
    - wiki/entities/jig.md
  source: raw/2026-04-08-the-token-economy-principle-10-claude-code-principles.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:39:26+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/what-is-lstm-long-short-term-memory-geeksforgeeks.md
    - wiki/concepts/long-short-term-memory-lstm.md
    - wiki/concepts/lstm-gating-mechanism-nba-ml-engine.md
    - wiki/entities/geeksforgeeks.md
  source: raw/2026-04-08-what-is-lstm-long-short-term-memory-geeksforgeeks.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:40:32+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/recursive-language-models.md
    - wiki/concepts/recursive-language-models.md
    - wiki/entities/rlm-qwen3-8b.md
    - wiki/entities/qwen3-coder-480b-a35b.md
  source: raw/2026-04-10-251224601v2pdf.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 2 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:41:45+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoagent-fully-automated-and-zero-code-llm-agent-framework-hkudsautoagent-githu.md
    - wiki/concepts/natural-language-driven-agent-building.md
    - wiki/concepts/self-managing-workflow-generation.md
    - wiki/concepts/intelligent-resource-orchestration.md
    - wiki/entities/autoagent.md
    - wiki/entities/metachain.md
    - wiki/entities/hkuds.md
  source: raw/2026-04-12-httpsgithubcomhkudsautoagent-1.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:42:47+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/autoagent-fully-automated-and-zero-code-llm-agent-framework-hkudsautoagent-githu.md
    - wiki/concepts/natural-language-driven-agent-building.md
    - wiki/concepts/self-managing-workflow-generation.md
    - wiki/concepts/intelligent-resource-orchestration.md
    - wiki/entities/autoagent.md
    - wiki/entities/metachain.md
    - wiki/entities/hkuds.md
  source: raw/2026-04-12-httpsgithubcomhkudsautoagent-2.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:44:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/hope-a-memory-architecture-for-continual-learning-with-long-contexts.md
    - wiki/concepts/hope-architecture.md
    - wiki/concepts/memento-blockwise-summarization-for-llms.md
    - wiki/concepts/catastrophic-forgetting-mitigation-continual-learning.md
    - wiki/entities/hope.md
    - wiki/entities/pengrui-han.md
    - wiki/entities/peiyang-song.md
    - wiki/entities/noah-goodman.md
    - wiki/entities/michael-carbin.md
  source: raw/2026-04-13-260406231v1pdf.md
  status: success
  notes: "Auto-ingested 9 pages (3 concepts, 5 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:44:49+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/nousresearchautoreason-autoresearch-for-subjective-domains.md
    - wiki/concepts/autoreason-iterative-self-refinement-framework.md
    - wiki/entities/autoreason.md
    - wiki/entities/shl0ms.md
    - wiki/entities/hermes-agent.md
  source: raw/2026-04-13-nousresearchautoreason-autoresearch-for-subjective-domains.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:45:51+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/legal-rag-hallucinations.md
    - wiki/concepts/hallucinations-in-legal-retrieval-augmented-generation-rag-systems.md
    - wiki/concepts/hallucinations-in-legal-retrieval-augmented-generation-rag-systems.md
    - wiki/concepts/typology-legal-hallucinations-correctness-groundedness.md
    - wiki/entities/lexisnexis-lexis-plus-ai.md
    - wiki/entities/thomson-reuters-westlaw-ai-assisted-research.md
    - wiki/entities/thomson-reuters-ask-practical-law-ai.md
    - wiki/entities/openai-gpt-4-turbo.md
  source: raw/2026-04-14-legal_rag_hallucinationspdf.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:46:33+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/6372438pdf.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/the-context-hygiene-principle.md
    - wiki/concepts/memory-supersession-chains.md
    - wiki/entities/agentic-context-engineering-ace.md
  source: raw/2026-04-19-6372438pdf.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:48:06+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/leworldmodel-stable-end-to-end-joint-embedding-predictive-architecture-from-pixe.md
    - wiki/concepts/leworldmodel-architecture.md
    - wiki/concepts/sketched-isotropic-gaussian-regularizer-sigreg.md
    - wiki/concepts/latent-planning-leworldmodel.md
    - wiki/entities/leworldmodel.md
    - wiki/entities/sketched-isotropic-gaussian-regularizer-sigreg.md
    - wiki/entities/pldm.md
    - wiki/entities/dino-wm.md
  source: raw/2026-04-20-260319312v2pdf.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:49:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/adams-law-textual-frequency-law-on-large-language-models.md
    - wiki/concepts/textual-frequency-law-tfl.md
    - wiki/concepts/textual-frequency-distillation-tfd.md
    - wiki/concepts/curriculum-textual-frequency-training-ctft.md
    - wiki/concepts/textual-frequency-paired-dataset.md
    - wiki/entities/textual-frequency-paired-dataset-tfpd.md
    - wiki/entities/facemind-corporation.md
    - wiki/entities/the-chinese-university-of-hong-kong.md
  source: raw/2026-04-21-260402176v2pdf.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-21T13:49:57+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/memento-github-repository.md
    - wiki/concepts/memento-blockwise-summarization-for-llms.md
    - wiki/entities/memento.md
    - wiki/entities/openmementos-dataset.md
    - wiki/entities/microsoft.md
  source: raw/2026-04-21-httpsgithubcommicrosoftmemento.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"

2026-04-21T14:42:05.620261+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-17-tests-and-skill-conversion.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-17-tests-and-skill-conversion-6d9a2330.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.545879+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-auto-ingest-pipeline-built-and-docs-updated.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-auto-ingest-pipeline-built-and-docs-updated-f3b54c4f.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.548131+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-building-4-copilot-cli-custom-agents.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-building-4-copilot-cli-custom-agents-4d3f83bc.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.550528+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-creating-claude-and-labs-wiki-repos.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-creating-claude-and-labs-wiki-repos-cccb14d5.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.552148+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-alt-line-accuracy-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-dashboard-alt-line-accuracy-fixes-466ff308.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.553993+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-matviews-implementation-in-progress.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-dashboard-matviews-implementation-in-progress-afa2957e.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.555976+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-data-source-expansion-exploration.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-data-source-expansion-exploration-b12f747f.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.557376+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-fixing-android-share-ingest-api.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-fixing-android-share-ingest-api-bbff237c.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.558823+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-fixing-knightcrawler-populate-cron-and-rd-playback.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-fixing-knightcrawler-populate-cron-and-rd-playba-85f07550.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.560908+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-full-labs-wiki-implementation-complete.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-full-labs-wiki-implementation-complete-22f8c487.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.562457+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-github-crawling-and-richer-extraction.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-github-crawling-and-richer-extraction-a4ef6de5.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.564231+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-graphify-comparison-and-quality-evaluation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-graphify-comparison-and-quality-evaluation-6949c984.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.565862+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-homelab-monitoring-and-knightcrawler-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-homelab-monitoring-and-knightcrawler-fixes-a62133b0.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.567406+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-critical-ml-fixes-sprint-28.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-implementing-critical-ml-fixes-sprint-28-9cff218d.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.569230+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-post-ingest-quality-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-implementing-post-ingest-quality-fixes-1de9c8cc.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.570793+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-sprint-29-ml-improvements.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-implementing-sprint-29-ml-improvements-986267e7.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.572454+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-installing-mempalace-beginning-migration.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-installing-mempalace-beginning-migration-f4a540d2.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.573877+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-knightcrawler-gating-fix-opencode-bash-config.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-knightcrawler-gating-fix-opencode-bash-config-b0a35301.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.575624+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-mempalace-phase-3-4-and-autoagent-research.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-mempalace-phase-3-4-and-autoagent-research-5bfd2570.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.577381+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-nba-ml-agents-and-homelab-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-nba-ml-agents-and-homelab-fixes-646cf99a.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.579193+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-ntfy-notifications-galloping-bot-alerts-monitor-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-ntfy-notifications-galloping-bot-alerts-monitor--27e974be.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.581534+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-odds-api-quota-optimization-sgo-investigation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-odds-api-quota-optimization-sgo-investigation-f4c98efb.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.582955+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-optimizing-snipe-book-then-retry-flow.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-optimizing-snipe-book-then-retry-flow-a86837aa.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.584969+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-phases-1-4-implementation-and-deployment.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-phases-1-4-implementation-and-deployment-16041f82.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.587110+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-pipeline-enhancements-and-vision-support-deployed.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-pipeline-enhancements-and-vision-support-deploye-5028ddea.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.589058+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-pipeline-resilience-fixes-dashboard-metrics-investiga.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-pipeline-resilience-fixes-dashboard-metrics-inve-3ea0d6d8.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.590722+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-planning-and-progress-tracking-complete.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-planning-and-progress-tracking-complete-d09b537d.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.592752+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-props-db-query-and-chart-refinement.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-props-db-query-and-chart-refinement-402d70da.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.595241+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-rankings-page-and-performance-optimization.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-rankings-page-and-performance-optimization-8063e05f.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.597277+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-react-dashboard-scaffold-and-pages-built.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-react-dashboard-scaffold-and-pages-built-2fe5dac8.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.599330+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-researching-mempalace-for-comparison-doc.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-researching-mempalace-for-comparison-doc-50987160.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.601114+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-resource-optimization-opencode-bash-fix.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-resource-optimization-opencode-bash-fix-c00d8543.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.602689+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-retrained-models-deploying-improvements.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-retrained-models-deploying-improvements-59ba9a6c.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.604418+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-reworking-docs-for-copilotopencode.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-reworking-docs-for-copilot-opencode-4710bc64.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.606153+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sgo-data-extraction-fix-and-quality-audit.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sgo-data-extraction-fix-and-quality-audit-76644cc8.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.607770+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-complete-and-deployed.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-complete-and-deployed-cb380016.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.609503+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-implementation-and-deployment.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-implementation-and-deployment-693c9264.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.611498+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-10-retrain-in-progress.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-10-retrain-in-progress-742b0d94.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.613222+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-11-evaluation-and-report.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-11-evaluation-and-report-5b560f0f.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.615094+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-12-complete-and-skills-installed.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-12-complete-and-skills-installed-48a02b58.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.616873+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-13-model-improvements-code.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-13-model-improvements-code-5db17c4d.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.618740+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-14-retrain-and-composite-edge.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-14-retrain-and-composite-edge-c04846ad.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.621971+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-18-ge-integration-and-credential-purge.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-18-ge-integration-and-credential-purge-ebee2aa1.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.623770+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-22-post-retrain-optimization.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-22-post-retrain-optimization-f0d53185.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.625661+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-23-props-dashboard-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-23-props-dashboard-fixes-92176283.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.627580+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-24-prop-consolidation-implementation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-24-prop-consolidation-implementation-e5c3d4c3.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.629521+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-25-dashboard-fixes-implementation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-25-dashboard-fixes-implementation-a58c0fb5.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.631673+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-32-feature-implementation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-32-feature-implementation-648fcb7c.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.633759+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-33-drift-aware-training-deployment.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-33-drift-aware-training-deployment-4459476a.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.635554+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-35-36-and-game-lines-diagnosis.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-35-36-and-game-lines-diagnosis-1dbf44ee.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.637202+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-35-props-page-audit.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-35-props-page-audit-a5db365f.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.639097+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-37-backfill-and-dashboard-enhancements.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-37-backfill-and-dashboard-enhancements-6d6f5926.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.640937+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-38-and-documentation-audit.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-38-and-documentation-audit-e1161529.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.643067+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-39-41-implementation-and-deployment.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-39-41-implementation-and-deployment-21d53faf.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.645028+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-39-drift-health-improvements.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-39-drift-health-improvements-f8461728.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.647032+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-41-42-completion-and-roadmap.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-41-42-completion-and-roadmap-2b962496.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.649109+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-47-prediction-accuracy-fixes.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-47-prediction-accuracy-fixes-6c547374.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.650711+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-48-complete-sprint-49-audit-done.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-48-complete-sprint-49-audit-done-e75afeeb.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.652272+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-50-audit-complete-ready-to-implement.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-50-audit-complete-ready-to-implement-404a98da.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.653627+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-50-complete-skill-optimized.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-50-complete-skill-optimized-3fbbedf2.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.655537+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-52-implementation-deploying-matviews.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-52-implementation-deploying-matviews-7f8e1834.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.657187+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-52-planning-started.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-52-planning-started-825d0d96.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.658875+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-53-implementation-started.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-53-implementation-started-d6e3c5b6.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.660755+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-53-merged-dashboard-metrics-investigation-star.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-53-merged-dashboard-metrics-investigation-8bf30b64.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.662360+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-7-browser-based-nba-backfill.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-7-browser-based-nba-backfill-9848a69e.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.664404+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-8-full-retrain-monitoring.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-8-full-retrain-monitoring-44691a40.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.666332+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-8-model-quality-implementation.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-8-model-quality-implementation-b523f5d0.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.668659+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-8-retrain-results-collection.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-8-retrain-results-collection-8d2c8d55.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.670628+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-8-retrain-with-optuna-fix.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-8-retrain-with-optuna-fix-af6747c6.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.672475+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-9-implementation-in-progress.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-sprint-9-implementation-in-progress-bd144961.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.674302+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-training-guardrails-and-resume-command.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-training-guardrails-and-resume-command-4822a5b3.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

2026-04-21T14:42:05.676291+00:00
  operation: ingest
  agent: manual-checkpoint-reprocess
  targets:
    - wiki/sources/copilot-session-checkpoint-vs-code-agents-instructions-and-android-capture-setup.md
  source: raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-vs-code-agents-instructions-and-android-capture--a7b54100.md
  status: success
  notes: "Refreshed checkpoint source page from durable raw summary"

- timestamp: 2026-04-22T00:09:51+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/refrag-rethinking-rag-based-decoding.md
    - wiki/concepts/refrag-decoding-framework.md
    - wiki/concepts/selective-compression-via-reinforcement-learning.md
    - wiki/concepts/continual-pre-training-reconstruction-curriculum-learning.md
    - wiki/entities/refrag.md
  source: raw/2026-04-22-250901092v2pdf.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 1 entities, 0 synthesis)"

- timestamp: 2026-04-22T00:38:24+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-graph-incident-and-cleanup.md
    - wiki/concepts/worktree-based-debugging-deployment-validation.md
    - wiki/concepts/systematic-cleanup-obsolete-cron-workflows.md
    - wiki/concepts/systematic-debugging-tdd-ui-regression.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/homelab.md
    - wiki/entities/wiki-graph-ui.md
  source: raw/2026-04-22-copilot-session-graph-incident-and-cleanup-14e5153b.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-22T01:19:59+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-labs-wiki-full-review-report.md
    - wiki/concepts/semantic-deduplication-wiki-ingest-pipelines.md
    - wiki/concepts/tier-promotion-workflow-wiki-systems.md
    - wiki/concepts/quality-score-rubric-failure-modes.md
    - wiki/concepts/graph-tracker-artifacts-editorial-triage.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/mempalace.md
    - wiki/entities/copilot-cli.md
  source: raw/2026-04-22-copilot-session-labs-wiki-full-review-report-b585f2e1.md
  status: success
  notes: "Auto-ingested 8 pages (4 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-22T01:27:13+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-fixing-live-graph-taps.md
    - wiki/concepts/mobile-friendly-graph-ui-tap-handling.md
    - wiki/concepts/systematic-debugging-tdd-ui-regression.md
    - wiki/concepts/deployment-packaging-hardening-static-web-assets.md
    - wiki/entities/labs-wiki.md
    - wiki/entities/interaction-targets-js.md
    - wiki/entities/pointer-gesture-js.md
    - wiki/entities/dockerfile-graph-ui.md
  source: raw/2026-04-22-copilot-session-fixing-live-graph-taps-a2ede579.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-22T02:06:00+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-full-review-r1-r19-recommendations.md
    - wiki/concepts/phased-progress-tracking-validation-gates.md
    - wiki/concepts/parallel-subagent-stream-implementation.md
    - wiki/concepts/quality-score-recalibration-validation-wiki-content.md
    - wiki/entities/durable-copilot-session-checkpoint.md
    - wiki/entities/homelab.md
    - wiki/entities/wiki-graph-ui.md
  source: raw/2026-04-22-copilot-session-implementing-full-review-r1-r19-recommendations-884f7926.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 3 entities, 0 synthesis)"

- timestamp: 2026-04-22T02:14:14+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-self-synthesizing-r4-checkpoint-clusters.md
    - wiki/concepts/self-synthesizing-checkpoint-cluster-synthesis.md
    - wiki/entities/write-synth-py.md
    - wiki/entities/backfill-checkpoint-cluster-synthesis-py.md
    - wiki/entities/auto-ingest-py.md
  source: raw/2026-04-22-copilot-session-self-synthesizing-r4-checkpoint-clusters-fc158a39.md
  status: success
  notes: "Auto-ingested 5 pages (1 concepts, 3 entities, 0 synthesis)"
```

## 2026-04-21 — github-source-refresh
- operation: refresh_github_sources
- ingest_method: self-synthesis (no LLM)
- count: 3
  - wiki/sources/bigskysoftware-htmx.md
  - wiki/sources/kunchenguid-axi.md
  - wiki/sources/midudev-autoskills.md

## 2026-04-21 — github-source-refresh
- operation: refresh_github_sources
- ingest_method: self-synthesis (no LLM)
- count: 13
  - wiki/sources/jbl306-homelab.md
  - wiki/sources/bigskysoftware-htmx.md
  - wiki/sources/kunchenguid-axi.md
  - wiki/sources/midudev-autoskills.md
  - wiki/sources/milla-jovovich-mempalace.md
  - wiki/sources/hkuds-autoagent.md
  - wiki/sources/hkuds-autoagent.md
  - wiki/sources/hkuds-autoagent.md
  - wiki/sources/amitshekhariitbhu-llm-internals.md
  - wiki/sources/chromedevtools-chrome-devtools-mcp.md
  - wiki/sources/google-research-timesfm.md
  - wiki/sources/nousresearch-autoreason.md
  - wiki/sources/microsoft-memento.md

- timestamp: 2026-04-22T02:53:35+00:00
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/sources/copilot-session-checkpoint-mobile-node-viewer-and-richer-github-ingestion.md
    - wiki/concepts/mobile-first-node-viewer-wiki-graph-ui.md
    - wiki/concepts/richer-github-repository-ingestion-workflow.md
    - wiki/concepts/self-synthesizing-github-source-re-ingestion-workflow.md
    - wiki/entities/wiki-graph-ui.md
    - wiki/entities/wiki-graph-ui.md
    - wiki/entities/auto-ingest-py.md
    - wiki/entities/refresh-github-sources-py.md
  source: raw/2026-04-22-copilot-session-mobile-node-viewer-and-richer-github-ingestion-8b1dee20.md
  status: success
  notes: "Auto-ingested 8 pages (3 concepts, 4 entities, 0 synthesis)"

- timestamp: 2026-04-22T21:30:52Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-21-httpsgithubcommicrosoftmemento.md
  targets:
    - wiki/sources/microsoft-memento.md
    - wiki/entities/memento.md
    - wiki/entities/openmementos-dataset.md
    - wiki/entities/vllm-block-masking-overlay.md
    - wiki/concepts/block-masking-for-llm-kv-cache-compaction.md
    - wiki/concepts/reasoning-trace-segmentation-and-iterative-summarization.md
    - wiki/synthesis/training-time-segmentation-vs-inference-time-compaction-in-memento.md
  status: success
  notes: "Auto-ingested 7 pages (2 concepts, 3 entities, 1 synthesis) via copilot-cli-gpt-5.4"
```

## 2026-04-22 — github-source-refresh
- operation: refresh_github_sources
- ingest_method: self-synthesis (no LLM)
- count: 1
  - wiki/sources/llm-wiki.md

- timestamp: 2026-04-22T17:10:00+00:00
  operation: ingest
  agent: copilot-cli
  ingest_method: manual-no-llm
  targets:
    - wiki/sources/google-research-reasoningbank-blog.md
    - wiki/sources/arxiv-reasoningbank-scaling-agent-self-evolving.md
    - wiki/entities/reasoningbank.md
    - wiki/entities/synapse.md
    - wiki/entities/agent-workflow-memory.md
    - wiki/entities/webarena.md
    - wiki/entities/swe-bench-verified.md
    - wiki/concepts/agent-memory-frameworks.md
    - wiki/concepts/memory-aware-test-time-scaling.md
  sources:
    - raw/2026-04-22-reasoningbank-enabling-agents-to-learn-from-experience.md
    - raw/2026-04-22-250925140v2pdf.md
  status: success
  notes: "Manual ingest of 2 failed raws (ReasoningBank blog + arxiv 2509.25140) with web_fetch for arxiv abstract. Created 2 source pages, 5 entity pages (1 primary + 4 supporting), 2 concept pages."

- timestamp: 2026-04-22T17:34:24Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-reasoningbank-enabling-agents-to-learn-from-experience.md
  targets:
    - wiki/sources/google-research-reasoningbank-blog.md
  status: success
  notes: "Auto-ingested 1 pages (0 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-22T18:05:16Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-copilot-session-auto-ingest-fix-arxiv-loop-4990d381.md
  targets:
    - wiki/sources/copilot-session-checkpoint-auto-ingest-fix-arxiv-loop.md
    - wiki/concepts/deterministic-key-facts-autofill-wiki-ingestion-pipelines.md
  status: success
  notes: "Auto-ingested 2 pages (1 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-22T18:08:31Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-test-html-anthropic-agents.md
  targets:
    - wiki/sources/anthropic-building-effective-agents.md
    - wiki/concepts/augmented-llm.md
    - wiki/concepts/prompt-chaining-workflow.md
    - wiki/concepts/orchestrator-workers-workflow.md
    - wiki/concepts/evaluator-optimizer-workflow.md
    - wiki/entities/anthropic-building-effective-agents-guide.md
  status: success
  notes: "Auto-ingested 6 pages (4 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4; refreshed 1 existing entity page"
- timestamp: 2026-04-22T18:24:23Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-260401437v1pdf.md
  targets:
    - wiki/sources/reproducible-explainable-effective-agentic-ai-se.md
    - wiki/entities/reproducible-explainable-effective-agentic-ai-se.md
    - wiki/concepts/thought-action-result-tar-trajectories.md
    - wiki/concepts/agentic-ai-evaluation-software-engineering.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 1 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-22T19:05:18Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-copilot-session-copilot-cli-container-deployment-fixes-3fd4b3d0.md
  targets:
    - wiki/sources/copilot-session-checkpoint-copilot-cli-container-fixes.md
    - wiki/entities/dockerfile-auto-ingest.md
    - wiki/concepts/copilot-cli-backend-wiki-ingestion.md
    - wiki/concepts/writable-home-cache-bootstrapping-containerized-cli-tools.md
    - wiki/synthesis/copilot-cli-vs-github-models-api-wiki-ingestion.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-22T19:21:31Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-test-pdf-arxiv-2510-04618.md
  targets:
    - wiki/sources/agentic-context-engineering-evolving-contexts-for-self-improving-language-models.md
    - wiki/entities/ace-agentic-context-engineering.md
    - wiki/concepts/agentic-context-engineering-ace.md
    - wiki/concepts/brevity-bias-context-collapse-llm-context-adaptation.md
    - wiki/concepts/incremental-delta-updates.md
    - wiki/concepts/grow-and-refine-mechanism-context-engineering.md
    - wiki/synthesis/ace-context-adaptation-failure-modes-countermeasures.md
  status: success
  notes: "Auto-ingested 7 pages (4 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4; reused the existing ACE source page and refreshed related concept pages"
- timestamp: 2026-04-22T21:31:00Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-copilot-session-wiki-ingest-pipeline-4-fix-implementation-6262ab1b.md
  targets:
    - wiki/sources/copilot-session-checkpoint-wiki-ingest-4-fix-implementation.md
    - wiki/entities/scripts-replay-kg-facts-py.md
    - wiki/concepts/jsonl-sidecar-kg-fact-replay-containerized-ingest.md
    - wiki/concepts/automatic-git-commits-after-successful-wiki-ingest.md
    - wiki/synthesis/hardening-unattended-wiki-ingest-pipelines.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-23T10:34:03Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-23-251224601v2pdf.md
  targets:
    - wiki/sources/recursive-language-models.md
    - wiki/concepts/recursive-language-models.md
    - wiki/entities/rlm-qwen3-8b.md
    - wiki/synthesis/recursive-language-models-vs-block-masking-long-context-scaling.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4; reused existing RLM source/concept/entity pages from an earlier raw capture"
- timestamp: 2026-04-23T11:18:56Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-23-httpsgithubcomeveryinccompound-engineering-plugin.md
  targets:
    - wiki/sources/everyinc-compound-engineering-plugin.md
    - wiki/entities/compound-engineering.md
    - wiki/concepts/compound-engineering-workflow.md
    - wiki/concepts/cross-platform-agent-plugin-conversion.md
    - wiki/synthesis/compound-engineering-workflow-vs-phased-wiki-planning.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-23T14:32:55Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-23-copilot-session-nba-ml-pipeline-oom-fixes-2781c1dc.md
  targets:
    - wiki/sources/copilot-session-checkpoint-nba-ml-pipeline-oom-fixes.md
    - wiki/concepts/daily-weekly-validation-split-nba-ml-pipelines.md
    - wiki/synthesis/daily-validation-vs-walk-forward-cv-nba-ml-engine.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-23T18:23:56Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-23-260419572v1pdf.md
  targets:
    - wiki/sources/self-evolving-terminal-agent-context-compression.md
    - wiki/entities/taco.md
    - wiki/entities/terminalbench.md
    - wiki/concepts/terminal-observation-compression.md
    - wiki/concepts/self-evolving-rule-pools-agent-compression.md
    - wiki/synthesis/agent-context-compression-layers-tool-using-systems.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 2 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-24T01:09:46Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-24-copilot-session-homelab-memory-optimization-beddybyes-ingest-9a440dbe.md
  targets:
    - wiki/sources/copilot-session-checkpoint-homelab-memory-beddybyes-ingest.md
    - wiki/concepts/prometheus-guided-docker-right-sizing-startup-validation.md
    - wiki/concepts/broadcaster-extractor-fallback-missing-torrent-titles.md
    - wiki/synthesis/debrid-first-acquisition-vs-broadcaster-extractor-fallback.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4; reused existing durable-checkpoint, homelab, docker, and Real-Debrid knowledge pages"
- timestamp: 2026-04-24T17:22:59Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-24-copilot-session-galloping-bot-payment-resilience-fix-114d6563.md
  targets:
    - wiki/sources/copilot-session-galloping-bot-payment-resilience-fix.md
    - wiki/entities/tokenex.md
    - wiki/concepts/resilient-payment-encryption-fallback-chains.md
    - wiki/concepts/error-pattern-alert-escalation-zero-exit-automation-failures.md
    - wiki/synthesis/payment-encryption-fallback-chains-vs-zero-exit-alert-escalation.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T01:07:09Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-dashboard-accuracy-fixes-3717a5b2.md
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-accuracy-fixes.md
    - wiki/concepts/shared-contract-normalization-dashboard-apis.md
    - wiki/concepts/honest-fallback-metadata-accuracy-warnings-ml-dashboards.md
    - wiki/synthesis/ml-dashboard-trust-contract-normalization-vs-provenance-transparency.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T10:56:02Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-dashboard-accuracy-finalization-f5b87e0e.md
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-accuracy-finalization.md
  status: success
  notes: "Auto-ingested 1 pages (0 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T12:01:21Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-dashboard-accuracy-hardening-404bc17e.md
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-accuracy-hardening.md
    - wiki/concepts/serving-signal-aligned-calibration-reporting.md
    - wiki/concepts/reference-safe-artifact-pruning-shared-model-registries.md
    - wiki/concepts/freshness-gate-alignment-between-ml-apis-and-dashboards.md
    - wiki/synthesis/ml-dashboard-trust-hardening-calibration-artifact-freshness.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T15:10:28Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-backtest-accuracy-contracts-a089eefe.md
  targets:
    - wiki/sources/copilot-session-checkpoint-backtest-accuracy-contracts.md
    - wiki/concepts/canonical-settled-prop-backtesting-trustworthy-ml-dashboards.md
    - wiki/concepts/broad-diagnostic-backtesting-secondary-model-evidence.md
    - wiki/synthesis/canonical-settled-backtests-vs-broad-diagnostic-backtests.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T15:41:18Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-backtest-completion-props-investigation-ed8d6cc6.md
  targets:
    - wiki/sources/copilot-session-checkpoint-backtest-completion-props-investigation.md
    - wiki/entities/nba-ml-engine.md
    - wiki/entities/sportsgameodds-sgo-api.md
    - wiki/concepts/canonical-settled-prop-backtesting-trustworthy-ml-dashboards.md
    - wiki/concepts/primary-prop-line-selection-to-avoid-alternate-line-contamination.md
    - wiki/concepts/sportsgameodds-sgo-api-data-extraction-challenges.md
    - wiki/synthesis/canonical-settled-backtests-vs-broad-diagnostic-backtests.md
  status: success
  notes: "Auto-ingested 7 pages (3 concepts, 2 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T16:51:45Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-direct-sportsbook-sources-855a32a8.md
  targets:
    - wiki/sources/copilot-session-checkpoint-direct-sportsbook-sources.md
    - wiki/entities/draftkings-sportsbook.md
    - wiki/entities/fanduel-sportsbook.md
    - wiki/concepts/browser-backed-sportsbook-truth-validation.md
    - wiki/concepts/standard-over-under-vs-milestone-prop-market-identity.md
    - wiki/synthesis/heuristic-prop-line-selection-vs-direct-sportsbook-validation.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 2 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T17:32:17Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-direct-sportsbook-ingestion-a78d087a.md
  targets:
    - wiki/sources/copilot-session-checkpoint-direct-sportsbook-ingestion.md
    - wiki/concepts/source-priority-canonical-prop-ingestion.md
    - wiki/concepts/generic-sportsbook-market-storage-non-canonical-props.md
    - wiki/concepts/local-db-only-prop-market-metadata-backfill.md
    - wiki/synthesis/heuristic-cleanup-vs-market-aware-prop-ingestion.md
    - wiki/entities/nba-ml-engine.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-25T19:28:58Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-251001171v3pdf.md
  targets:
    - wiki/sources/verbalized-sampling-mode-collapse-llm-diversity.md
    - wiki/entities/verbalized-sampling.md
    - wiki/concepts/typicality-bias-preference-data.md
    - wiki/concepts/mode-collapse-aligned-llms.md
    - wiki/synthesis/typicality-bias-mode-collapse-verbalized-sampling-aligned-llms.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-26T00:50:26Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-26-copilot-session-dashboard-prop-line-debug-ccc0f19c.md
  targets:
    - wiki/sources/copilot-session-checkpoint-dashboard-prop-line-debug.md
    - wiki/synthesis/architectural-source-priority-vs-live-prop-line-incident-diagnosis.md
  status: success
  notes: "Auto-ingested 2 pages (0 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-26T19:11:07Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-26-copilot-session-oom-mitigation-and-follow-up-93744ca8.md
  targets:
    - wiki/sources/copilot-session-checkpoint-oom-mitigation-follow-up.md
    - wiki/concepts/skip-training-daily-pipeline-guardrails-ml-containers.md
    - wiki/synthesis/memory-tuning-vs-workload-shaping-nba-ml-oom-response.md
    - wiki/entities/nba-ml-api.md
    - wiki/entities/ofelia-scheduler.md
    - wiki/entities/galloping-bot.md
  status: success
  notes: "Auto-ingested 6 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4; refreshed 3 reused entities"
- timestamp: 2026-04-27T01:34:04Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-27-copilot-session-weekly-retrain-oom-debugging-c722e705.md
  targets:
    - wiki/sources/copilot-session-checkpoint-weekly-retrain-oom-debugging.md
    - wiki/concepts/per-model-subprocess-isolation-memory-safe-weekly-retrains.md
    - wiki/concepts/persistent-log-manifest-observability-detached-ml-runs.md
    - wiki/synthesis/weekly-retrain-survivability-vs-observability-shared-ml-hosts.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-27T11:30:28Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-27-260414228v1pdf.md
  targets:
    - wiki/sources/dive-into-claude-code-the-design-space-of-todays-and-future-ai-agent-systems.md
    - wiki/entities/claude-code.md
    - wiki/entities/openclaw.md
    - wiki/concepts/agentic-loop-architecture-claude-code.md
    - wiki/concepts/layered-agentic-architecture-claude-code.md
    - wiki/concepts/context-management-compaction-pipeline-claude-code.md
    - wiki/concepts/comparative-agent-system-architecture-claude-code-vs-openclaw.md
    - wiki/synthesis/claude-code-vs-openclaw-architecture-choices-shaped-by-deployment-context.md
  status: success
  notes: "Auto-ingested 8 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4; refreshed 6 reused pages"
- timestamp: 2026-04-27T16:06:21Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-27-copilot-session-homelab-migration-and-tunnel-fix-78392c21.md
  targets:
    - wiki/sources/copilot-session-checkpoint-homelab-migration-tunnel-fix.md
    - wiki/entities/debrid-downloader-web.md
    - wiki/concepts/single-user-local-sqlite-migration-self-hosted-web-apps.md
    - wiki/concepts/native-module-safe-docker-builds-uid-aligned-sqlite-mounts.md
    - wiki/synthesis/migrating-cloud-dependent-web-apps-into-homelab.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-27T19:13:20Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-27-copilot-session-task-observer-repo-rollout-6fb8d221.md
  targets:
    - wiki/sources/copilot-session-checkpoint-task-observer-repo-rollout.md
    - wiki/entities/task-observer.md
    - wiki/concepts/dual-layer-skill-activation.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 1 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-28T18:36:33Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-28-260109113v1pdf.md
  targets:
    - wiki/sources/ai-hippocampus-how-far-human-memory.md
    - wiki/concepts/implicit-memory-llms.md
    - wiki/concepts/explicit-memory-llm-systems.md
    - wiki/concepts/agentic-memory-autonomous-agents.md
    - wiki/synthesis/implicit-vs-explicit-vs-agentic-memory-llm-systems.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-29T16:18:02Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-29-260424881v1pdf.md
  targets:
    - wiki/sources/latent-agents-internalized-multi-agent-debate.md
    - wiki/entities/latent-agents.md
    - wiki/concepts/multi-agent-debate.md
    - wiki/concepts/internalized-multi-agent-debate.md
    - wiki/concepts/agent-specific-activation-subspaces.md
    - wiki/synthesis/explicit-vs-internalized-multi-agent-debate.md
  status: success
  notes: "Auto-ingested 6 pages (3 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-30T20:03:05Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-22-copilot-session-github-ingest-depth-fetcher-trim-732c3907.md
  targets:
    - wiki/sources/copilot-session-checkpoint-github-ingest-depth-fetcher-trim.md
    - wiki/concepts/signal-preserving-github-repository-ingestion.md
    - wiki/synthesis/richer-vs-signal-preserving-github-repository-ingestion.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-30T20:07:29Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-audit-recommendations-implementation-4d25144f.md
  targets:
    - wiki/sources/copilot-session-checkpoint-audit-recommendations-implementation.md
    - wiki/concepts/source-tagged-confidence-contracts-ml-dashboards.md
    - wiki/concepts/training-mode-aware-rolling-window-metadata.md
    - wiki/concepts/prior-season-feature-mapping-temporal-leakage-prevention.md
    - wiki/synthesis/audit-remediation-patterns-nba-ml-integrity.md
  status: success
  notes: "Auto-ingested 5 pages (3 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-04-30T20:13:19Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-04-25-copilot-session-audit-recommendations-sprint-d4afb911.md
  targets:
    - wiki/sources/copilot-session-checkpoint-audit-recommendations-sprint.md
  status: success
  notes: "Auto-ingested 1 pages (0 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-01T18:18:03Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-01-copilot-session-galloping-bot-cf-clearance-recovery-e0655b3d.md
  targets:
    - wiki/sources/copilot-session-checkpoint-galloping-bot-cf-clearance-recovery.md
    - wiki/concepts/api-cloudflare-clearance-keepalive-403-recovery.md
    - wiki/concepts/browser-backed-http-anti-bot-session-fidelity.md
    - wiki/synthesis/galloping-bot-boundary-resilience-patterns.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-11T22:27:22Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-11-copilot-session-spatial-production-deployment-56f1f521.md
  targets:
    - wiki/sources/copilot-session-checkpoint-spatial-production-deployment.md
    - wiki/entities/spatial-design-studio.md
  status: success
  notes: "Auto-ingested 2 pages (0 concepts, 1 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-12T17:19:33Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-12-copilot-session-clarifying-vision-options-3cbd5600.md
  targets:
    - wiki/sources/copilot-session-checkpoint-clarifying-vision-options.md
    - wiki/concepts/free-first-vision-pipeline-modes-spatial-planning-apps.md
    - wiki/concepts/developer-assisted-vision-workflows-spatial-planning-apps.md
    - wiki/synthesis/local-vision-vs-developer-assisted-workflows-spatial-planning.md
  status: success
  notes: "Auto-ingested 4 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-12T19:44:57Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-12-copilot-session-no-llm-reference-workflow-0264677a.md
  targets:
    - wiki/sources/copilot-session-checkpoint-no-llm-reference-workflow.md
    - wiki/entities/spatial-design-studio-reference-worker.md
    - wiki/concepts/deterministic-reference-artifact-pipeline.md
    - wiki/concepts/review-first-candidate-acceptance-reference-jobs.md
    - wiki/synthesis/vision-policy-vs-extraction-vs-acceptance-spatial-reference.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entity, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-14T13:41:31Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-14-copilot-session-spatial-studio-production-roadmap-9170f546.md
  targets:
    - wiki/sources/copilot-session-checkpoint-spatial-studio-production-roadmap.md
    - wiki/concepts/cpu-bound-ai-stack-planning-homelab-spatial-apps.md
    - wiki/synthesis/vision-policy-vs-hardware-reality-spatial-planning-apps.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-14T15:44:21Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-14-copilot-session-implementing-s6-sprint-foundation-sds-100-102-10-4831f34a.md
  targets:
    - wiki/sources/copilot-session-checkpoint-spatial-s6-foundation.md
    - wiki/concepts/staged-toolchain-baseline-hardening-active-monorepos.md
    - wiki/synthesis/spatial-roadmap-vs-deployment-vs-foundation-baselines.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-14T16:14:42Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-14-copilot-session-completing-s6-roadmap-212ec880.md
  targets:
    - wiki/sources/copilot-session-completing-s6-roadmap.md
    - wiki/concepts/behavior-preserving-monolith-decomposition-live-services.md
    - wiki/synthesis/spatial-s6-foundation-vs-completion-closeout.md
  status: success
  notes: "Auto-ingested 3 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-14T18:03:32Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-14-copilot-session-implementing-s8-quality-82653c66.md
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-s8-quality.md
    - wiki/entities/spatial-design-studio.md
    - wiki/concepts/multi-surface-ui-quality-gates-active-product-delivery.md
    - wiki/concepts/accessibility-hardening-command-driven-3d-web-interfaces.md
    - wiki/synthesis/spatial-foundation-baselines-vs-product-quality-systems.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-14T19:36:40Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-14-copilot-session-implementing-s9-features-fe18e8fa.md
  targets:
    - wiki/sources/copilot-session-checkpoint-implementing-s9-features.md
    - wiki/entities/spatial-design-studio.md
    - wiki/concepts/metadata-first-local-vision-capability-surfacing.md
    - wiki/synthesis/local-vision-policy-vs-planning-vs-wiring-spatial-design-studio.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 0 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-18T16:09:02Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-18-copilot-session-knightcrawler-torbox-backend-865a8571.md
  targets:
    - wiki/sources/copilot-session-checkpoint-knightcrawler-torbox-backend.md
    - wiki/entities/torbox.md
    - wiki/concepts/dual-surface-provider-registration-minified-addon-bundles.md
    - wiki/concepts/reliable-recent-scrape-automation-media-ingestion.md
    - wiki/synthesis/knightcrawler-addon-customization-vs-operational-reliability.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-18T17:15:08Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-18-copilot-session-homelab-nba-repairs-e405020e.md
  targets:
    - wiki/sources/copilot-session-checkpoint-homelab-nba-repairs.md
    - wiki/entities/nextcloud.md
    - wiki/concepts/trusted-domain-scope-reverse-proxied-nextcloud-checks.md
    - wiki/concepts/task-specific-feature-profiles-memory-bounded-ml-training.md
    - wiki/synthesis/configuration-scope-vs-workload-shaping-homelab-repairs.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-20T13:11:02Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-11-copilot-session-hermes-dashboard-migration-09a570cf.md
  targets:
    - wiki/sources/copilot-session-checkpoint-hermes-dashboard-migration.md
    - wiki/entities/hermes-dashboard.md
    - wiki/entities/hermes-gateway.md
    - wiki/concepts/host-managed-cli-dashboard-migration-homelab-services.md
    - wiki/concepts/cloudflare-access-gating-unauthenticated-homelab-dashboards.md
    - wiki/synthesis/publishing-homelab-dashboards-safely-access-gates-dns.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 2 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-28T19:49:54Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-28-copilot-session-swapping-real-debrid-for-comet-torbox-122ac146.md
  targets:
    - wiki/sources/copilot-session-checkpoint-swapping-real-debrid-comet-torbox.md
    - wiki/entities/comet.md
    - wiki/concepts/comet-resolver-workflow-torbox-backed-downloads.md
    - wiki/synthesis/comet-resolver-vs-real-debrid-magnet-polling.md
  status: success
  notes: "Auto-ingested 4 pages (1 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-29T23:19:53Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-29-copilot-session-implementing-csr-benefits-ui-ux-uplift-72d037fa.md
  targets:
    - wiki/sources/copilot-session-implementing-csr-benefits-ui-ux-uplift.md
    - wiki/entities/chase-sapphire-benefits-v2.md
    - wiki/concepts/phased-ux-uplift-manual-first-nextjs-benefits-apps.md
    - wiki/concepts/redirect-safe-client-feedback-nextjs-server-actions.md
    - wiki/synthesis/full-dashboard-rewrite-vs-phased-ux-uplift-internal-tools.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T01:09:45Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-implementing-automated-catalog-refresh-pipeline-a5fa5230.md
  targets:
    - wiki/sources/copilot-session-implementing-automated-catalog-refresh-pipeline.md
    - wiki/entities/automated-catalog-refresh-pipeline.md
    - wiki/concepts/deterministic-public-web-catalog-refresh-benefits-apps.md
    - wiki/concepts/validation-gated-catalog-diffing-auto-apply.md
    - wiki/synthesis/deterministic-extraction-vs-validation-gates-catalog-automation.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T01:30:03Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-researching-the-edit-hotel-auto-population-72a00d67.md
  targets:
    - wiki/sources/copilot-session-checkpoint-edit-hotel-auto-population.md
    - wiki/entities/edit-by-chase-travel.md
    - wiki/concepts/authenticated-export-private-travel-catalogs.md
    - wiki/concepts/third-party-map-ingestion-location-rich-travel-catalogs.md
    - wiki/synthesis/choosing-source-truth-edit-hotel-catalog.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T01:59:27Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-building-jbl-dev-kit-multiagent-workflow-697863e5.md
  targets:
    - wiki/sources/copilot-session-building-jbl-dev-kit-multiagent-workflow.md
    - wiki/entities/jbl-dev-kit.md
    - wiki/concepts/managed-block-layering-cross-repo-agent-installs.md
    - wiki/concepts/headless-worktree-orchestration-agent-runtimes.md
    - wiki/synthesis/compiler-managed-agent-installs-vs-repo-local-custom-agents.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T02:06:29Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-implementing-hotel-auto-population-pipeline-3ef0ada5.md
  targets:
    - wiki/sources/copilot-session-implementing-hotel-auto-population-pipeline.md
    - wiki/entities/hotel-auto-population-pipeline.md
    - wiki/concepts/resumable-geocoding-city-centroid-fallback-travel-catalogs.md
    - wiki/concepts/provenance-aware-hotel-catalog-diffing-mixed-source-refresh.md
    - wiki/synthesis/turning-sparse-hotel-sources-into-safe-geospatial-catalog.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T12:41:50Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-extending-jbl-dev-kit-workflow-toolkit-c56bdb5a.md
  targets:
    - wiki/sources/copilot-session-extending-jbl-dev-kit-workflow-toolkit.md
    - wiki/entities/jbl-dev-kit.md
    - wiki/concepts/provenance-stamped-managed-blocks-upgrade-safe-agent-installs.md
    - wiki/concepts/dry-run-llm-council-orchestration-multi-runtime-agents.md
    - wiki/synthesis/distribution-safety-vs-deliberative-escalation-in-jbl-dev-kit.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-30T12:52:16Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-30-copilot-session-light-ui-redesign-for-csr-benefits-571044d9.md
  targets:
    - wiki/sources/copilot-session-checkpoint-light-ui-redesign-csr-benefits.md
    - wiki/entities/chase-sapphire-benefits-v2.md
    - wiki/concepts/presentation-only-ui-redesign-semantic-token-layers.md
    - wiki/concepts/mechanical-tailwind-utility-remapping-semantic-design-tokens.md
    - wiki/synthesis/token-layer-redesign-vs-phased-ux-uplift.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-31T23:07:53Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-31-copilot-session-canonical-props-implementation-c9632506.md
  targets:
    - wiki/sources/copilot-session-checkpoint-canonical-props-implementation.md
    - wiki/entities/nba-ml-engine.md
    - wiki/concepts/point-in-time-prop-snapshot-identity.md
    - wiki/concepts/shared-canonical-settled-prop-population-consistency.md
    - wiki/synthesis/trustworthy-prop-analytics-requires-three-contracts.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-31T23:15:03Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-31-copilot-session-offline-triage-contracts-f348902c.md
  targets:
    - wiki/sources/copilot-session-checkpoint-offline-triage-contracts.md
    - wiki/entities/agentic-triage.md
    - wiki/concepts/offline-contract-validation-on-call-triage-artifacts.md
    - wiki/concepts/signal-relevance-gate-infrastructure-triage.md
    - wiki/synthesis/deterministic-evidence-gates-in-offline-on-call-triage.md
  status: success
  notes: "Auto-ingested 5 pages (2 concepts, 1 entities, 1 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-31T23:23:25Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-31-copilot-session-optimizing-dev-kit-instructions-3fbfec36.md
  targets:
    - wiki/sources/copilot-session-checkpoint-optimizing-dev-kit-instructions.md
    - wiki/entities/jbl-dev-kit.md
  status: success
  notes: "Auto-ingested 2 pages (0 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-05-31T23:26:12Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-05-31-copilot-session-sprint-accuracy-planning-8edf737a.md
  targets:
    - wiki/sources/copilot-session-checkpoint-sprint-accuracy-planning.md
    - wiki/entities/nba-ml-engine.md
    - wiki/concepts/point-in-time-prop-snapshot-identity.md
    - wiki/concepts/shared-canonical-settled-prop-population-consistency.md
    - wiki/synthesis/trustworthy-prop-analytics-requires-three-contracts.md
  status: success
  notes: "Auto-ingested 5 pages (0 concepts, 0 entities, 0 synthesis) via copilot-cli-gpt-5.4"
- timestamp: 2026-06-04T00:32:30Z
  operation: ingest
  agent: copilot-cli
  source: raw/2026-06-04-doordash-going-out-sevenrooms-api-research.md
  targets:
    - wiki/sources/doordash-going-out-sevenrooms-api-research.md
    - wiki/entities/doordash-going-out.md
    - wiki/entities/sevenrooms-api.md
    - wiki/concepts/public-reservation-widget-availability-endpoints.md
    - wiki/concepts/partner-gated-reservation-apis.md
    - wiki/synthesis/public-widget-availability-vs-partner-gated-reservation-apis.md
  status: success
  notes: "Auto-ingested 6 pages (2 concepts, 2 entities, 1 synthesis) via copilot-cli-gpt-5.4"

- timestamp: 2026-08-02T20:39:47+00:00
  operation: ingest
  agent: codex-cli
  targets:
    - wiki/sources/github-ingestion-phase-3-review-delivery.md
    - wiki/concepts/non-authorizing-lifecycle-records.md
    - wiki/concepts/sealed-review-publication.md
  source: raw/2026-07-09-github-ingestion-phase-3-delivery.md
  status: success
  notes: "Recovered typed manifest after nested-result parser bug; generated pages passed deterministic validation."
- timestamp: 2026-08-13T12:51:00+00:00
  operation: ingest
  agent: codex-cli
  targets:
    - wiki/sources/the-next-generation-of-mcp-cloudflare-blog.md
    - wiki/concepts/stateless-mcp-protocol.md
    - wiki/concepts/multi-round-trip-requests-mcp-elicitation.md
    - wiki/concepts/mcp-authorization-evolution.md
  source: raw/2026-08-08-the-next-generation-of-mcp-cloudflare-blog.md
  status: success
  notes: "Created one source summary and three new, source-grounded concept pages. No synthesis was proposed because the evidence is from a single raw source. Existing Code Mode MCP, Cloudflare, and MCP-category pages were retained as canonical references; no entity update was necessary."
- timestamp: 2026-08-13T12:56:57+00:00
  operation: ingest
  agent: codex-cli
  targets:
    - wiki/sources/a-survey-of-agent-memory-in-the-second-half-towards-self-evolving-and-long-horizon-agents.md
    - wiki/concepts/memory-substrates-in-foundation-agents.md
    - wiki/concepts/memory-operations-in-foundation-agents.md
    - wiki/concepts/agent-memory-frameworks.md
  source: raw/2026-08-13-260206052v4pdf.md
  status: success
  notes: "Proposes one source summary, two distinct concepts for the survey's substrate and operational taxonomies, and a full update to the existing Agent Memory Frameworks page. Existing implicit/explicit/agentic memory pages and the existing synthesis were linked instead of duplicated; no new synthesis is proposed because the source is a single origin and the existing taxonomy synthesis already covers the three-way paradigm comparison. MemPalace/task-observer tools were unavailable in this runtime; no files or KG stores were written."
- timestamp: 2026-08-17T12:46:07+00:00
  operation: ingest
  agent: codex-cli
  targets:
    - wiki/sources/scaling-domain-data-repetition-in-llm-pretraining.md
    - wiki/concepts/optimal-domain-repetition-in-llm-pretraining.md
  source: raw/2026-08-17-260814071-scaling-domain-data-repetition-in-llm-pretraining.md
  status: success
  notes: "Created exactly one source page and one source-grounded concept page. No existing duplicate title, slug, or body match was found. No entity or synthesis was proposed because the source does not require a standalone entity page and provides only single-source evidence."
- timestamp: 2026-08-17T14:06:06+00:00
  operation: ingest
  agent: deterministic-recovery
  targets:
    - wiki/sources/scaling-domain-data-repetition-in-llm-pretraining.md
  source: raw/2026-08-17-260814071v1pdf.md
  status: success
  notes: "Reconciled the duplicate arXiv PDF capture into the existing canonical source page and preserved both raw provenance paths."
- timestamp: 2026-08-21T12:50:30+00:00
  operation: ingest
  agent: codex-cli
  targets:
    - wiki/sources/agentic-esopt-fine-tuning-long-horizon-llm-agents.md
    - wiki/concepts/agentic-esopt-for-long-horizon-llm-fine-tuning.md
    - wiki/concepts/prompt-parameter-co-evolution-agentic-test-time-compute.md
    - wiki/synthesis/evolution-strategies-vs-agentic-rl-for-long-horizon-agents.md
  source: raw/2026-08-21-260817310v1pdf.md
  status: success
  notes: "Proposes one new source summary, two new standalone concepts, and one within-source synthesis comparing Agentic ESOpt with agentic RL. No existing page was a title, slug, or body-level near-duplicate, so no updates or duplicate links were needed."
```

## [2026-10-04] reconcile | Restore local public research captures and compiled pages

- Preserved seven captured raw sources and eighteen compiled research pages from the runtime checkout. Six captures are ingested; the September 19 harness paper remains pending.
- Consolidated repeated survey and cross-model-transfer sections, retained both provenance chains, clarified the six-benchmark Procedural Graphs comparison, and replaced the unresolved SkillOpt link with a plain reference.
- Regenerated the index and graph from the public repository plus these research pages. Local session-summary snapshots and unrelated source drafts remain outside publication.

## 2026-11-25 — Graph and index maintenance

- Rebuilt the page catalog, graph and checkpoint tracker with recursive page discovery and shared link resolution.
- Historical verification dates and source captures were preserved. The provenance check reports the missing April 17 watcher validation capture.

## 2026-11-29 — Checkpoint and source maintenance

- Archived ten historical project-progress checkpoints and classified six retained checkpoints using their cited captures.
- Reviewed nine pages against available sources, corrected relationships and moved the April watcher validation summary to the provenance quarantine because its original capture is missing.
- Removed the empty raw graph test fixture and refreshed the catalog, graph, tracker, and duplicate-candidate audit.

## 2026-11-29 — Wiki catalog discovery

- Rebuilt the catalog with path-qualified page links and descriptions drawn from the pages. Codex can rank the catalog, read a matching section, and search full page text for details.
