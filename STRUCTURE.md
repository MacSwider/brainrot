# Brainrot Package Structure

This document describes the proper Python library structure used in brainrot.

## Directory Structure

```
brainrot/
├── src/
│   └── brainrot/              # Main package directory
│       ├── __init__.py        # Package initialization and exports
│       ├── _version.py         # Version information
│       ├── core.py             # Core functions (casino, maybe)
│       ├── types.py            # Absurd types (AntiFloat, LazyString, etc.)
│       └── importer.py         # Import utilities
├── examples/
│   └── demo.py                 # Demo script
├── pyproject.toml              # Package metadata and build configuration
├── LICENSE                     # MIT License
├── README.md                   # Package documentation
└── .gitignore                  # Git ignore rules
```

## Package Structure Details

### 1. Source Layout (`src/` layout)
- Uses the modern `src/` layout pattern
- Package code is in `src/brainrot/`
- Benefits:
  - Prevents importing from source directory
  - Ensures installed package is tested, not source
  - Better separation of concerns

### 2. Package Initialization (`__init__.py`)
- Exports all public API through `__all__`
- Imports from submodules
- Defines `__version__` (imported from `_version.py`)
- Clean public API surface

### 3. Module Organization
- **`core.py`**: Core utility functions
- **`types.py`**: Custom types/classes
- **`importer.py`**: Import-related utilities
- Each module has a clear, single responsibility

### 4. Version Management
- Version defined in `_version.py` (single source of truth)
- Also specified in `pyproject.toml` for packaging
- Accessible via `brainrot.__version__`

### 5. Build Configuration (`pyproject.toml`)
- Uses modern PEP 517/518 build system
- Setuptools as build backend
- Proper package discovery with `[tool.setuptools.packages.find]`
- All metadata in one place

## Installation

### Development Installation
```bash
pip install -e .
```

### Regular Installation
```bash
pip install .
```

### From Source
```bash
pip install git+https://github.com/MacSwider/brainrot.git
```

## Public API

All public functions and classes are exported through `__init__.py`:

```python
from brainrot import (
    # Core functions
    casino,
    maybe,
    # Types
    AntiFloat,
    LazyString,
    GhostValue,
    Pointer,
    SchrödingerVar,
    # Import utilities
    preimport,
    EncryptedModuleImporter,
)
```

## Best Practices Followed

✅ **src/ layout** - Modern Python packaging standard  
✅ **__all__ export list** - Explicit public API  
✅ **Single version source** - Version in `_version.py`  
✅ **Proper module organization** - Logical grouping of functionality  
✅ **Type hints** - Type annotations throughout  
✅ **Documentation** - Docstrings for all public APIs  
✅ **Build system** - Modern `pyproject.toml` configuration  
✅ **License file** - MIT License included  
✅ **README** - Comprehensive documentation  

## Package Metadata

- **Name**: brainrot
- **Version**: 0.2.0
- **Python**: >=3.9
- **License**: MIT
- **Build System**: setuptools

This structure follows Python packaging best practices and is ready for distribution on PyPI.

