"""Block every network connection that does not go through privacy_gate.

Installed when Django starts (web, worker, tests). It is a Python audit hook (sys.addaudithook), so it sees every
socket call at the C level, whatever module makes it: connect, sendto, sendmsg, and each kind of name lookup.
Allowed without a window: a loopback address on Ollama's port (local AI, later phases), or on a port this same
process has bound (the web server wakes itself through such a socket pair). Anything else is
refused, unless privacy_gate opened a window for exactly one host while it sends one request; then only that host
name may be looked up and only the addresses it resolved to may be reached. A refused lookup never reaches DNS, so
host names do not leak. Proxy settings are cleared, so no library can route around this through a local proxy.
Windows asyncio connects through `_overlapped`, which raises no audit event: its proactor's connect and sendto are
wrapped with the same check. Child processes are refused (a child is not guarded); the only launches allowed are
opening an existing folder in Explorer, and the offline OCR program (Tesseract) by its full path, started with an
explicit executable inside program_window() (core.ocr does this). An audit hook cannot be removed once added.
"""

from __future__ import annotations

import ipaddress
import os
import threading
import socket
import sys
import weakref
from contextlib import contextmanager
from contextvars import ContextVar

LOOPBACK_PORTS = frozenset({11434})  # Ollama on 127.0.0.1; nothing else local is reached by the app
PROXY_VARS = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "FTP_PROXY", "NO_PROXY")

_allowed: ContextVar[str | None] = ContextVar("privacy_gate_allowed", default=None)
_program: ContextVar[tuple[str, int] | None] = ContextVar("privacy_gate_program", default=None)  # (exe, thread)
PROGRAMS = {"tesseract.exe"}  # the only programs program_window() will ever allow, by file name
_resolved: ContextVar[frozenset[str]] = ContextVar("privacy_gate_resolved", default=frozenset())
_installed = False
_local_only = False  # set once by lock_local_only(); there is no way to clear it
_orig_getaddrinfo = socket.getaddrinfo
_bound: weakref.WeakSet = weakref.WeakSet()  # sockets this process bound (to find its own loopback ports)


class NetworkBlocked(OSError):
    """A connection outside privacy_gate. The message names no host or data."""

    def __init__(self) -> None:
        super().__init__("Network access outside privacy_gate was blocked.")


def _ip(host) -> ipaddress.IPv4Address | ipaddress.IPv6Address | None:
    try:
        return ipaddress.ip_address(str(host).split("%")[0])
    except ValueError:
        return None


def _loopback_name(host) -> bool:
    if host in (None, "", b"", "localhost", b"localhost"):
        return True
    ip = _ip(host.decode() if isinstance(host, bytes) else host)
    return bool(ip and ip.is_loopback)


def check_lookup(host) -> None:
    """A name lookup: loopback names, or exactly the host of the open window."""
    if _loopback_name(host):
        return
    if _local_only:
        raise NetworkBlocked()
    window = _allowed.get()
    name = host.decode() if isinstance(host, bytes) else host
    if window is None or name != window:
        raise NetworkBlocked()


def check_address(address) -> None:
    """A connection or datagram: Ollama's loopback port, or an address the open window's host resolved to."""
    if not isinstance(address, tuple) or not address:  # AF_UNIX path: local only
        return
    ip = _ip(address[0])
    port = address[1] if len(address) > 1 else None
    if ip is not None and ip.is_loopback:
        if (str(ip) == "127.0.0.1" and port in LOOPBACK_PORTS) or port in _own_ports():
            return  # Ollama, or a socket of this same process (waitress wakes itself through one)
        raise NetworkBlocked()
    if _local_only or _allowed.get() is None or str(address[0]) not in _resolved.get():
        raise NetworkBlocked()


def _own_ports() -> set[int]:
    """Loopback ports this process itself has bound. Another program's port (a proxy) is never among them."""
    ports = set()
    for sock in list(_bound):
        try:
            host, port = sock.getsockname()[:2]
        except OSError:  # closed
            continue
        ip = _ip(host)
        if ip is not None and ip.is_loopback:
            ports.add(port)
    return ports


PROCESS_EVENTS = frozenset({"subprocess.Popen", "os.system", "os.exec", "os.spawn", "os.posix_spawn", "os.fork",
                            "os.forkpty", "_winapi.CreateProcess", "pty.spawn"})


class ProcessBlocked(OSError):
    """A child process: it would run without this guard. The message names no program or data."""

    def __init__(self) -> None:
        super().__init__("Starting another program from the app was blocked.")


def _check_startfile(args: tuple) -> None:
    """os.startfile only opens an existing folder (in Explorer): a URL or a file could open a browser with data."""
    path = args[0] if args else None
    operation = args[1] if len(args) > 1 else None
    extra = args[2] if len(args) > 2 else None
    if operation not in (None, "", "open", "explore") or extra:
        raise ProcessBlocked()
    try:
        is_dir = isinstance(path, (str, os.PathLike)) and os.path.isdir(path) and "://" not in os.fspath(path)
    except (OSError, ValueError, TypeError):
        is_dir = False
    if not is_dir:
        raise ProcessBlocked()


def _check_process(event: str, args: tuple) -> None:
    """Only the program named by program_window(), started with that exact path as its executable."""
    window_ = _program.get()
    if window_ is None or window_[1] != threading.get_ident():  # a context copied out to another thread: no
        raise ProcessBlocked()
    allowed = window_[0]
    if event == "subprocess.Popen":
        executable = args[0] if args else None
    elif event == "_winapi.CreateProcess":
        executable = args[0] if args else None
    else:
        raise ProcessBlocked()
    if not isinstance(executable, str) or os.path.normcase(executable) != os.path.normcase(allowed):
        raise ProcessBlocked()


def _hook(event: str, args: tuple) -> None:
    if event in PROCESS_EVENTS:
        _check_process(event, args)
        return
    if event == "os.startfile":
        _check_startfile(args)
        return
    if not event.startswith("socket."):
        return
    if event == "socket.bind":
        address = args[1]
        # only a port the OS picks fresh (port 0) is surely ours: on Windows a socket can bind a port another
        # program already listens on, and that must not open a way to it
        if isinstance(address, tuple) and len(address) > 1 and address[1] == 0:
            try:
                _bound.add(args[0])
            except TypeError:  # not weak-referenceable: then it is not counted as ours
                pass
    elif event in ("socket.connect", "socket.sendto"):
        check_address(args[1])
    elif event == "socket.sendmsg":
        if len(args) > 1 and args[1] is not None:
            check_address(args[1])
    elif event == "socket.getaddrinfo":
        check_lookup(args[0])
    elif event in ("socket.gethostbyname", "socket.gethostbyname_ex"):
        check_lookup(args[0])
    elif event == "socket.gethostbyaddr":
        check_lookup(args[0])
    elif event == "socket.getnameinfo":
        sockaddr = args[0]
        check_lookup(sockaddr[0] if isinstance(sockaddr, tuple) and sockaddr else None)


def _getaddrinfo(host, *args, **kwargs):
    """Records the addresses the window's host resolves to (the audit hook has already checked the name)."""
    result = _orig_getaddrinfo(host, *args, **kwargs)
    if _allowed.get() is not None and not _loopback_name(host):
        _resolved.set(_resolved.get() | {r[4][0] for r in result})
    return result


def _wrap_proactor() -> None:
    """Windows asyncio (IocpProactor) connects with _overlapped.ConnectEx / WSASendTo / WSAConnect: no audit event."""
    if sys.platform != "win32":
        return
    import _overlapped
    from asyncio import windows_events

    proactor = windows_events.IocpProactor
    orig_connect, orig_sendto, orig_wsaconnect = proactor.connect, proactor.sendto, _overlapped.WSAConnect

    def connect(self, conn, address):
        check_address(address)
        return orig_connect(self, conn, address)

    def sendto(self, conn, buf, flags=0, addr=None):
        if addr is not None:
            check_address(addr)
        return orig_sendto(self, conn, buf, flags, addr)

    def wsaconnect(handle, address):
        check_address(address)
        return orig_wsaconnect(handle, address)

    proactor.connect, proactor.sendto, _overlapped.WSAConnect = connect, sendto, wsaconnect


def install() -> None:
    global _installed
    if _installed:
        return
    for var in PROXY_VARS:
        os.environ.pop(var, None)
        os.environ.pop(var.lower(), None)
    socket.getaddrinfo = _getaddrinfo
    _wrap_proactor()
    sys.addaudithook(_hook)
    _installed = True


def lock_local_only() -> None:
    """From now on this process may reach only Ollama on 127.0.0.1 (and its own sockets): no privacy_gate window,
    no other host. Used by the exam/PDF worker and the web server. It cannot be undone in this process."""
    global _local_only
    install()
    _local_only = True


def local_only() -> bool:
    return _local_only


def installed() -> bool:
    return _installed


def local_program(executable: str) -> bool:
    """True for an absolute path like C:\\...\\tesseract.exe to an existing file on a local fixed drive."""
    if not isinstance(executable, str) or os.path.abspath(executable) != executable:
        return False
    drive, _ = os.path.splitdrive(executable)
    if len(drive) != 2 or drive[1] != ":" or not drive[0].isalpha():  # refuses \\server\share, \\?\, \\.\
        return False
    if os.path.basename(executable).lower() not in PROGRAMS:
        return False
    if sys.platform == "win32":
        import ctypes

        if ctypes.windll.kernel32.GetDriveTypeW(drive + "\\") != 3:  # DRIVE_FIXED
            return False
    return os.path.isfile(executable)


@contextmanager
def program_window(executable: str):
    """Allow starting this one program inside the block, on this thread, and nothing else. It must be a listed
    program (PROGRAMS) given as an absolute path on a local drive letter: no UNC, device or relative paths."""
    if not local_program(executable):
        raise ProcessBlocked()
    path = os.path.abspath(executable)
    token = _program.set((path, threading.get_ident()))
    try:
        yield path
    finally:
        _program.reset(token)


@contextmanager
def window(host: str):
    """Allow connections to this one host (and only the addresses it resolves to) inside the block."""
    if _local_only:
        raise NetworkBlocked()
    token_a = _allowed.set(host)
    token_r = _resolved.set(frozenset())
    try:
        yield
    finally:
        _resolved.reset(token_r)
        _allowed.reset(token_a)
