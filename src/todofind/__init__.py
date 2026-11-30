"""todofind: encontra e lista comentários TODO/FIXME/HACK em um projeto."""

from .scanner import Finding, scan_file, scan_path

__all__ = ["Finding", "scan_file", "scan_path"]
__version__ = "0.1.0"
