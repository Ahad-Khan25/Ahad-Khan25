<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
  <img alt="Abdul Ahad Khan — AI Engineer and Agentic AI Developer" src="./assets/banner-light.svg" width="100%">
</picture>

# Abdul Ahad Khan

**AI Engineer · Agentic AI Developer**  
I architect production agentic workflows, hybrid RAG pipelines, and multimodal AI systems that pair LLM flexibility with deterministic Python guardrails and verifiable evaluation suites.

[Portfolio](https://abdul-ahad-khan.web.app) · [LinkedIn](https://www.linkedin.com/in/abdul-ahad-khan-791b3b2b5) · [khan.ahad.abdul.175@gmail.com](mailto:khan.ahad.abdul.175@gmail.com)

---

### About

I build reliable AI systems designed for noisy, real-world operational environments—where unstructured bilingual text, voice commands, scanned documents, and live video streams must translate into safe, auditable actions. Across **8+ client and partner organizations** and industry engineering roles at **Zynvex Solutions**, **AnchorLogic**, **MinecubeTech**, and **DecodeLabs**, I have shipped autonomous order and logistics agents, hybrid `pgvector` retrieval platforms, real-time computer vision monitors, FinTech payment middleware, and cross-platform SaaS applications. My engineering bias is straightforward: use foundation or purpose-trained models where language and perception are required, enforce arithmetic and state invariants in deterministic code, and verify behavior with automated test suites.

### What I Build

- **Agentic Systems & Deterministic Guardrails:** Tool-calling workflows, Model Context Protocol (MCP) integrations, Human-in-the-Loop (WhatsApp / Discord) approval gates, shadow-copy state validators, and LoRA-aware LLM inference routing.
- **Applied LLMs, RAG & Multimodal Pipelines:** Hybrid vector + trigram retrieval (`pgvector` + `pg_trgm`), first-principles BPE/Word2Vec & MMR reranking, offline voice pipelines (`openWakeWord`, `faster-whisper`, `DistilBERT`, `Piper`), and multi-signal computer vision (`YOLOv8`, `solvePnP`, `MediaPipe`).
- **Production Backends, Mobile & Cloud Infrastructure:** Low-latency `FastAPI`, `Node.js/Express`, and `Spring Boot` microservices, multi-tenant `Flutter` + `Supabase`/`Firebase` applications, and containerized `Docker`, `Terraform`, `Jenkins`, and `AWS EC2` pipelines.

---

### Featured Systems

#### 1. [KiryanaAI — Multimodal WhatsApp Order & Credit-Guardrail Agent](https://github.com/Ahad-Khan25/Grocery-Order-Management)
Autonomous wholesale and retail order desk handling text, voice notes (STT), and handwritten/photo lists (RapidOCR + vision fallback) behind an E.164 WhatsApp gate, live SKU disambiguation, customer credit-limit rules, and PDF invoicing.  
`Python` · `FastAPI` · `Vision & STT` · `Supabase` · `Automated Test Suite`

#### 2. [ReliefOps — Bilingual Logistics & Shadow-Copy Constraint Engine](https://github.com/Ahad-Khan25/DisasterManagement-TekKnights-Combits)
Reads unstructured English and Roman Urdu field dispatches in a single small-model pass and computes conflict-free 6-sector supply schedules in deterministic Python—rejecting invalid state updates via a 5-rule shadow-copy verifier (`<2s` pipeline).  
`Python` · `Ollama / Cloud LLM` · `Deterministic Solver` · `Docker` · `PDF Export`

#### 3. [JARVIS — Offline-First Voice & DistilBERT Multi-Agent Router](https://github.com/Ahad-Khan25/jarvis-offline-voice-agent)
Local voice-to-action assistant combining a custom-trained `openWakeWord` detector (`0.88–0.92` live confidence), `faster-whisper` STT, compound-command splitting, a fine-tuned `DistilBERT` 5-intent router (`100%` held-out test accuracy) with `spaCy` slot extraction, dialogue clarification loops, and `Piper` neural TTS.  
`Python` · `PyTorch` · `Transformers` · `spaCy` · `faster-whisper` · `FastAPI`

#### 4. [ICARUS — LoRA Adapter-Aware LLM Inference Gateway](https://github.com/Ahad-Khan25/icarus-llm-inference-gateway)
Algorithmic LLM serving layer solving warm/cold LoRA adapter routing (`2.0s` swap-cost modeling), per-client token-bucket rate limiting, bounded admission control, starvation-free priority aging, and backend crash re-routing—verified by 76 automated tests and discrete-event ablation benchmarks.  
`Python` · `Algorithmic Scheduling` · `LoRA Serving` · `Rate Limiting` · `76 pytest Tests`

#### 5. [First-Principles RAG Engine (Pure Python & NumPy)](https://github.com/Ahad-Khan25/rag-from-scratch-numpy)
Zero-framework RAG implementation training custom Byte-Pair Encoding (BPE) subword tokenization and skip-gram Word2Vec embeddings on domain corpora, paired with IDF-weighted pooling, vocabulary-coverage query gating, Maximal Marginal Relevance (MMR) reranking, and faithfulness/recall evaluation.  
`Python` · `NumPy` · `Custom BPE` · `Word2Vec` · `MMR Reranking` · `Anthropic API`

#### 6. [Campus Navigator — Multi-Tenant Map & Hybrid pgvector RAG](https://github.com/Ahad-Khan25/Tek-Knights-VisioMAD-Project) · [CityLab Clinical Report AI (Claude + MCP)](https://github.com/Ahad-Khan25/TekKnights-TechFusionProjectB) · [VisionGuard 6-Signal CV Monitor](https://github.com/Ahad-Khan25/AI-Mobile-Detector)
Production cross-platform mobile routing with Supabase `pgvector + pg_trgm` RAG and strict tenant RLS; Anthropic Claude + MCP clinical biomarker interpretation; and real-time `YOLOv8` + `solvePnP` 3D head-pose compliance monitoring.

---

### Industry Experience & Client Delivery

- **AI/ML Engineer Intern — Zynvex Solutions** *(Dec 2026 – Present)* · Applied ML/LLM model development, FastAPI inference services, and production client data pipelines.
- **Software Development Intern (SaaS) — AnchorLogic** *(Jul 2026 – Present)* · Multi-organization SaaS modules, REST APIs, and 1Link interbank OAuth2 payment switch middleware.
- **DevOps & AI Infrastructure Intern — MinecubeTech** *(Feb 2026 – Present)* · Ubuntu Linux deployments, Dockerized Python/AI workloads, CI/CD automation, and packaged TF-IDF recommender library.
- **AI Engineering Intern — DecodeLabs** *(Jul 2026 – Aug 2026)* · Semantic embedding retrieval, NLP preprocessing, and FastAPI inference endpoints.
- **Client & Organizational Engagements (8+ Organizations)** · Delivered production mobile billing suites (*Raja Communications*), clinical AI workflows (*CityLab Diagnostics*), nonprofit & corporate web/CMS platforms (*HopeForward*, *MHM International*), and high-concurrency institutional portals ([UniPortal](https://github.com/Ahad-Khan25/TekKnights-CITE-UniPortal)).
- **Leadership & Certifications** · Founding President of **FreelanceHub** (4-division engineering & creative organization); certified in Machine Learning, Generative AI, Advanced Python, and ACM Technical Writing.

---

### Technical Stack

- **Languages:** Python, TypeScript, JavaScript, Dart, SQL, Java, C++, Bash
- **AI, LLMs & Agents:** Anthropic Claude, OpenAI APIs, Local Ollama (Llama 3.2, Qwen 2.5), MCP Servers, n8n, Hugging Face Transformers & PEFT (LoRA / QLoRA), DistilBERT, spaCy, faster-whisper, openWakeWord, Piper TTS
- **RAG, Data & Computer Vision:** Supabase (`pgvector`, `pg_trgm`), Hybrid & MMR Retrieval, PyTorch, TensorFlow/Keras, scikit-learn, NumPy, Pandas, YOLOv8, OpenCV (`solvePnP`), MediaPipe
- **Backend, Web & Mobile:** FastAPI, Node.js / Express, Java Spring Boot, Laravel 12, React, Next.js, Flutter (Material 3), PostgreSQL (`pg.Pool`, RLS), Firebase Firestore
- **Cloud & MLOps:** Docker, GitHub Actions, Jenkins, Terraform, Kubernetes, AWS EC2, Render, Nginx, Ubuntu Linux

---

### Currently Building

- Expanding **ICARUS Gateway** from discrete-event simulation into a live FastAPI + multi-adapter vLLM/Ollama serving proxy.
- Developing a provider-agnostic **Coding Agent** routing across local QLoRA models (`Qwen3-Coder` / `Llama 3.2`) and Anthropic Claude, alongside **FreelanceHub's** dynamic hot-swapped multi-team LoRA serving platform.

<!-- RECENT_ACTIVITY:START -->
### Recent Repository Updates

- **[ecommerce-project-website](https://github.com/Ahad-Khan25/ecommerce-project-website)** — Full-stack Laravel 12 electronics e-commerce & parcel shipping platform integrated with PayFast Pakistan checkout. *(Blade · updated 2026-12-25)*
- **[mini-devops-pipeline](https://github.com/Ahad-Khan25/mini-devops-pipeline)** — End-to-end CI/CD & IaC pipeline: GitHub Webhooks, Jenkins, Docker, Terraform AWS EC2, Nginx, Kubernetes self-healing & Bash cron. *(HCL · updated 2026-12-25)*
- **[Automobile-Route-Tracker](https://github.com/Ahad-Khan25/Automobile-Route-Tracker)** — Multi-tenant real-time transit & fleet tracker in Flutter and Supabase Realtime with Phone OTP, live GPS ETA & 87 automated tests. *(Dart · updated 2026-12-25)*
- **[MTM-TekKnights-AgenticPlanner](https://github.com/Ahad-Khan25/MTM-TekKnights-AgenticPlanner)** — Single-pass bilingual coordination & budget planning engine pairing structured LLM extraction with deterministic validation & token traces. *(Python · updated 2026-12-25)*
<!-- RECENT_ACTIVITY:END -->

---

### Contact

Open to **AI Engineer**, **Applied AI Engineer**, and **Agentic AI Developer** roles as well as high-impact AI and full-stack client engagements.

- **Portfolio & Tailored Resumes:** [abdul-ahad-khan.web.app](https://abdul-ahad-khan.web.app)
- **LinkedIn:** [linkedin.com/in/abdul-ahad-khan-791b3b2b5](https://www.linkedin.com/in/abdul-ahad-khan-791b3b2b5)
- **Email:** [khan.ahad.abdul.175@gmail.com](mailto:khan.ahad.abdul.175@gmail.com)
