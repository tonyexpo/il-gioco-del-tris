# Demo

Questa cartella raccoglie demo estemporanee per il canale YouTube che non
giustificano una repository a parte. Non hanno nulla a che fare con il
gioco del tris — stanno qui solo per comodità.

| Cartella | Di cosa si tratta |
|---|---|
| [`jev-test/`](jev-test/docs/architettura-demo.md) | Confronto tra 4 modelli **decisionali** (Jev, Microsoft Decision, Perplexity Decider, GPT-6 Luna Decisions) e 1 **LLM generativo** (GPT-6 Luna) nel classificare 1000 email sintetiche in 8 categorie, via OpenRouter. Dettagli, diagrammi e istruzioni in [`jev-test/docs/architettura-demo.md`](jev-test/docs/architettura-demo.md). |
| [`jev-test2/`](jev-test2/README.md) | Ispezione di uova (pulizia e integrità) da foto, con 2 modelli **decisionali** (Jev 1.14, GPT-6 Luna Decisions) e 2 **LLM generativi** di raffronto (GPT-6 Luna, GPT-6.1 Sol), via OpenRouter. Dettagli in [`jev-test2/README.md`](jev-test2/README.md), architettura in [`jev-test2/docs/architettura.md`](jev-test2/docs/architettura.md). |
| [`emma6-trial/`](emma6-trial/readme.md) | Prova di scrittura storica su Milano con modelli locali via LM Studio (Gemma 4 12B, Spark X2.5 1.7B, MiniCPM5-2B, Emma-6), corretta da GPT-6 Astra nel ruolo di docente. Risultati, voti e registro completo in [`emma6-trial/readme.md`](emma6-trial/readme.md). |
| [`pizzeria_astra_62/`](pizzeria_astra_62/) | Scena di una pizzeria in Blender 5.3 generata da Astra 6.2 (via OpenRouter, da Unsloth Desktop in locale): tre tentativi (`pizzeria-1/2/3`), ciascuno con il file `.blend` e l'animazione renderizzata in `.mp4`. Prompt in [`prompt/prompt-pizzeria-blender.md`](../prompt/prompt-pizzeria-blender.md). |
| [`creating-a-rock-cd/`](creating-a-rock-cd/) | Creazione di un CD rock con AI **locali** tramite **Unsloth**: due raccolte, `Rock/` (2 brani anni '90) e `Ghenlutyy/` (3 brani anni '70/'80), in MP3 a 160 kbps. Musica generata con **Stable Audio 3 Medium**; ogni raccolta ha la sua copertina (Z-Image-Turbo per `Rock/`, FLUX.2 klein 4B per `Ghenlutyy/`, entrambi GGUF Q4_K_M). |
| [`print4cloud/`](print4cloud/) | Report di **QA** su due MVP di **Print4Cloud** (generazione di PDF da modelli HTML): [`01-DocPrint-MVP.html`](print4cloud/01-DocPrint-MVP.html), MVP di **DeepSeek** (voto 7,8/10), e [`02-Print4Cloud-Mistral.html`](print4cloud/02-Print4Cloud-Mistral.html), MVP di **Mistral** (voto 7,2/10) con il confronto tra i due. Pagine HTML autonome, con screenshot incorporati: da scaricare e aprire nel browser. |
