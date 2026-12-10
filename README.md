# entity-matching-LLMs

**Resolução de Entidades com Modelos Abertos: Bases Públicas Clássicas vs. Dados Cadastrais Sintéticos Controlados (Padrão BR)**  
Universidade Federal do Agreste de Pernambuco (**UFAPE**) — Bacharelado em Ciência da Computação  
Disciplina: **Projeto de Banco de Dados (Turma CC5 — 2026.2)** • Docente: **Prof.ª Dra. Priscilla Kelly Machado Vieira Azevedo**  
Equipe: **Grupo C (5 Integrantes)**

---

## Visão Geral do Projeto

Este repositório reúne o código, as configurações experimentais, os logs de predição e os scripts de avaliação da pesquisa do **Grupo C**, inspirada metodologicamente em *Entity Matching using Large Language Models* (Peeters, Steiner & Bizer, EDBT 2025). Em vez de comparar nossos resultados diretamente com tabelas publicadas em bases e hardwares distintos, conduzimos uma **comparação justa sob o mesmo protocolo** avaliando os **mesmos modelos** em **datasets públicos clássicos** versus **datasets cadastrais sintéticos inéditos no padrão brasileiro (PT-BR)**.

### Pergunta Central (RQ)
> Sob o mesmo protocolo experimental e blocagem compartilhada, como o desempenho, a robustez e o custo-benefício de **modelos abertos** de diferentes portes (frente a métodos tradicionais e PLMs) variam entre **datasets públicos clássicos** (`Febrl4` e `WDC Products`) e **datasets cadastrais sintéticos inéditos no padrão brasileiro** sob ruído controlado, e qual é o impacto da engenharia de entrada e saída (serialização, prompts e saída estruturada em JSON) nesses dois contextos?

### Pilares do Desenho Experimental
- **Dois Blocos de Dados (Comparação Justa Público vs. Sintético):**
  - **Bloco Público:** `Febrl4` público (mesmo domínio cadastral de pessoas, em inglês) + `WDC Products` (e-commerce clássico dos slides da disciplina);
  - **Bloco Sintético Controlado (Padrão BR — PT-BR, 0% contaminação):** `S1 — Baixo Ruído`, `S2 — Alto Ruído e Ausências` e `S3 — Hard Negatives / OOD`, gerados por um motor modular (`Faker pt_BR` + corrupções estilo Febrl/GeCo) já preparado para futuras extensões *cross-domain*.
- **Protocolo de Blocagem Única Compartilhada (*Shared Blocking Protocol*):** nas bases tabulares (`Febrl4` e `S1`–`S3`), a blocagem é executada **uma única vez a montante** no `Record Linkage Toolkit`, gerando o mesmo pool congelado de pares candidatos passado no mesmo padrão para **Tradicional**, **PLM leve** e **Modelos Abertos** — evitando mudança de design entre matchers. *Reduction Ratio (RR)* e *Pair Completeness (PC)* são reportados separadamente. CPF (`soc_sec_id`) é removido e todos os splits são *entity-disjoint*.
- **Três paradigmas comparados:**
  1. **Tradicional:** `Record Linkage Toolkit` (Jaro-Winkler/Levenshtein/exata + Random Forest / Regressão Logística);
  2. **PLM Especializado:** modelo pré-treinado leve com fine-tuning (ex.: `RoBERTa` / `BERT PT-BR`);
  3. **Modelos Abertos (LLMs):** portes compacto (`~3B–4B`) e intermediário (`~7B–8B`) em 4-bit + ajuste eficiente **QLoRA** (checkpoints finais travados após o teste piloto de 100 pares do Milestone **M3**).
- **Duas Fases (Controle de Escopo):**
  - **Fase 1 (Macro):** Público (`Febrl4`, `WDC Products`) vs. Sintético BR (`S1`, `S2`, `S3`, com transferência OOD sem retreino em `S3`);
  - **Fase 2 (Ablação focada em 1 base pública + `S2`/`S3`):** serialização (`concat` vs. `key_value`), prompting (`Zero-Shot` com 4–6 variações para DP, `Few-Shot` Random/Jaccard e Regras textuais) e saída (`"yes"` vs. **JSON estruturado**).
- **Infraestrutura 100% Gratuita:** GPUs gratuitas em nuvem (**Kaggle / Google Colab T4**) como ambiente principal reprodutível + via alternativa local (**Ollama**) reportada separadamente por hardware.

---

## Estrutura do Repositório

```text
entity-matching-LLMs/
├── configs/                  # Fonte única de verdade (datasets, perfis de modelos e prompts)
├── data/
│   ├── raw/                  # Bases públicas/sintéticas brutas + gold standard + corruption_tags
│   └── splits/               # Splits pós-blocagem compartilhada (entity-disjoint) para TODOS os matchers
├── docs/
│   └── EXPERIMENT_LOG.md     # Diário versionado de experimentos (commit, hardware, métricas)
├── notebooks/                # Notebooks finos para execução em GPU no Kaggle / Google Colab
├── results/
│   ├── predictions/          # Logs JSONL padronizados (1 linha por par avaliado)
│   └── tables_and_figures/   # Gráficos 300 DPI (PNG/PDF) e tabelas Markdown/LaTeX
├── src/
│   ├── data_gen/             # Gerador modular PT-BR, loaders públicos, blocagem única e splits (M1)
│   ├── baselines/            # Record Linkage Toolkit (M2) e PLM leve (M4)
│   ├── serialization/        # Serializadores concat vs. key_value (M3/M5)
│   ├── llm/                  # Cliente unificado (GPU + Ollama), prompts, JSON e QLoRA (M3–M5)
│   └── evaluation/           # Métricas (F1, PR-AUC, RR/PC, DP), custos e análise de erros (M2/M6)
├── tests/                    # Testes automatizados (anti-vazamento, blocagem compartilhada, JSON)
├── requirements.txt          # Dependências base (CPU / desenvolvimento local)
└── requirements-gpu.txt      # Dependências extras para GPU (Kaggle / Google Colab)
```

---

## Fluxo de Trabalho da Equipe (GitHub + Kaggle/Colab + Ollama)

1. **Todo o código vive em `src/` no GitHub** — os notebooks em `notebooks/` são apenas *wrappers* finos (~3 células: `git clone`, chamada CLI de `src/` e exportação dos `.jsonl`).
2. **Branches curtas por tarefa:** crie uma branch a partir de `main` (ex.: `feat/m1-datasets-blocking`, `feat/m2-baseline-rl`, `exp/m4-phase1`) e abra um Pull Request vinculado à Issue correspondente.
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
- **M1 — Bases Públicas + Sintéticas BR & Splits Auditados** (até 18/12/2026)
- **M2 — Baseline Tradicional — Marco 1ª VA** (até 18/12/2026)
- **M3 — Cliente Unificado & Teste Piloto (100 pares)** (até 27/01/2027)
- **M4 — Fase 1 Completa: Público vs. Sintético + QLoRA** (até 01/02/2027)
- **M5 — Fase 2 Completa (Prompts, Serialização, JSON) & Benchmark Local** (até 04/02/2027)
- **M6 — Análise de Erros, Figuras & Artigo Final** (até 18/02/2027)
