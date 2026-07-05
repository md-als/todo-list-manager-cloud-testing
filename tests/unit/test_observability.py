import os
from unittest.mock import MagicMock

from src.observability import setup_observability
from fastapi import FastAPI


def test_setup_observability_disabled():
    """OTEL_ENABLED kapalıyken kurulum yapılmadığını test eder."""
    app = FastAPI()
    os.environ["OTEL_ENABLED"] = "false"
    result = setup_observability(app)
    assert result is False


def test_setup_observability_enabled(monkeypatch):
    """OTEL_ENABLED açıkken kurulum yapıldığını test eder."""
    monkeypatch.setattr(
        "opentelemetry.exporter.otlp.proto.grpc.trace_exporter.OTLPSpanExporter",
        lambda **kwargs: MagicMock(),
    )
    monkeypatch.setattr(
        "opentelemetry.sdk.trace.export.BatchSpanProcessor",
        lambda exporter: MagicMock(),
    )
    monkeypatch.setattr("opentelemetry.trace.set_tracer_provider", MagicMock())
    monkeypatch.setattr(
        "opentelemetry.instrumentation.fastapi.FastAPIInstrumentor.instrument_app",
        MagicMock(),
    )
    app = FastAPI()
    os.environ["OTEL_ENABLED"] = "true"
    result = setup_observability(app)
    assert result is True
