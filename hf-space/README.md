---
title: My Voice AI
emoji: 🎙️
colorFrom: indigo
colorTo: purple
sdk: gradio
sdk_version: 5.29.0
app_file: app.py
pinned: false
---

# My Voice AI

A small browser-based Indian-language voice generation demo powered by AI4Bharat IndicF5.

## Supported languages

Assamese, Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil and Telugu.

## Model access setup

IndicF5 requires users to review and accept the model conditions on its Hugging Face page before the Space can download it:

1. Open https://huggingface.co/ai4bharat/IndicF5 while signed in.
2. Review and accept the model access conditions.
3. Create a Hugging Face read token at https://huggingface.co/settings/tokens.
4. In this Space, open **Settings → Variables and secrets** and add a secret named `HF_TOKEN` with that token.

Do not put the token in source code or commit it to Git.

## Hardware

Start with **CPU Basic** (free, 2 vCPU / 16 GB RAM). The model has 0.4B parameters, but CPU generation may be slow. The first request downloads model files and may take several minutes. The Space filesystem is not persistent on the free tier, so cached model files and temporary audio can be lost after a restart.

This is a best-effort free demo, not a guaranteed always-on service. If CPU memory or inference time proves insufficient, do not upgrade hardware without reviewing the cost.

## Voice consent

Only use reference recordings of your own voice or voices for which you have explicit permission. The app does not create a permanent trained voice profile; it uses the uploaded reference clip and its transcript for each generation. Temporary files are created during inference and are not intended as a persistent voice library.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Model card: https://huggingface.co/ai4bharat/IndicF5  
Source: https://github.com/AI4Bharat/IndicF5
