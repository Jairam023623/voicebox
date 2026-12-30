from __future__ import annotations

import os
import tempfile
import threading
from pathlib import Path

import gradio as gr
import numpy as np
import soundfile as sf
import torch
from transformers import AutoModel

MODEL_ID = "ai4bharat/IndicF5"
SAMPLE_RATE = 24_000
SUPPORTED_LANGUAGES = (
    "Assamese",
    "Bengali",
    "Gujarati",
    "Hindi",
    "Kannada",
    "Malayalam",
    "Marathi",
    "Odia",
    "Punjabi",
    "Tamil",
    "Telugu",
)

_model = None
_model_lock = threading.Lock()


def get_model():
    """Load the model only when the first generation is requested."""
    global _model
    if _model is not None:
        return _model

    with _model_lock:
        if _model is None:
            torch.set_num_threads(max(1, min(4, os.cpu_count() or 2)))
            token = os.getenv("HF_TOKEN")
            kwargs = {"trust_remote_code": True}
            if token:
                kwargs["token"] = token
            _model = AutoModel.from_pretrained(MODEL_ID, **kwargs)
            if hasattr(_model, "eval"):
                _model.eval()
    return _model


def generate_speech(text, reference_audio, reference_transcript, consent):
    if not consent:
        raise gr.Error("Please confirm that you own this voice or have permission to use it.")
    if not text or not text.strip():
        raise gr.Error("Enter the text you want to speak.")
    if not reference_transcript or not reference_transcript.strip():
        raise gr.Error("Enter the exact words spoken in the reference recording.")
    if reference_audio is None:
        raise gr.Error("Upload or record a clean reference voice clip.")

    sample_rate, audio = reference_audio
    audio = np.asarray(audio)
    if audio.size == 0:
        raise gr.Error("The reference recording is empty.")
    if audio.ndim == 2:
        # Gradio returns (samples, channels); average channels to mono.
        audio = audio.mean(axis=1)
    audio = audio.astype(np.float32)

    if len(audio) / float(sample_rate) > 30:
        raise gr.Error("Please use a reference clip of 30 seconds or less.")
    if len(audio) / float(sample_rate) < 3:
        raise gr.Error("Please use at least 3 seconds of clear speech.")

    reference_path = None
    output_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_ref:
            reference_path = tmp_ref.name
        sf.write(reference_path, audio, int(sample_rate), subtype="PCM_16")

        model = get_model()
        generated = model(
            text.strip(),
            ref_audio_path=reference_path,
            ref_text=reference_transcript.strip(),
        )

        generated = np.asarray(generated)
        if generated.dtype == np.int16:
            generated = generated.astype(np.float32) / 32768.0
        else:
            generated = generated.astype(np.float32)
        generated = np.squeeze(generated)
        if generated.ndim != 1 or generated.size == 0:
            raise gr.Error("The model returned an empty or unsupported audio result.")
        if not np.isfinite(generated).all():
            raise gr.Error("The model returned invalid audio. Please try a cleaner reference clip.")

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_out:
            output_path = tmp_out.name
        sf.write(output_path, generated, SAMPLE_RATE, subtype="PCM_16")
        return output_path
    except gr.Error:
        raise
    except Exception as exc:
        raise gr.Error(
            "Voice generation failed. Check that the Space has an HF_TOKEN secret, "
            "that you accepted the IndicF5 model conditions, and try again. "
            f"Technical detail: {type(exc).__name__}: {exc}"
        ) from exc
    finally:
        if reference_path and Path(reference_path).exists():
            Path(reference_path).unlink(missing_ok=True)


with gr.Blocks(title="My Voice AI", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🎙️ My Voice AI
        **Create speech in Indian languages using a reference voice recording.**

        Supported: Assamese · Bengali · Gujarati · Hindi · Kannada · Malayalam ·
        Marathi · Odia · Punjabi · Tamil · Telugu

        This demo uses reference-audio conditioning. It does not train or save a
        permanent voice profile. Use only your own voice or a voice you have
        explicit permission to clone.
        """
    )

    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                label="Text to generate",
                placeholder="మీరు మాట్లాడించాలనుకునే తెలుగు వాక్యాలను ఇక్కడ రాయండి...",
                lines=5,
                max_lines=12,
            )
            reference_audio = gr.Audio(
                label="Your reference voice (record or upload)",
                sources=["upload", "microphone"],
                type="numpy",
            )
            reference_transcript = gr.Textbox(
                label="Exact transcript of the reference recording",
                placeholder="Write exactly what you said in the recording, in the same language.",
                lines=3,
            )
            consent = gr.Checkbox(
                label="I own this voice or have explicit permission to use it.",
                value=False,
            )
            generate_button = gr.Button("Generate voice", variant="primary")
        with gr.Column():
            output_audio = gr.Audio(label="Generated speech", type="filepath")
            gr.Markdown(
                """
                **Tips for a better result**
                - Record in a quiet room with one speaker.
                - Speak naturally; avoid music and background noise.
                - Use 3–20 seconds of clear speech and type its exact transcript.
                - Keep the generated text in one of the 11 supported languages.
                """
            )

    generate_button.click(
        fn=generate_speech,
        inputs=[text_input, reference_audio, reference_transcript, consent],
        outputs=output_audio,
    )

if __name__ == "__main__":
    demo.queue(default_concurrency_limit=1).launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        max_file_size="15mb",
    )
