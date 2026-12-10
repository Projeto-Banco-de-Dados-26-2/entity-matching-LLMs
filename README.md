# entity-matching-LLMs

**Resolução de Entidades com Modelos Abertos sob Ruído Controlado em Dados Cadastrais Sintéticos (Febrl)**  
Universidade Federal do Agreste de Pernambuco (**UFAPE**) — Bacharelado em Ciência da Computação  
Disciplina: **Projeto de Banco de Dados (Turma CC5 — 2026.2)** • Docente: **Prof.ª Dra. Priscilla Kelly Machado Vieira Azevedo**  
Equipe: **Grupo C (5 Integrantes)**

---

## Visão Geral do Projeto

Este repositório reúne o código, as configurações experimentais, os logs de predição e os scripts de avaliação da pesquisa do **Grupo C**, inspirada na análise crítica do artigo *Entity Matching using Large Language Models* (Peeters, Steiner & Bizer, EDBT 2025).

### Pergunta Central (RQ)
> Em bases cadastrais sintéticas livres de contaminação, em quais regimes de ruído e dificuldade **modelos abertos** de diferentes portes superam métodos tradicionais e PLMs na resolução de entidades, qual é o impacto da engenharia de entrada e saída (serialização, prompts e JSON estruturado) nessa robustez e qual é o custo computacional real desse ganho?

### Pilares do Desenho Experimental
- **Dados sintéticos livres de contaminação (Febrl + Record Linkage Toolkit):** 3 cenários progressivos (`S1 — Baixo Ruído`, `S2 — Alto Ruído e Ausências`, `S3 — Hard Negatives / OOD`), sem identificador único (`soc_sec_id`) e com *entity-disjoint splits*.
- **Três paradigmas comparados:**
  1. **Tradicional:** `Record Linkage Toolkit` (similaridade de strings + Random Forest / Regressão Logística);
  2. **PLM Especializado:** modelo pré-treinado leve com fine-tuning (ex.: `RoBERTa-base`);
  3. **Modelos Abertos (LLMs):** portes compacto (`~3B–4B`) e intermediário (`~7B–8B`) em 4-bit + ajuste eficiente **QLoRA** (escolha definitiva dos checkpoints travada após o teste piloto do Milestone **M3**).
- **Duas Fases (Controle de Escopo):**
  - **Fase 1 (Macro):** robustez e generalização OOD nos 3 cenários (`S1`, `S2`, `S3`);
  - **Fase 2 (Ablação em S2/S3):** serialização (`concat` vs. `key_value`), prompting (`Zero-Shot` com 4–6 variações para medir DP, `Few-Shot` Random/Jaccard e Regras textuais) e saída (`"yes"` vs. **JSON estruturado**).
- **Infraestrutura 100% Gratuita:** GPUs gratuitas em nuvem (**Kaggle / Google Colab T4**) como ambiente principal reprodutível + via alternativa local (**Ollama**) reportada separadamente por hardware.

---

## Estrutura do Repositório

```text
entity-matching-LLMs/
├── configs/                  # Fonte única de verdade (datasets, perfis de modelos e prompts)
├── data/
│   ├── raw/                  # Bases geradas pelo Febrl + gold standard + logs de corrupção
│   └── splits/               # Splits entity-disjoint (train/val/test) compartilhados
├── docs/
│   └── EXPERIMENT_LOG.md     # Diário versionado de experimentos (commit, hardware, métricas)
├── notebooks/                # Notebooks finos para execução em GPU no Kaggle / Google Colab
├── results/
│   ├── predictions/          # Logs JSONL padronizados (1 linha por par avaliado)
│   └── tables_and_figures/   # Gráficos 300 DPI (PNG/PDF) e tabelas Markdown/LaTeX
├── src/
│   ├── data_gen/             # Geração Febrl, blocagem e splits disjuntos (M1)
│   ├── baselines/            # Record Linkage Toolkit (M2) e PLM leve (M4)
│   ├── serialization/        # Serializadores concat vs. key_value (M3/M5)
│   ├── llm/                  # Cliente unificado (GPU + Ollama), prompts, JSON e QLoRA (M3–M5)
│   └── evaluation/           # Métricas, curvas de custo-benefício e análise de erros (M2/M6)
├── tests/                    # Testes automatizados (anti-vazamento, parsing, métricas)
├── requirements.txt          # Dependências base (CPU / desenvolvimento local)
└── requirements-gpu.txt      # Dependências extras para GPU (Kaggle / Google Colab)
```

---

## Fluxo de Trabalho da Equipe (GitHub + Kaggle/Colab + Ollama)

1. **Todo o código vive em `src/` no GitHub** — os notebooks em `notebooks/` são apenas *wrappers* finos (~3 células: `git clone`, chamada CLI de `src/` e exportação dos `.jsonl`).
2. **Branches curtas por tarefa:** crie uma branch a partir de `main` (ex.: `feat/m1-febrl-generator`, `feat/m2-baseline-rl`, `exp/m4-phase1`) e abra um Pull Request vinculado à Issue correspondente.
3. **Nunca comitar pesos de modelos** (`.safetensors`, `.bin`, `.gguf`) — mantenha no Git apenas código, configurações e logs `.jsonl` em `results/predictions/`.
4. **Atualize `docs/EXPERIMENT_LOG.md`** ao concluir cada rodada experimental.

### Setup Rápido (Ambiente Local — CPU)

```bash
git clone https://github.com/Projeto-Banco-de-Dados-26-2/entity-matching-LLMs.git
cd entity-matching-LLMs
python -m venv .venv
# Windows: .venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

### Uso em GPU Gratuita (Kaggle / Google Colab)

```python
!git clone https://github.com/Projeto-Banco-de-Dados-26-2/entity-matching-LLMs.git
%cd entity-matching-LLMs
!pip install -q -r requirements.txt -r requirements-gpu.txt
```

---

## Roadmap e Milestones

Acompanhe o progresso na aba **[Milestones](https://github.com/Projeto-Banco-de-Dados-26-2/entity-matching-LLMs/milestones)** e **[Issues](https://github.com/Projeto-Banco-de-Dados-26-2/entity-matching-LLMs/issues)**:

- **M0 — Fundação do Repositório** (até 14/12/2026)
- **M1 — Bases Febrl & Splits Auditados** (até 18/12/2026)
- **M2 — Baseline Tradicional — Marco 1ª VA** (até 18/12/2026)
- **M3 — Cliente Unificado & Teste Piloto (100 pares)** (até 27/01/2027)
- **M4 — Fase 1 Completa (Estudo Macro + QLoRA)** (até 01/02/2027)
- **M5 — Fase 2 Completa (Prompts, Serialização, JSON) & Benchmark Local** (até 04/02/2027)
- **M6 — Análise de Erros, Figuras & Artigo Final** (até 18/02/2027)
