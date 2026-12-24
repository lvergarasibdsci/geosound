from pathlib import Path

import geosound


ROOT = Path(__file__).resolve().parents[1]


def test_package_version_is_defined() -> None:
    assert geosound.__version__ == "0.1.0"


def test_core_project_documents_exist() -> None:
    required = (
        "README.md",
        "ARCHITECTURE.md",
        "ROADMAP.md",
        "PERFORMANCE.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "LICENSE",
    )
    assert all((ROOT / name).is_file() for name in required)


def test_package_import_does_not_load_heavy_runtime_dependencies() -> None:
    # Importing the root package must remain cheap; UI/audio/ML are lazy modules.
    import sys

    forbidden = ("PySide6", "pyqtgraph", "sounddevice", "torch", "onnxruntime")
    assert not any(name in sys.modules for name in forbidden)
