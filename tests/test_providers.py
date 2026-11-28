"""core/audio.py, core/stt.py, core/llm.py: fakes, Groq adapters on a fake client, parsing."""

import dataclasses
import io
import json
import logging
import sys
import wave

import pytest

from core.audio import AudioChunk, AudioUnavailable, FakeAudioSource, SoundDeviceAudioSource
from core.llm import (
    Advice,
    FakeAdvisor,
    GroqAdvisor,
    build_system_prompt,
    load_context,
    parse_advice,
)
from core.stt import FakeTranscriber, GroqTranscriber
from tests.fakes import (
    SECRET,
    FakeGroqClient,
    fake_groq_module,
    fake_sounddevice_module,
    run_python,
    uploaded_bytes,
)

PCM = bytes(range(256)) * 25  # 6400 bytes of 16-bit mono "audio"
CHUNK = AudioChunk(PCM)
STT_MODEL = "whisper-large-v3-turbo"
LLM_MODEL = "llama-3.3-70b-versatile"
PROMPT = "You are ALFRED. Agency floor is 14000 dollars."
ADVICE_JSON = json.dumps({
    "cue": "A six-week MVP is achievable at 18,500 dollars.",
    "bullets": ["Hold the target", "Trade scope before price"],
    "target": 18500,
    "leverage": "High",
    "directive": "Hold target price; trade scope if pushed.",
    "rationale": ["Client has a firm launch date"],
    "sources": ["pricing.md"],
})


# --- imports stay lazy --------------------------------------------------------------------

def test_importing_core_does_not_import_optional_packages_or_qt(tmp_path):
    code = (
        "import sys" + chr(10)
        + "import core.audio, core.stt, core.llm, core.session, core.store, core.quoter" + chr(10)
        + "import core.config, core.platform_support" + chr(10)
        + "loaded = [n for n in ('groq', 'sounddevice', 'keyboard', 'PyQt6') if n in sys.modules]" + chr(10)
        + "print('loaded:', loaded)" + chr(10)
        + "sys.exit(1 if loaded else 0)" + chr(10)
    )
    result = run_python(code, tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    assert list(tmp_path.iterdir()) == []


# --- audio --------------------------------------------------------------------------------

def test_audio_chunk_defaults_and_immutability():
    chunk = AudioChunk(b"abcd")
    assert (chunk.data, chunk.sample_rate, chunk.source) == (b"abcd", 16000, "mic")
    assert AudioChunk(b"x", 8000, "system") == AudioChunk(data=b"x", sample_rate=8000, source="system")
    with pytest.raises(dataclasses.FrozenInstanceError):
        chunk.data = b""


def test_audio_unavailable_is_a_runtime_error():
    assert issubclass(AudioUnavailable, RuntimeError)


def test_fake_audio_source_yields_chunks_then_none():
    first, second = AudioChunk(b"one"), AudioChunk(b"two", source="system")
    source = FakeAudioSource([first, second])
    source.start()
    assert source.read_chunk() is first
    assert source.read_chunk() is second
    assert source.read_chunk() is None
    assert source.read_chunk() is None
    source.stop()


def test_fake_audio_source_accepts_any_iterable():
    source = FakeAudioSource(AudioChunk(bytes([n])) for n in range(3))
    source.start()
    assert [source.read_chunk().data for _ in range(3)] == [b"\x00", b"\x01", b"\x02"]
    assert source.read_chunk() is None
    assert FakeAudioSource([]).read_chunk() is None


def test_sounddevice_source_constructs_without_the_package():
    SoundDeviceAudioSource()
    SoundDeviceAudioSource(chunk_seconds=2.0, sample_rate=8000, device=3)
    assert sys.modules.get("sounddevice") is None  # still the conftest block: never imported


def test_sounddevice_source_start_without_the_package_raises_audio_unavailable():
    source = SoundDeviceAudioSource()
    with pytest.raises(AudioUnavailable):
        source.start()
    assert source.read_chunk() is None
    source.stop()


@pytest.mark.parametrize("fail_on", ["open", "start"])
def test_sounddevice_source_device_failure_raises_audio_unavailable(monkeypatch, fail_on):
    fake = fake_sounddevice_module(fail_on=fail_on)
    monkeypatch.setitem(sys.modules, "sounddevice", fake)
    source = SoundDeviceAudioSource()
    with pytest.raises(AudioUnavailable):
        source.start()
    assert not any(stream.active for stream in fake.streams)
    source.stop()


def test_sounddevice_source_captures_from_a_fake_device(monkeypatch):
    fake = fake_sounddevice_module()
    monkeypatch.setitem(sys.modules, "sounddevice", fake)
    source = SoundDeviceAudioSource(chunk_seconds=1.0, sample_rate=16000)
    source.start()
    (stream,) = fake.streams
    assert stream.active
    assert stream.kwargs.get("samplerate") == 16000
    assert source.read_chunk() is None  # nothing captured yet

    second_of_audio = b"\x01\x00" * 16000  # not zeros: a chunk of pure silence is reported, not returned
    stream.feed(second_of_audio[:10000])
    assert source.read_chunk() is None  # not a full chunk yet
    stream.feed(second_of_audio[10000:])
    chunk = source.read_chunk()
    assert isinstance(chunk, AudioChunk)
    assert (chunk.sample_rate, chunk.source, len(chunk.data)) == (16000, "mic", 32000)
    assert source.read_chunk() is None

    source.stop()
    assert not stream.active and stream.closed
    source.stop()


# --- speech to text -----------------------------------------------------------------------

def test_fake_transcriber_returns_lines_in_order_then_silence():
    transcriber = FakeTranscriber(["first line", "second line"])
    assert transcriber.transcribe(CHUNK) == "first line"
    assert transcriber.transcribe(CHUNK) == "second line"
    assert transcriber.transcribe(CHUNK) == ""
    assert transcriber.transcribe(CHUNK) == ""
    assert FakeTranscriber(iter(["only"])).transcribe(CHUNK) == "only"


def test_groq_transcriber_sends_wav_bytes_and_the_model():
    client = FakeGroqClient(text="Could you build the platform in six weeks?")
    transcriber = GroqTranscriber(SECRET, STT_MODEL, client=client)
    assert transcriber.transcribe(CHUNK) == "Could you build the platform in six weeks?"

    (request,) = client.transcription_calls
    assert request["model"] == STT_MODEL
    payload = uploaded_bytes(request["file"])
    assert payload[:4] == b"RIFF" and payload[8:12] == b"WAVE"
    with wave.open(io.BytesIO(payload)) as wav:
        assert wav.getframerate() == CHUNK.sample_rate
        assert wav.readframes(wav.getnframes()) == PCM
    assert client.chat_calls == []


def test_groq_transcriber_uses_the_chunks_sample_rate_and_the_given_model():
    client = FakeGroqClient(text="ok")
    GroqTranscriber(SECRET, "whisper-large-v3", client=client).transcribe(AudioChunk(PCM, 8000, "system"))
    (request,) = client.transcription_calls
    assert request["model"] == "whisper-large-v3"
    with wave.open(io.BytesIO(uploaded_bytes(request["file"]))) as wav:
        assert wav.getframerate() == 8000


def test_groq_transcriber_never_puts_the_key_in_the_request():
    client = FakeGroqClient(text="ok")
    GroqTranscriber(SECRET, STT_MODEL, client=client).transcribe(CHUNK)
    (request,) = client.transcription_calls
    assert SECRET not in repr({k: v for k, v in request.items() if k != "file"})
    assert SECRET.encode() not in uploaded_bytes(request["file"])


def test_groq_transcriber_returns_empty_string_for_silence():
    assert GroqTranscriber(SECRET, STT_MODEL, client=FakeGroqClient(text="")).transcribe(CHUNK) == ""


def test_groq_transcriber_with_injected_client_never_imports_groq():
    GroqTranscriber(SECRET, STT_MODEL, client=FakeGroqClient(text="ok")).transcribe(CHUNK)
    assert sys.modules.get("groq") is None


def test_groq_transcriber_builds_its_own_client_lazily(monkeypatch):
    client = FakeGroqClient(text="built lazily")
    groq = fake_groq_module(client)
    monkeypatch.setitem(sys.modules, "groq", groq)
    transcriber = GroqTranscriber(SECRET, STT_MODEL)
    assert transcriber.transcribe(CHUNK) == "built lazily"
    assert groq.constructed and groq.constructed[0]["api_key"] == SECRET
    assert len(client.transcription_calls) == 1


def test_groq_transcriber_without_the_package_fails_without_the_key():
    with pytest.raises(Exception) as caught:
        GroqTranscriber(SECRET, STT_MODEL).transcribe(CHUNK)
    assert SECRET not in str(caught.value) and SECRET not in repr(caught.value)


def assert_no_secret(exc, caplog, capsys):
    assert SECRET not in str(exc) and SECRET not in repr(exc)
    assert all(SECRET not in str(arg) for arg in exc.args)
    assert SECRET not in caplog.text
    captured = capsys.readouterr()
    assert SECRET not in captured.out and SECRET not in captured.err


@pytest.mark.parametrize("error", [
    RuntimeError("429 rate limit exceeded, retry in 12s"),
    ConnectionError("connection refused"),
    TimeoutError("request timed out"),
])
def test_groq_transcriber_errors_propagate_without_the_key(error, caplog, capsys):
    caplog.set_level(logging.DEBUG)
    transcriber = GroqTranscriber(SECRET, STT_MODEL, client=FakeGroqClient(error=error))
    with pytest.raises(Exception) as caught:
        transcriber.transcribe(CHUNK)
    assert_no_secret(caught.value, caplog, capsys)


def test_groq_transcriber_redacts_a_key_echoed_by_the_sdk(caplog, capsys):
    caplog.set_level(logging.DEBUG)
    error = RuntimeError(f"401 invalid api key: Bearer {SECRET}")
    transcriber = GroqTranscriber(SECRET, STT_MODEL, client=FakeGroqClient(error=error))
    with pytest.raises(Exception) as caught:
        transcriber.transcribe(CHUNK)
    assert "401" in str(caught.value)
    assert_no_secret(caught.value, caplog, capsys)


def test_provider_reprs_do_not_show_the_key():
    client = FakeGroqClient()
    assert SECRET not in repr(GroqTranscriber(SECRET, STT_MODEL, client=client))
    assert SECRET not in repr(GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=client))


# --- context and prompt -------------------------------------------------------------------

@pytest.fixture
def context_dir(tmp_path):
    folder = tmp_path / "context"
    folder.mkdir()
    (folder / "pricing.md").write_text("Agency floor is 14000 dollars.", encoding="utf-8")
    (folder / "agency.md").write_text("We build FastAPI backends.", encoding="utf-8")
    (folder / "notes.txt").write_text("not markdown, must be ignored", encoding="utf-8")
    (folder / "archive").mkdir()
    (folder / "archive" / "old.md").write_text("nested, not part of the folder", encoding="utf-8")
    return folder


def test_load_context_reads_markdown_files_sorted_by_name(context_dir):
    context = load_context(context_dir)
    assert list(context) == ["agency.md", "pricing.md"]
    assert context["agency.md"] == "We build FastAPI backends."
    assert context["pricing.md"] == "Agency floor is 14000 dollars."
    assert load_context(str(context_dir)) == context


def test_load_context_missing_or_empty_dir_gives_empty_dict(tmp_path):
    assert load_context(tmp_path / "missing") == {}
    (tmp_path / "empty").mkdir()
    assert load_context(tmp_path / "empty") == {}


def test_build_system_prompt_includes_each_file_name_and_text(context_dir):
    prompt = build_system_prompt(context_dir)
    assert isinstance(prompt, str)
    for expected in ("agency.md", "We build FastAPI backends.", "pricing.md",
                     "Agency floor is 14000 dollars."):
        assert expected in prompt
    assert "must be ignored" not in prompt
    assert prompt.index("agency.md") < prompt.index("pricing.md")


def test_build_system_prompt_works_with_an_empty_dir(tmp_path):
    (tmp_path / "empty").mkdir()
    prompt = build_system_prompt(tmp_path / "empty")
    assert isinstance(prompt, str)
    assert "pricing.md" not in prompt


def test_build_system_prompt_changes_with_the_context(context_dir, tmp_path):
    (tmp_path / "empty").mkdir()
    assert build_system_prompt(context_dir) != build_system_prompt(tmp_path / "empty")


def test_the_repo_context_folder_loads():
    from tests.fakes import REPO_ROOT

    context = load_context(REPO_ROOT / "context")
    assert context and all(name.endswith(".md") for name in context)
    assert all(text.strip() for text in context.values())


# --- parse_advice -------------------------------------------------------------------------

def test_advice_defaults_and_immutability():
    advice = Advice("Say this")
    assert advice == Advice(cue="Say this", bullets=(), target=None, leverage=None,
                            directive=None, rationale=(), sources=())
    with pytest.raises(dataclasses.FrozenInstanceError):
        advice.cue = "changed"


def test_parse_advice_reads_a_full_json_object():
    advice = parse_advice(ADVICE_JSON)
    assert advice == Advice(
        cue="A six-week MVP is achievable at 18,500 dollars.",
        bullets=("Hold the target", "Trade scope before price"),
        target=18500,
        leverage="High",
        directive="Hold target price; trade scope if pushed.",
        rationale=("Client has a firm launch date",),
        sources=("pricing.md",),
    )


def test_parse_advice_json_with_only_a_cue_uses_defaults():
    assert parse_advice('{"cue": "Ask about their deadline."}') == Advice("Ask about their deadline.")


def test_parse_advice_json_fields_have_the_declared_types():
    advice = parse_advice(ADVICE_JSON)
    assert isinstance(advice.bullets, tuple) and isinstance(advice.rationale, tuple)
    assert isinstance(advice.sources, tuple) and isinstance(advice.target, int)


def test_parse_advice_treats_marked_lines_as_bullets_and_the_first_line_as_the_cue():
    text = chr(10).join([
        "Hold the price and trade scope.",
        "- Anchor at the target",
        "* Offer to drop 3D rendering",
        "• Ask what drives the deadline",
    ])
    advice = parse_advice(text)
    assert advice.cue == "Hold the price and trade scope."
    assert advice.bullets == ("Anchor at the target", "Offer to drop 3D rendering",
                              "Ask what drives the deadline")
    assert (advice.target, advice.leverage, advice.directive) == (None, None, None)


def test_parse_advice_plain_sentence_becomes_the_cue():
    advice = parse_advice("Just restate the timeline.")
    assert advice.cue == "Just restate the timeline."
    assert advice.bullets == ()


@pytest.mark.parametrize("text", [
    "",
    "   ",
    chr(10) * 3,
    "{not json at all",
    '{"cue": ',
    "[1, 2, 3]",
    "null",
    "42",
    '"just a string"',
    "{}",
    '{"cue": 5, "bullets": "not a list", "target": "soon", "rationale": {"a": 1}}',
    '{"cue": null, "bullets": [1, null, {"x": 2}], "sources": 7}',
    '{"unexpected": true}',
    "```json" + chr(10) + '{"cue": "fenced"}' + chr(10) + "```",
    chr(0) + chr(7) + "binary-ish" + chr(65533),
    "- " * 500,
    "{" * 3000,
])
def test_parse_advice_never_raises_and_keeps_its_types(text):
    advice = parse_advice(text)
    assert isinstance(advice, Advice)
    assert isinstance(advice.cue, str)
    for field in (advice.bullets, advice.rationale, advice.sources):
        assert isinstance(field, tuple)
        assert all(isinstance(item, str) for item in field)
    assert advice.target is None or isinstance(advice.target, int)
    for field in (advice.leverage, advice.directive):
        assert field is None or isinstance(field, str)


# --- advisors -----------------------------------------------------------------------------

def test_fake_advisor_with_one_advice_returns_it_and_records_calls():
    advice = Advice("Hold the price")
    advisor = FakeAdvisor(advice)
    assert advisor.advise(["client: too expensive"]) is advice
    assert advisor.advise(["client: too expensive", "you: let me explain"]) is advice
    assert len(advisor.calls) == 2
    assert list(advisor.calls[0]) == ["client: too expensive"]
    assert list(advisor.calls[1]) == ["client: too expensive", "you: let me explain"]


def test_fake_advisor_with_several_returns_them_in_order():
    first, second = Advice("first"), Advice("second")
    advisor = FakeAdvisor(iter([first, second]))
    assert advisor.advise(["a"]) is first
    assert advisor.advise(["a", "b"]) is second
    assert len(advisor.calls) == 2


def test_groq_advisor_request_shape_and_parsed_reply():
    client = FakeGroqClient(content=ADVICE_JSON)
    advisor = GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=client)
    transcript = ["client: Could you build it in six weeks?", "you: Yes, for a focused MVP."]
    advice = advisor.advise(transcript)

    assert advice == parse_advice(ADVICE_JSON)
    assert advice.target == 18500 and advice.leverage == "High"
    (request,) = client.chat_calls
    assert request["model"] == LLM_MODEL
    messages = request["messages"]
    assert messages[0]["role"] == "system"
    assert PROMPT in messages[0]["content"]
    assert {message["role"] for message in messages} <= {"system", "user", "assistant"}
    user_text = chr(10).join(m["content"] for m in messages if m["role"] == "user")
    for line in transcript:
        assert line in user_text
    assert client.transcription_calls == []


def test_groq_advisor_never_puts_the_key_in_the_request():
    client = FakeGroqClient(content=ADVICE_JSON)
    GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=client).advise(["client: hello"])
    assert SECRET not in repr(client.chat_calls)


def test_groq_advisor_uses_the_given_model():
    client = FakeGroqClient(content=ADVICE_JSON)
    GroqAdvisor(SECRET, "llama-3.1-8b-instant", PROMPT, client=client).advise(["client: hello"])
    assert client.chat_calls[0]["model"] == "llama-3.1-8b-instant"


def test_groq_advisor_falls_back_to_bullets_for_a_plain_text_reply():
    reply = "Slow down and confirm scope." + chr(10) + "- Restate the deadline"
    advice = GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=FakeGroqClient(content=reply)).advise(
        ["client: hello"])
    assert advice.cue == "Slow down and confirm scope."
    assert advice.bullets == ("Restate the deadline",)


@pytest.mark.parametrize("reply", ["", "{broken", "null"])
def test_groq_advisor_survives_a_useless_reply(reply):
    advice = GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=FakeGroqClient(content=reply)).advise(
        ["client: hello"])
    assert isinstance(advice, Advice)


def test_groq_advisor_with_injected_client_never_imports_groq():
    GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=FakeGroqClient(content=ADVICE_JSON)).advise(["x"])
    assert sys.modules.get("groq") is None


def test_groq_advisor_builds_its_own_client_lazily(monkeypatch):
    client = FakeGroqClient(content=ADVICE_JSON)
    groq = fake_groq_module(client)
    monkeypatch.setitem(sys.modules, "groq", groq)
    advisor = GroqAdvisor(SECRET, LLM_MODEL, PROMPT)
    assert advisor.advise(["client: hello"]).target == 18500
    assert groq.constructed and groq.constructed[0]["api_key"] == SECRET
    assert len(client.chat_calls) == 1


def test_groq_advisor_without_the_package_fails_without_the_key():
    with pytest.raises(Exception) as caught:
        GroqAdvisor(SECRET, LLM_MODEL, PROMPT).advise(["client: hello"])
    assert SECRET not in str(caught.value) and SECRET not in repr(caught.value)


@pytest.mark.parametrize("error", [
    RuntimeError("429 rate limit exceeded, retry in 12s"),
    ConnectionError("connection refused"),
    TimeoutError("request timed out"),
])
def test_groq_advisor_errors_propagate_without_the_key(error, caplog, capsys):
    caplog.set_level(logging.DEBUG)
    advisor = GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=FakeGroqClient(error=error))
    with pytest.raises(Exception) as caught:
        advisor.advise(["client: hello"])
    assert_no_secret(caught.value, caplog, capsys)


def test_groq_advisor_redacts_a_key_echoed_by_the_sdk(caplog, capsys):
    caplog.set_level(logging.DEBUG)
    error = RuntimeError(f"401 invalid api key: Bearer {SECRET}")
    advisor = GroqAdvisor(SECRET, LLM_MODEL, PROMPT, client=FakeGroqClient(error=error))
    with pytest.raises(Exception) as caught:
        advisor.advise(["client: hello"])
    assert "401" in str(caught.value)
    assert_no_secret(caught.value, caplog, capsys)
