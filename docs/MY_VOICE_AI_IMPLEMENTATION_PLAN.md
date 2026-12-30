# My Voice AI — implementation plan

## Goal
Turn this Voicebox fork into a browser-first multilingual voice studio named **My Voice AI**, preserving the upstream Voicebox functionality while adding a model-routing layer for user-owned voice cloning and text-to-speech.

## Branch and safety
- Development branch: `my-voice-ai`
- Base: `main`
- Keep all work isolated from `main` until it has been tested.
- Do not expose the inference API publicly without authentication, rate limits, private profile ownership, upload validation, and protected audio storage.

## Repository findings
- The repository already contains a React/Vite web client under `web/` and the shared React application under `app/`.
- The Python FastAPI backend already provides profile/sample management, TTS generation, generation history, model management, and audio handling.
- Voice profiles distinguish cloned, preset, and designed voices.
- Existing language validation is hard-coded in Pydantic request models and must become capability-driven or be expanded consistently across profile creation, generation, and transcription.
- Existing engine registry has Qwen, LuxTTS, Chatterbox, TADA, Kokoro, and OmniVoice, plus experimental Zonos3. It does not currently register Maya 2 Native.
- The web entry document currently carries the upstream Voicebox page title and Vite favicon.

## Language strategy
"All languages" means the union of languages genuinely supported by installed, enabled engines, not a promise of every language spoken worldwide. The UI should load supported language capabilities from the backend and show only valid engine/language combinations.

### Indian-language engine
- Evaluate and integrate Maya 2 Native (`maya-research/maya2-native`) as the preferred Indian-language engine.
- Its published language list is Assamese (as), Bengali (bn), English (en), Gujarati (gu), Hindi (hi), Kannada (kn), Malayalam (ml), Marathi (mr), Odia (or), Punjabi (pa), Tamil (ta), and Telugu (te).
- It supports zero-shot voice cloning, cross-lingual synthesis, and 24 kHz mono output.
- Model weights and inference code are Apache-2.0; retain required third-party notices, including the Mimi component's CC-BY-4.0 attribution.
- Reference deployment targets Linux, Python 3.10–3.12 and NVIDIA CUDA 12.8. The model is approximately 5 GB BF16 and the documented loading peak is about 9.2 GB plus CUDA context; plan for a GPU with at least 12 GB VRAM. Do not assume free-tier CPU hosting can run it.
- Maya package/API uses the `maya3` package and `Maya3TTS` loader despite the public model name being Maya 2 Native. Verify exact package interface against its official model card before implementation.

### Other languages
- Preserve current Voicebox engines and use their declared language/model capabilities.
- Route each request to a compatible engine based on the chosen language, selected voice profile, and model availability.
- Never silently route to a model that does not support the requested language.
- Show an explicit unavailable message if no installed engine supports a language.

## Delivery phases
1. **Brand and web baseline** — change web document title/metadata and update visible app branding without removing desktop functionality.
2. **Capability registry** — expose a normalized backend endpoint containing enabled engines, language codes, voice types, model requirements, and availability.
3. **Maya adapter** — add an isolated backend adapter and optional dependency group; lazy-load weights; support reference audio + exact transcript + target language; return standard audio output compatible with generation history.
4. **API validation and routing** — remove inconsistent hard-coded language lists where safe; validate against the selected engine's capabilities; preserve old API behavior for existing engines.
5. **Web UX** — voice profile upload/recording, language-aware engine selection, text editor, generation progress, audio preview, history, and WAV/MP3 export.
6. **Security and privacy** — authentication, owner-scoped profiles and generations, secure upload limits, private storage, deletion controls, and consent confirmation for cloned voices.
7. **Deployment** — web frontend and API can be deployed separately or together; use persistent storage. GPU inference requires a GPU host. A free CPU-only deployment is a limited demo, not an always-on production voice-cloning service.
8. **Verification** — run backend tests, frontend type/lint/build checks, and real audio tests for Telugu plus representative languages before enabling the engine by default.

## Acceptance criteria
- Web page is branded My Voice AI.
- Browser can create a private voice profile using a permitted recording and transcript.
- Backend returns an accurate list of supported languages and engines.
- Telugu, Hindi, Kannada, Tamil and other Maya-listed languages are tested with real generated audio.
- Existing Voicebox engines remain usable and are not broken by the new adapter.
- Generation history and downloads work.
- No public deployment is described as free/unlimited unless its actual compute, storage, and usage limits support that claim.

## Current status
- [x] Repository inspected.
- [x] `my-voice-ai` branch created from `main`.
- [ ] Brand changes beyond the web document title.
- [ ] Capability registry.
- [ ] Maya 2 Native backend adapter.
- [ ] Language-aware UI and routing.
- [ ] Tests and deployment.
