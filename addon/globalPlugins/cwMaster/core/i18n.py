"""Translation initialization helper compatible with NVDA and headless tests."""

from __future__ import annotations

import builtins
import inspect
from typing import Callable


def init_translation() -> None:
    """Call ``addonHandler.initTranslation()`` for the caller's module namespace.

    Copies ``_``, ``ngettext``, ``pgettext``, and ``npgettext`` into the caller's
    globals and falls back to identity functions when running outside NVDA (such
    as headless unit tests or scratchpad mode).
    """
    frame = inspect.currentframe()
    try:
        caller_globals = frame.f_back.f_globals if frame and frame.f_back else None

        try:
            import addonHandler

            addonHandler.initTranslation()
            if caller_globals is not None:
                for name in ("_", "ngettext", "pgettext", "npgettext"):
                    if name in globals():
                        caller_globals[name] = globals()[name]
                    elif hasattr(builtins, name):
                        caller_globals[name] = getattr(builtins, name)
        except Exception:
            pass

        if caller_globals is not None:
            caller_globals.setdefault("_", _identity)
            caller_globals.setdefault("ngettext", _ngettext)
            caller_globals.setdefault("pgettext", _pgettext)
            caller_globals.setdefault("npgettext", _npgettext)
    finally:
        del frame


def _identity(message: str) -> str:
    return message


def _ngettext(singular: str, plural: str, count: int) -> str:
    return singular if count == 1 else plural


def _pgettext(_context: str, message: str) -> str:
    return message


def _npgettext(_context: str, singular: str, plural: str, count: int) -> str:
    return singular if count == 1 else plural


def ensure_callable(fn: Callable) -> Callable:
    """Return ``fn`` unchanged (utility helper for typing/tests)."""
    return fn
