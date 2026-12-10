# How AI visibility works: what to teach, and the research behind it

Every Rankin AI skill explains why an action matters, in plain words, before or alongside the action. People act on advice they understand, and most users are new to AI search. This file is the single source for those explanations and for the research you may quote.

## Contents
1. The model in plain words
2. The three levers (and which skill owns each)
3. How to teach without lecturing
4. Evidence library (what the research says, with sources)
5. What never to claim

## 1. The model in plain words

Use this as the mental model. Explain only the step that the current finding touches.

1. **An AI answer draws on two things.** What the model learned in training (changes slowly) and what it reads live from the web for this question (changes daily). For buying questions ("best X for Y", "X vs Y", "is X any good"), ChatGPT, Google AI Mode, Gemini, Perplexity and Copilot usually search the web.
2. **One question becomes many searches.** Google calls this query fan-out: the assistant splits the question into sub-questions and searches for each at the same time. So the pages that matter are not only the ones matching the user's exact words.
3. **The assistant reads a small set of pages and writes one answer.** The brands named on those pages are the candidates for the answer. The pages it lists as sources are its citations.
4. **So a brand appears when three things are true.** It is named on the pages the assistant reads; its own pages are good enough to be read and cited; and what those pages say about it is consistent and correct.
5. **Answers vary from run to run.** The same prompt can name different brands tomorrow. One answer proves nothing; a rate over many runs does. This is why Rankin AI runs every tracked prompt on a schedule across providers and reports rates with counts.

Vocabulary, in user words:
- **Prompt**: a question a buyer would ask an AI assistant. **Topic**: a group of prompts.
- **Mention**: the brand is named in the answer. **Mention rate**: share of answers that name it.
- **Citation**: a page listed as a source. **Citation rate**: share of citations that point to the brand's own domain. A few percent is normal, because AI cites many different sites; read it with the brand's rank among cited sites.
- **Share of voice**: the brand's mentions divided by its mentions plus tracked competitors' mentions.
- **Cited page / source**: any page AI used as a source for the tracked prompts. Rankin's Sources hub lists them.

## 2. The three levers

| Lever | Plain meaning | Rankin AI feature | Skill |
|---|---|---|---|
| Earned | Get named on pages you don't own that AI already reads | Sources, Competitive gaps, Top Opportunities | rankin-get-mentioned |
| Owned | Make your own pages worth reading and citing | Content Hub, Site Audit | rankin-content |
| Narrative and accuracy | Make what AI says about you true and favourable | Semantic Hub, Hallucination Monitor, Brand Facts | rankin-reputation |
| Measurement (underlies all three) | Track the right questions | Prompts, Topics, Brand settings | rankin-setup |

Why earned usually comes first: for recommendation questions, assistants mostly cite pages the brand does not own (see evidence E1 to E4). A brand cannot write itself into an answer from its own blog alone.

## 3. How to teach without lecturing

- Attach one short "Why this matters" (1 to 3 sentences) to each recommended action. Use the user's own Rankin numbers first, then at most one study.
- The first time in a conversation that the user seems new to the topic, give the five-step model above in 4 to 6 sentences. After that, never repeat it; refer back in a clause.
- Say what a metric means the first time you use it, in a clause, not a glossary.
- When you quote a study, give who, when and the caveat in one line: "Ahrefs, 75,000 brands, Dec 2025; correlation, not proof."
- Prefer the user's data to studies. "86 of the pages AI cites for your prompts name a competitor and not you" teaches more than any industry number.
- If the user is clearly an expert (uses terms like fan-out, RAG, SOV correctly), cut the teaching to the "why" line only.

## 4. Evidence library

Quote only what is here, with its caveat. Studies describe averages across many brands; the user's own Rankin data is what decides their plan. If the user asks for the latest research and the assistant can search the web, search and cite what you find instead of relying on this list. The studies below are cited for their findings; naming the company that ran one is not a suggestion to use its product.

### E. Earned: third-party pages drive recommendations
| ID | Finding | Source, date | Caveat |
|---|---|---|---|
| E1 | "Best X" list posts were 43.8% of the page types ChatGPT cited across 750 recommendation prompts; brands placed high on third-party lists were more likely to be recommended | Ahrefs (G. Allsopp), 26,283 source URLs, Dec 2025. https://ahrefs.com/blog/best-lists-research/ | ChatGPT only; correlation |
| E2 | Listicles were 21.9% of citations, articles 16.7%, product pages 13.7%. In professional services, third-party listicles took 80.9% of listicle citations vs 19.1% for self-promotional lists | Wix Studio AI Search Lab, 75,000 answers, 1M+ citations, via Search Engine Land 2026. https://searchengineland.com/ai-citations-favor-listicles-articles-product-pages-study-472364 | Format mix differs by intent and industry |
| E3 | For questions naming the brand, 69.6% of citing answers cited the brand's own site. For "best" questions, 1.3% did | The HOTH using Ahrefs Brand Radar, 4 brands, Sept 2026. https://thehoth.com/blog/ai-cites-listicles/ | Only 4 brands; ChatGPT |
| E4 | Earned (non-paid, third-party) sources were about 84% of AI citations; paid and advertorial content 0.3% | Muck Rack "What Is AI Reading?", 25M+ links, May 2026. https://muckrack.com/blog/ai-citations-for-pr | "Earned" is defined broadly (journalism, reference, social, third-party corporate) |
| E5 | Branded web mentions correlated with AI Overview visibility at 0.664; backlinks at 0.218 | Ahrefs, 75,000 brands, 2025. https://ahrefs.com/blog/ai-overview-brand-correlation/ | Correlation. This is why targets are chosen by "does AI cite this page", not by domain rating |
| E6 | Google AI Overviews cited self-promotional "best" lists yet left the publishing brand out of the recommendations in 69% of cases | Lily Ray analysis of B2B software queries, via Search Engine Land 2026. https://searchengineland.com/google-ai-overviews-cite-self-serving-listicles-recommend-competitors-69%25-of-the-time-480573 | One analyst, B2B software. Use to explain why ranking yourself #1 on your own list is weak |
| E7 | Listicles gaining ChatGPT citations listed 10 to 20 options with pros, cons, pricing and "best for"; thin lists of 5 to 8 were losing | Seer Interactive, 2M ChatGPT citations, 2026. https://www.seerinteractive.com/insights/the-listicle-window-is-closing-in-ai-search-30-decline-mom | Listicle share was falling in 13 of 16 industries in that window, so do not bet on one format |

### C. Channels: where AI reads varies by assistant
| ID | Finding | Source, date | Caveat |
|---|---|---|---|
| C1 | YouTube mentions had the strongest correlation with AI visibility (about 0.737) across ChatGPT, AI Mode and AI Overviews; branded web mentions 0.66 to 0.71 | Ahrefs, 75,000 brands, Dec 2025. https://ahrefs.com/blog/ai-brand-visibility-correlations/ | Correlation; big brands have more of everything |
| C2 | Reddit was the most-cited domain across ChatGPT, AI Mode, Gemini, Perplexity and AI Overviews, YouTube second; G2 showed up for Perplexity in B2B | Peec AI, 30M sources, Mar 2026. https://peec.ai/blog/top-domains-cited-by-ai-search-analysis-based-on-30m-sources | US data |
| C3 | There is no universal top source: Reddit was above 5% of ChatGPT citations but 0.1% on Gemini | Tinuiti Q1 2026 AI Citation Trends, via Search Engine Land. https://searchengineland.com/ai-citation-data-no-universal-top-source-brands-471285 | Use to justify choosing channels from the brand's own citation mix |
| C4 | ChatGPT's Reddit and Wikipedia citations dropped sharply in mid-Sept 2025 | Semrush. https://www.semrush.com/blog/most-cited-domains-ai/ | Shows channel volatility; never a one-channel plan |
| C5 | LinkedIn was cited in 14.3% of ChatGPT Search answers and 13.5% of AI Mode answers | Semrush 325,000 prompts, as reported in 5W Citation Source Audit Q1 2026. https://www.5wpr.com/research/citation-source-audit-q1-2026/5W_Citation_Source_Audit_Q1_2026.pdf | Secondary report |

### O. Owned: what makes a page citable
| ID | Finding | Source, date | Caveat |
|---|---|---|---|
| O1 | Adding statistics, quotations and cited sources raised a page's visibility in generative answers by up to 40%; keyword stuffing did not help | Aggarwal et al., "GEO: Generative Engine Optimization", Princeton and others, KDD 2024. https://arxiv.org/abs/2311.09735 | Lab benchmark; effect varied by topic |
| O2 | Pages AI assistants cite were 25.7% fresher than pages in Google's organic results; ChatGPT showed the strongest preference for newer pages | Ahrefs, 17M citations, July 2025. https://ahrefs.com/blog/do-ai-assistants-prefer-to-cite-fresh-content/ | Average cited page was still 2.9 years old |
| O3 | Google AI Mode splits a question into subtopics and runs many searches at once (query fan-out) | Google, described in Search Engine Journal coverage. https://www.searchenginejournal.com/query-fan-out-technique-in-ai-mode-new-details-from-google/ | Google does not publish which sub-queries it runs |

### R. Rules that protect the brand
| ID | Rule | Source |
|---|---|---|
| R1 | Fake reviews, bought reviews and undisclosed insider reviews are prohibited in the US (FTC rule effective 21 Oct 2024) | https://www.federalregister.gov/documents/2024/08/22/2024-18519/trade-regulation-rule-on-the-use-of-consumer-reviews-and-testimonials |
| R2 | Rankin AI's own guidance: expect roughly 30 to 60 days before citation changes show, and results are stronger for brands that already do basic SEO | Rankin AI |

## 5. What never to claim

- No guarantees. Nobody controls what an assistant says; actions raise the odds.
- No "ranking factors". The studies above are correlations or lab tests. Say "is associated with" or "in a lab test", not "causes".
- No invented numbers, benchmarks or timelines. If Rankin did not return it and it is not in this file or a source you just retrieved, do not state it.
- No promises about a specific assistant. Citation habits differ by assistant and shift when models update (C3, C4).
