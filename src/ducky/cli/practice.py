"""Launch and manage the practice server from the command line.

The server existed with no way to start it. ``ducky`` opened a Tkinter TUI, and
the subcommand list in ``cli/main.py`` had no ``serve``, so a student following
the README had no command that produced a page. This adds it, and the supporting
commands to get a usable install going: create a class, issue per-student access
codes, build the content store.

The server binds loopback by default for trusted local practice. A LAN
listener must be explicitly enabled and cannot execute student submissions;
the runner has no hardened isolation boundary.
"""

from __future__ import annotations

import argparse
import socket
import sys
import webbrowser
from pathlib import Path

__all__ = ["add_parser", "run", "default_content_db", "default_state_dir", "local_addresses"]


def default_content_db() -> Path:
    from ..paths import app_dir

    return app_dir() / "content" / "content.db"


def default_state_dir() -> Path:
    from ..paths import app_dir

    return app_dir() / "content"


def local_addresses(port: int) -> list[str]:
    """Every address a student could type, best-effort."""
    found = {"127.0.0.1"}
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None):
            address = info[4][0]
            if not address.startswith("127."):
                found.add(address)
    except OSError:
        pass
    return [f"http://{address}:{port}" for address in sorted(found)]


def _load_store(path: Path, *, required: bool = True):
    from ..contentstore import ContentStore

    if not path.exists():
        if required:
            raise SystemExit(
                f"no content database at {path}\n"
                f"Build one first:\n"
                f"  python tools/build_content.py --db <coding_platform.db> "
                f"--out {path}"
            )
        return None
    return ContentStore(path, read_only=True)


def add_parser(subparsers) -> None:
    """Register ``ducky web`` and its helpers."""
    parser = subparsers.add_parser(
        "web",
        help="serve the practice site on this machine and the local network",
        description=__doc__,
    )
    parser.add_argument(
        "--host", default=None,
        help="interface to bind (default loopback, or 0.0.0.0 with --allow-lan)",
    )
    parser.add_argument("--port", type=int, default=8765, help="port to listen on")
    parser.add_argument(
        "--content", default=None,
        help=f"path to the content database (default {default_content_db()})",
    )
    parser.add_argument(
        "--state", default=None,
        help=f"where to keep drafts and the run log (default {default_state_dir()})",
    )
    parser.add_argument(
        "--classroom", default=None,
        help="classroom database holding access codes (default the app directory). "
             "Must be the same file `ducky access-codes` writes to, or no code "
             "will be accepted.",
    )
    parser.add_argument(
        "--no-browser", action="store_true",
        help="do not open a browser on start",
    )
    parser.add_argument(
        "--allow-lan", action="store_true",
        help="required for non-loopback binding; remote listeners do not run code",
    )

    codes = subparsers.add_parser(
        "access-codes",
        help="issue per-student access codes for a class",
        description=(
            "Per-student codes, not one shared code: the practice server runs "
            "student code on request, so 'who ran this and how much CPU did they "
            "burn' has to be answerable, and one shared code makes both "
            "unanswerable while letting a single machine saturate the grader."
        ),
    )
    codes.add_argument("class_id", help="the class to add students to")
    codes.add_argument("names", nargs="+", help="student names")
    codes.add_argument(
        "--class-name", default=None,
        help="create the class with this name if it does not exist",
    )
    codes.add_argument(
        "--db", default=None, help="classroom database (default the app directory)",
    )


def run(args: argparse.Namespace) -> int:
    if getattr(args, "class_id", None):
        return _issue_codes(args)
    return _serve(args)


# ── serve ───────────────────────────────────────────────────────────


def _serve(args: argparse.Namespace) -> int:
    from ..classroom import ClassroomDB
    from ..routes import build_app
    from ..webapp import serve

    content_path = Path(args.content) if args.content else default_content_db()
    state_dir = Path(args.state) if args.state else default_state_dir()

    store = _load_store(content_path)
    # Must be the same database `ducky access-codes` writes, or every code is
    # rejected and the site looks broken for a reason that is not visible.
    classroom = ClassroomDB(Path(args.classroom) if args.classroom else None)
    app = build_app(content=store, classroom=classroom)
    app.attach_stores(state_dir)

    host = args.host or ("0.0.0.0" if args.allow_lan else "127.0.0.1")
    lan = host not in ("127.0.0.1", "localhost", "::1")
    if lan and not args.allow_lan:
        # Explicit, not a warning nobody reads. Binding 0.0.0.0 means any machine
        # on the network can reach a service that executes code.
        print(
            "Refusing to bind a non-loopback interface without --allow-lan.\n"
            "\n"
            "That makes this reachable by every device on the network, and it\n"
            "makes the problem library available (code execution is disabled).\n"
            "\n"
            "  ducky web --host 0.0.0.0 --allow-lan\n"
            "\n"
            "For just this machine, use --host 127.0.0.1\n"
            "Read docs/SECURITY_MODEL.md first.",
            file=sys.stderr,
        )
        return 2

    try:
        server = serve(app, host=host, port=args.port)
    except OSError as exc:
        print(f"could not bind {host}:{args.port} -- {exc}", file=sys.stderr)
        return 1

    port = server.server_address[1]
    urls = local_addresses(port) if lan else [f"http://127.0.0.1:{port}"]
    print("Simple Python Practice  v0.5.2")
    print(f"  {store.count():,} verified problems")
    print()
    print("  Open:")
    for url in urls:
        print(f"    {url}")
    print()
    print("  An access code is required to save drafts or run trusted local code. Issue with:")
    print("    ducky access-codes <class-id> <name> [<name> ...] --class-name \"<name>\"")
    print()
    if lan:
        print("  Bound to the LAN. Browsing and drafts are available; Run and Submit are disabled.")
    print("  Ctrl-C to stop.")
    try:
        if not args.no_browser:
            webbrowser.open(urls[0])
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopping")
    finally:
        server.shutdown()
        for closer in (store, app.classroom):
            if closer is not None and hasattr(closer, "close"):
                closer.close()
    return 0


# ── access codes ─────────────────────────────────────────────────────


def _issue_codes(args: argparse.Namespace) -> int:
    from ..classroom import ClassroomDB

    db = ClassroomDB(Path(args.db) if args.db else None)
    if db.get_class(args.class_id) is None:
        if not args.class_name:
            print(
                f"no class {args.class_id!r}. Pass --class-name to create it.",
                file=sys.stderr,
            )
            return 2
        created = db.create_class(args.class_id, args.class_name)
        print(f"created class {created['class_id']}  (class code {created['access_code']})")

    for name in args.names:
        record = db.create_student(args.class_id, name)
        print(f"  {name:<20} {record['access_code']}")

    print()
    print("Hand these out individually. A student signs in at / to save drafts.")
    print("Only trusted local practice can run code; codes are still secrets.")
    return 0
