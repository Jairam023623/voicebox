# My Voice AI — implementation plan

## Goal
Build a browser-first, zero-subscription voice-generation website with user-controlled reference-voice cloning. Prioritize Telugu and other Indian languages, then expand to the union of languages supported by installed engines.

## Branch and safety
- Development branch: `my-voice-ai`
- Base: `main`
- Keep all work isolated from `main` until tested.
- Never expose an inference API publicly without authentication, rate limits, private profile ownership, upload validation, protected audio storage, and explicit voice-consent checks.

## Strategy change: CPU-first Indian-language launch
The original Maya 2 Native-first plan depended on a large GPU model and was not a realistic zero-cost hosting starting point. The launch path now uses a separate, lightweight Hugging Face Gradio Space in `hf-space/`, powered by AI4Bharat IndicF5.

### Why IndicF5
- Official model: `ai4bharat/IndicF5`.
- Supports Assamese, Bengali, Gujarati, Hindi, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil, and Telugu.
- Reference-conditioned generation accepts target text, a reference audio path, and the exact transcript of that reference audio.
- The Hugging Face model card lists 0.4B parameters and MIT licensing.
- The model card requires users to accept its access conditions and explicitly prohibits cloning voices without permission.
- This is reference-conditioned voice generation, not a permanently trained personal voice profile. The uploaded sample guides each generation.
- The model card notes that Indic-Speak is newer and supports 22 Indian languages with improved TTS; evaluate it separately, but do not replace IndicF5 until its reference-voice cloning behavior and API are verified.

### Free hosting plan
- Use Hugging Face Spaces CPU Basic as the first deployment target: 2 vCPU and 16 GB RAM are listed as free.
- Load model weights lazily on the first generation request, not at app startup.
- Limit each reference recording to 3–30 seconds and queue generation one at a time.
- The free Space filesystem is not persistent. Do not promise permanent storage of recordings, profiles, generated audio, or model cache.
- CPU inference speed and peak memory are not yet verified. Test before presenting the Space as production-ready.
- The model is gated: the Space owner must accept the model conditions and configure an `HF_TOKEN` secret. Never commit the token.

## Current standalone Space implementation
Files in `hf-space/`:
- `README.md`: Hugging Face Gradio Space metadata, model access setup, hardware and consent notes.
- `requirements.txt`: focused dependencies for IndicF5 inference and the Gradio UI.
- `app.py`: lazy model loader, reference audio + transcript inputs, voice consent checkbox, generated WAV output, temporary reference-file cleanup, and single-request queue.

The app uses the official model-card inference interface:
`AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True)`, then calls the model with target text, `ref_audio_path`, and `ref_text`. Output is written as 24 kHz WAV.

## Existing Voicebox application
- The repository already contains a React/Vite web client under `web/` and a FastAPI backend.
- Existing backend engine registry includes Qwen, LuxTTS, Chatterbox, TADA, Kokoro, and OmniVoice, plus experimental Zonos3.
- LuxTTS is described in the repository as CPU-friendly but English-only. Existing engines should remain intact.
- The full Voicebox backend dependency set is large and is not suitable for a small free web host as-is. The separate Space avoids installing every desktop/local engine.
- Keep the existing web application and desktop functionality intact while validating the standalone Indian-language experience.

## Maya 2 Native
Keep Maya 2 Native as an optional future GPU engine, not a launch dependency. It supports 12 languages including Telugu but has a much larger memory/VRAM requirement and is not the first choice for free CPU hosting.

## Security and privacy
- The UI requires users to confirm they own the voice or have explicit permission.
- Reference audio is written to a temporary WAV file and deleted after inference.
- Generated WAV files are temporary Space outputs; free-tier restarts may clear them.
- Do not add a permanent profile database or public audio gallery without authentication and owner-scoped access.
- Never place Hugging Face tokens in source code, frontend variables, or Git history.

## Delivery phases
1. [x] Create `my-voice-ai` branch and brand web document title/metadata.
2. [x] Add CPU-first IndicF5 Gradio Space starter.
3. [ ] Validate dependency installation and model loading in a clean CPU environment.
4. [ ] Test Telugu reference-voice generation, output playback, and download.
5. [ ] Deploy the Space after the owner accepts model conditions and configures `HF_TOKEN`.
6. [ ] Add a polished custom browser frontend and secure profile/history storage only if persistent hosting is available.
7. [ ] Evaluate Indic-Speak for broader language coverage and Maya 2 Native as an optional GPU engine.
8. [ ] Run privacy/security review and end-to-end tests before public promotion.

## Acceptance criteria
- Browser-based generation works without paid APIs.
- Telugu voice generation is tested with real audio, not assumed from model metadata.
- Reference transcript and audio are both required.
- Consent is required before generation.
- No secrets are committed.
- The site clearly explains free-tier limitations and does not claim permanent storage or unlimited generation.
- Existing Voicebox engines and desktop functionality remain unaffected.

## Current status
- [x] Repository inspected.
- [x] `my-voice-ai` branch created from `main`.
- [x] Web document title and metadata branded.
- [x] IndicF5 Space starter committed.
- [ ] Runtime dependency and model inference tests.
- [ ] Actual Space deployment.
- [ ] Custom frontend, persistent profiles, and broader language routing.
