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

A browser-based Indian-language voice generation demo powered by AI4Bharat IndicF5 and Hugging Face ZeroGPU.

## Supported languages

Assamese, Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil and Telugu.

## Create and deploy the free Space

1. Sign in to Hugging Face. Free personal accounts in good standing can host up to two ZeroGPU Spaces; the account must have a verified email and be at least 30 days old.
2. Create a new **Gradio** Space named `my-voice-ai` and select **ZeroGPU** hardware.
3. In your GitHub repository, open **Settings → Secrets and variables → Actions**.
4. Add the variable `HF_SPACE_ID` with your Hugging Face Space ID, for example `your-hf-username/my-voice-ai`.
5. Add the secret `HF_SPACE_TOKEN` with a Hugging Face token that has write access to that Space.
6. The GitHub Actions workflow will copy the app files from `hf-space/` to the Space whenever those files change. You can also run **Actions → Deploy My Voice AI to Hugging Face Space → Run workflow**.

## Model access setup

IndicF5 requires users to review and accept the model conditions before the Space can download it:

1. Open https://huggingface.co/ai4bharat/IndicF5 while signed in.
2. Review and accept the model access conditions.
3. Create a Hugging Face token with read access to the gated model at https://huggingface.co/settings/tokens.
4. In the Space, open **Settings → Variables and secrets** and add a secret named `HF_TOKEN` with that token. This is separate from the GitHub Actions deployment token.

Do not put the token in source code or commit it to Git.

## Free usage limits

Hugging Face documents a free ZeroGPU quota of **5 minutes of GPU time per day per free account**. Requests may wait in a shared queue, and generation is limited to 120 seconds per request in this starter. The Space can sleep when inactive. This is suitable for a small personal demo, not unlimited public use.

The ZeroGPU model is loaded on startup and moved to CUDA as required by the platform. The first startup downloads the model and may take several minutes.

## Voice consent and privacy

Only use reference recordings of your own voice or voices for which you have explicit permission. The app does not create a permanent trained voice profile; it uses the uploaded reference clip and its transcript for each generation. The temporary reference WAV is deleted after inference. Generated output and model cache are subject to the Space's temporary storage lifecycle.

## Run locally

This starter is configured for Hugging Face ZeroGPU. For local development, adapt the model device to the available hardware before running:

```bash
pip install -r requirements.txt
python app.py
```

Model card: https://huggingface.co/ai4bharat/IndicF5  
Source: https://github.com/AI4Bharat/IndicF5  
ZeroGPU documentation: https://huggingface.co/docs/hub/spaces-zerogpu
