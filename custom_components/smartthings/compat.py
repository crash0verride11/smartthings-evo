"""Compatibility shims for running upstream SmartThings code on older HA cores.

Upstream HA core targets only its own release. This custom integration supports
older cores too (see ``hacs.json``), so newer core APIs that upstream code uses
are routed through here. On a core that has the API these helpers use it
directly; on an older core they fall back to the equivalent older one.

- HA 2026.12 renamed the ``UNDEFINED`` sentinel to ``Undefined`` and deprecated
  the old name.

Remove a shim once ``hacs.json``'s minimum HA version includes its API.
"""

try:
    from homeassistant.helpers.typing import Undefined
except ImportError:  # HA < 2026.12
    from homeassistant.helpers.typing import UNDEFINED as Undefined

__all__ = ["Undefined"]
