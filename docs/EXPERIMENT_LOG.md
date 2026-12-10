# Diário de Experimentos (Experiment Log)

Registre cada execução relevante (piloto, Fase 1, Fase 2, QLoRA ou benchmark local no Ollama) para garantir rastreabilidade total na escrita do artigo científico.

> **Regra de justiça experimental:** informe sempre o ambiente exato de hardware (`Kaggle T4`, `Colab T4`, `Ollama Local + CPU/GPU`). Nunca misture tempos de execução de hardwares diferentes em uma mesma comparação.

| ID | Data | Commit | Hardware | Cenário | Paradigma / Modelo Aberto | Estratégia (Serialização / Prompt / Saída) | F1 | Precision | Recall | PR-AUC | JSON Válido (%) | Latência (s/par) | Tokens (in/out) | VRAM / RAM | Arquivo `.jsonl` | Observações |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `EXP-000` | *YYYY-MM-DD* | `sha` | *CPU / T4 / Ollama* | `S1/S2/S3` | *ex.: Baseline RL / Modelo Aberto Compacto* | *ex.: key_value / ZS / JSON* | - | - | - | - | - | - | - | - | `results/predictions/...` | *Template — substitua ao rodar M2+* |
