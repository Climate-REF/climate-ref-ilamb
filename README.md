# climate-ref-ilamb

[![PyPI version](https://badge.fury.io/py/climate-ref-ilamb.svg)](https://badge.fury.io/py/climate-ref-ilamb)
[![Documentation Status](https://readthedocs.org/projects/climate-ref/badge/?version=latest)](https://climate-ref.readthedocs.io/en/latest/?badge=latest)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python Version](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)

This package integrates [ILAMB](https://github.com/rubisco-sfa/ilamb3) as a diagnostic provider for the [Climate REF](https://github.com/Climate-REF/climate-ref) (Rapid Evaluation Framework).
Once installed, it is automatically discovered via the `climate-ref.providers` entry point.

## Installation

```bash
pip install climate-ref-ilamb
```

For development:

```bash
git clone https://github.com/Climate-REF/climate-ref-ilamb.git
cd climate-ref-ilamb
uv sync --all-extras
```

## Usage

```bash
# Verify the provider is registered
ref providers list
```

For detailed usage instructions, see [Running Metrics Locally](https://climate-ref.readthedocs.io/en/latest/how-to-guides/running-metrics-locally/).

## Development

```bash
# Run tests
uv run pytest

# Lint
uv run ruff check src/ tests/
uv run ruff format src/ tests/

# Type check
uv run mypy src/
```

## Documentation

- [Climate REF Documentation](https://climate-ref.readthedocs.io/)
- [ILAMB Documentation](https://www.ilamb.org/)

## Contributing

Contributions are welcome! Please see the main project's [Contributing Guide](https://climate-ref.readthedocs.io/en/latest/contributing/) for more information.

## License

Apache-2.0 - see the [LICENSE](LICENSE) file for details.
