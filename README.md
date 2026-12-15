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
