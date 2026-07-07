# LLM Client Classification Evaluator

## What this does
Classifies client email responses as Interested, Not Interested, Uncertain, or Irrelevant using GPT-4o, then measures accuracy against a manually labelled dataset.

## Key finding
95% accuracy on standard inputs. The model consistently misclassified nonsensical/irrelevant responses as Interested due to surface-level enthusiasm signals, a known failure mode in LLM classifiers.

## Files
- evaluate.py — evaluation script
- dataset.csv — 20 manually labelled examples

## How to run
1. Set your OpenAI API key: $env:OPENAI_API_KEY="your-key"
2. Run: python evaluate.py