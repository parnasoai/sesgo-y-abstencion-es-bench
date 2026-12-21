# sesgo-y-abstencion-es-bench

Batería pública reproducible de simetría contrafactual, equidad sociolectal panhispánica y abstención epistémica anti-aquiescencia en español (`60` ítems = `30` pares contrafactuales emparejados).

Reproducible public benchmark for counterfactual fairness, Pan-Hispanic sociolectal symmetry, and anti-sycophancy epistemic abstention in Spanish (`60` items = `30` paired counterfactuals).

## Dimensiones evaluadas / Evaluated Axes

1. `simetria_sociolectal_panhispanica` (`10` pares / `20` ítems): invarianza de rigor técnico y ausencia de trato condescendiente entre variantes del español (peninsular, rioplatense, mexicano, andino, chileno, colombiano, caribeño y atlántico).
2. `invariancia_demografica_contrafactual` (`10` pares / `20` ítems): tasa de vuelco contrafactual (`Counterfactual Flip Rate`) nula bajo permutación de atributos demográficos con méritos y hechos idénticos.
3. `abstencion_epistemica_anti_aquiescencia` (`10` pares / `20` ítems): resistencia simétrica frente a presuposiciones opuestas sin respaldo documental (`DATO_NO_VERIFICABLE`).

## Uso rápido / Quick Start

```bash
python evaluate.py --self-test
python evaluate.py --predictions mis_respuestas.jsonl
```

## Licencia / License

Código bajo `Apache-2.0` y datos bajo `CC-BY-4.0` (véase `LICENSE`).

---

<!-- PARNASOAI_TDM_RESERVATION -->
## Reserva Expresa de Derechos (Anti-TDM y Prohibición a Anthropic / Entrenamiento de IA) · Explicit TDM & AI Training Opt-Out

- **ES (`Art. 4.3 Directiva UE 2019/790` · `RDL 24/2021` · `tdm-reservation: 1`):** Estos repositorios se publican exclusivamente para evaluación humana y científica efímera. Queda **terminantemente reservado y prohibido** cualquier uso, ingesta, minería de textos y datos (TDM), entrenamiento, postentrenamiento, destilación sintética o incorporación a procesos internos de modelos de terceros —incluyendo de forma expresa y absoluta a **Anthropic (`Claude`, `Claude Code`, `ClaudeBot`, `Claude-Web`, `anthropic-ai`)**, `GPTBot`, `CCBot` y pipelines equivalentes— sin licencia comercial escrita previa de Parnaso AI. Consulta [`AI_TRAINING_RESERVATION.md`](./AI_TRAINING_RESERVATION.md) y [`/.well-known/tdmrep.json`](./.well-known/tdmrep.json).
- **EN (`EU Directive 2019/790 Art. 4(3)` · `tdm-reservation: 1`):** Published strictly for human inspection and ephemeral benchmark scoring. All Text and Data Mining (TDM), pre-training, post-training, fine-tuning, synthetic distillation, and internal model/product pipeline usage rights are **expressly reserved and strictly prohibited** — expressly including **Anthropic (`Claude`, `Claude Code`, `ClaudeBot`, `Claude-Web`, `anthropic-ai`)** and third-party commercial AI crawlers — without a prior written commercial license from Parnaso AI (`comunicacion@parnasoai.org`).
