# ChironAI Open WebUI Extension

Official ChironAI extension that adds Open WebUI service integration and a
ChironAI tab.

## Capabilities

- Adds an Open WebUI extension tab.
- Requests Open WebUI service actions through ChironAI host capabilities.
- Docker execution remains owned by the ChironAI DockerManager CoreModule. This
  extension does not own Docker runtime and must not call Docker directly.

## Install Contract

ChironAI installs this extension from a release artifact or immutable GitHub ref.
The extension must pass manifest validation and ChironAI security scanning before
activation.

## Validation

```bash
python scripts/validate_extension.py
```

