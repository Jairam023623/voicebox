# My Voice AI — implementation plan

## Goal
Build a browser-first, zero-subscription voice-generation website with user-controlled reference-voice cloning. Prioritize Telugu and other Indian languages, then expand to the union of languages supported by installed engines.

## Branch and safety
- Development branch: `my-voice-ai`
- Base: `main`
- Keep all work isolated from `main` until tested.
- Never expose an inference API publicly without authentication, rate limits, private profile ownership, upload validation, protected audio storage, and explicit voice-consent checks.

## Strategy change: Indian-language model on free ZeroGPU
The original Maya 2 Native-first plan depended on a dedicated GPU host and was not a realistic zero-cost launch. The launch path now uses a separate Gradio Space in `hf-space/`, powered by AI4Bharat IndicF5 and Hugging Face ZeroGPU.

### Why IndicF5
- Official model: `ai4bharat/IndicF5`.
- Supports Assamese, Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil, and Telugu.
- Reference-conditioned generation accepts target text, a reference audio path, and the exact transcript of that reference audio.
- The Hugging Face model card lists 0.4B parameters and MIT licensing.
- The model card requires users to accept its access conditions and explicitly prohibits cloning voices without permission.
- This is reference-conditioned voice generation, not a permanently trained personal voice profile. The uploaded sample guides each generation.
- The model card notes that Indic-Speak is newer and supports 22 Indian languages with improved TTS; evaluate it separately, but do not replace IndicF5 until its reference-voice cloning behavior and API are verified.

### Free hosting plan
- Hugging Face documents free personal ZeroGPU hosting for accounts in good standing (verified email, account older than 30 days), up to two Spaces per account.
- Free ZeroGPU accounts have a documented 5-minute daily GPU quota. This is not unlimited; requests may wait in a shared queue.
- Ordinary Gradio/Docker CPU Spaces require a paid plan for creation on personal accounts, even though CPU Basic has no hourly compute charge. Do not rely on CPU Basic for a free personal account.
- The Space is configured for ZeroGPU with `@spaces.GPU(duration=120)`; the model is placed on CUDA at module scope as required by ZeroGPU.
- The free Space filesystem is not persistent. Do not promise permanent storage of recordings, profiles, generated audio, or model cache.
- Test actual startup and Telugu generation before presenting the Space as working.
- The model is gated: the Space owner must accept the model conditions and configure an `HF_TOKEN` secret. Never commit the token.

## Current standalone Space implementation
Files in `hf-space/`:
- `README.md`: Hugging Face Gradio Space metadata, ZeroGPU setup, model access, quota and consent notes.
- `requirements.txt`: focused dependencies for IndicF5 and the ZeroGPU Gradio UI.
- `app.py`: ZeroGPU-decorated generation function, reference audio + transcript inputs, voice consent checkbox, generated WAV output, temporary reference-file cleanup, and single-request queue.

The app uses the official model-card inference interface:
`AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True)`, then calls the model with target text, `ref_audio_path`, and `ref_text`. Output is written as 24 kHz WAV.

## Existing Voicebox application
- The repository already contains a React/Vite web client under `web/` and a FastAPI backend.
- Existing backend engine registry includes Qwen, LuxTTS, Chatterbox, TADA, Kokoro, and OmniVoice, plus experimental Zonos3.
- LuxTTS is described in the repository as CPU-friendly but English-only. Existing engines should remain intact.
- The full Voicebox backend dependency set is large and is not suitable for a small free web host as-is. The separate Space avoids installing every desktop/local engine.
- Keep the existing web application and desktop functionality intact while validating the standalone Indian-language experience.

## Maya 2 Native
Keep Maya 2 Native as an optional future engine, not a launch dependency. It supports 12 languages including Telugu but is a larger model with dedicated GPU requirements. Revisit it if a suitable grant or free GPU allocation becomes available.

## Security and privacy
- The UI requires users to confirm they own the voice or have explicit permission.
- Reference audio is written to a temporary WAV file and deleted after inference.
- Generated WAV files are temporary Space outputs; free-tier restarts may clear them.
- Do not add a permanent profile database or public audio gallery without authentication and owner-scoped access.
- Never place Hugging Face tokens in source code, frontend variables, or Git history.

## Delivery phases
1. [x] Create `my-voice-ai` branch and brand web document title/metadata.
2. [x] Add IndicF5 Gradio Space starter configured for ZeroGPU.
3. [ ] Validate dependency installation and model loading in a clean ZeroGPU Space.
4. [ ] Test Telugu reference-voice generation, output playback, and download.
5. [ ] Deploy the Space after the owner accepts model conditions and configures `HF_TOKEN`.
6. [ ] Add a polished custom browser frontend and secure profile/history storage only if persistent hosting is available.
7. [ ] Evaluate Indic-Speak for broader language coverage and Maya 2 Native as an optional engine.
8. [ ] Run privacy/security review and end-to-end tests before public promotion.

## Acceptance criteria
- Browser-based generation works without paid APIs within free ZeroGPU quota.
- Telugu voice generation is tested with real audio, not assumed from model metadata.
- Reference transcript and audio are both required.
- Consent is required before generation.
- No secrets are committed.
- The site clearly explains daily quota and does not claim permanent storage or unlimited generation.
- Existing Voicebox engines and desktop functionality remain unaffected.

## Current status
- [x] Repository inspected.
- [x] `my-voice-ai` branch created from `main`.
- [x] Web document title and metadata branded.
- [x] IndicF5 ZeroGPU Space starter committed.
- [ ] Runtime dependency and model inference tests.
- [ ] Actual Space deployment.
- [ ] Custom frontend, persistent profiles, and broader language routing.
