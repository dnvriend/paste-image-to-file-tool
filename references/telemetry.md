# OpenTelemetry Observability

The CLI supports OpenTelemetry for distributed tracing, metrics, and logs. Designed for integration with Grafana stack (Alloy, Tempo, Prometheus).

## Installation

```bash
# Install with telemetry support
pip install paste-image-to-file-tool[telemetry]
# or with uv
uv add "paste-image-to-file-tool[telemetry]"
```

## Quick Start

```bash
# Enable telemetry via CLI flag
paste-image-to-file-tool --telemetry

# Or via environment variable
export OTEL_ENABLED=true
paste-image-to-file-tool
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `OTEL_ENABLED` | `false` | Enable telemetry |
| `OTEL_SERVICE_NAME` | `paste-image-to-file-tool` | Service name in traces |
| `OTEL_EXPORTER_TYPE` | `console` | `console` or `otlp` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | `http://localhost:4317` | OTLP endpoint |
| `OTEL_EXPORTER_OTLP_INSECURE` | `true` | Use insecure connection |

## Production Setup (Grafana Alloy)

```bash
export OTEL_ENABLED=true
export OTEL_EXPORTER_TYPE=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://alloy:4317
paste-image-to-file-tool
```

## Development Mode

```bash
# Console output with verbose logging
paste-image-to-file-tool --telemetry -vv
```

## Architecture (SOLID Design)

```
telemetry/
├── config.py      # TelemetryConfig - configuration from env vars (SRP)
├── service.py     # TelemetryService - singleton facade (ISP, DIP)
├── decorators.py  # @traced, trace_span - tracing utilities
└── exporters.py   # Exporter factory - extensible backends (OCP)
```

## Usage Patterns

### @traced Decorator

```python
from paste_image_to_file_tool.telemetry import traced

@traced("process_data")
def process_data(items: list) -> dict:
    return {"count": len(items)}

@traced(attributes={"operation.type": "batch"})
def batch_process():
    pass
```

### trace_span Context Manager

```python
from paste_image_to_file_tool.telemetry import trace_span

with trace_span("database_query", {"db.system": "postgres"}) as span:
    result = db.execute(query)
    if span:
        span.set_attribute("db.rows", len(result))
```

### Custom Metrics

```python
from paste_image_to_file_tool.telemetry import TelemetryService

meter = TelemetryService.get_instance().meter
counter = meter.create_counter("items_processed", description="Items processed")
counter.add(100, {"type": "batch"})

histogram = meter.create_histogram("processing_duration", unit="ms")
histogram.record(150.5, {"operation": "transform"})
```

## Local Observability Stack

For local development with Grafana stack, see [CLAUDE.md](../CLAUDE.md) for docker-compose configuration with:

| Service | Port | Description |
|---------|------|-------------|
| Grafana Alloy | 4317, 4318 | OTLP receiver |
| Tempo | 3200 | Distributed tracing |
| Prometheus | 9090 | Metrics storage |
| Loki | 3100 | Log aggregation |
| Grafana | 3000 | Visualization |
