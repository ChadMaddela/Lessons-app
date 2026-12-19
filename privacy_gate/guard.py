"""Block every network connection that does not go through privacy_gate.

Installed when Django starts (web, worker, tests). Loopback addresses stay open (the app itself, Ollama on
127.0.0.1). Any other host name lookup or connection is refused, unless privacy_gate opened a window for exactly
that host while it sends one request. A blocked lookup never reaches DNS, so even host names do not leak.
"""

from __future__ import annotations

import ipaddress
import socket
from contextlib import contextmanager
from contextvars import ContextVar

_allowed: ContextVar[tuple[str, frozenset[str]] | None] = ContextVar("privacy_gate_allowed", default=None)
_resolved: ContextVar[frozenset[str]] = ContextVar("privacy_gate_resolved", default=frozenset())
_installed = False
_orig_getaddrinfo = socket.getaddrinfo
_orig_connect = socket.socket.connect
_orig_connect_ex = socket.socket.connect_ex


class NetworkBlocked(OSError):
    """A connection outside privacy_gate. The message names no host or data."""

    def __init__(self) -> None:
        super().__init__("Network access outside privacy_gate was blocked.")


def _loopback(host) -> bool:
    if host in (None, "", "localhost"):
        return True
    try:
        return ipaddress.ip_address(str(host).split("%")[0]).is_loopback
    except ValueError:
        return False


def _getaddrinfo(host, *args, **kwargs):
    if _loopback(host):
        return _orig_getaddrinfo(host, *args, **kwargs)
    window = _allowed.get()
    if window is None or host != window[0]:
        raise NetworkBlocked()
    result = _orig_getaddrinfo(host, *args, **kwargs)
    _resolved.set(_resolved.get() | {r[4][0] for r in result})
    return result


def _check(address) -> None:
    if not isinstance(address, tuple):  # AF_UNIX path: local only
        return
    host = address[0]
    if _loopback(host):
        return
    if _allowed.get() is None or host not in _resolved.get():
        raise NetworkBlocked()


def _connect(self, address):
    _check(address)
    return _orig_connect(self, address)


def _connect_ex(self, address):
    _check(address)
    return _orig_connect_ex(self, address)


def install() -> None:
    global _installed
    if _installed:
        return
    socket.getaddrinfo = _getaddrinfo
    socket.socket.connect = _connect
    socket.socket.connect_ex = _connect_ex
    _installed = True


def installed() -> bool:
    return _installed


@contextmanager
def window(host: str):
    """Allow connections to this one host (and only the addresses it resolves to) inside the block."""
    token_a = _allowed.set((host, frozenset()))
    token_r = _resolved.set(frozenset())
    try:
        yield
    finally:
        _resolved.reset(token_r)
        _allowed.reset(token_a)
