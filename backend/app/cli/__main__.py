import argparse
import getpass
import sys

from app.core.database import SessionLocal
from app.core.errors import AppError
from app.modules.identity.application.bootstrap import bootstrap_admin, recover_admin


def _prompt_password(label: str) -> str:
    first = getpass.getpass(f"{label}: ")
    second = getpass.getpass("Confirm password: ")
    if first != second:
        print("Passwords do not match.", file=sys.stderr)
        raise SystemExit(2)
    return first


def _run_bootstrap(args: argparse.Namespace) -> int:
    password = _prompt_password("Temporary password")
    with SessionLocal() as db:
        try:
            user = bootstrap_admin(
                db,
                username=args.username,
                display_name=args.display_name,
                password=password,
                recovery_secret=args.recovery_secret,
            )
        except AppError as exc:
            print(f"Error: {exc.message}", file=sys.stderr)
            return 1
    print(f"Admin account '{user.username}' created. A password change is required at first login.")
    return 0


def _run_recover(args: argparse.Namespace) -> int:
    password = _prompt_password("New temporary password")
    with SessionLocal() as db:
        try:
            user = recover_admin(
                db,
                username=args.username,
                new_password=password,
                recovery_secret=args.recovery_secret,
            )
        except AppError as exc:
            print(f"Error: {exc.message}", file=sys.stderr)
            return 1
    print(
        f"Admin recovery applied to '{user.username}'. All sessions were revoked and "
        "a password change is required at next login."
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m app.cli",
        description="Niranjan Auto ERP administrative CLI. Never exposed over HTTP.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    bootstrap = subparsers.add_parser(
        "bootstrap-admin", help="Create the first Admin account."
    )
    bootstrap.add_argument("--username", required=True)
    bootstrap.add_argument("--display-name", required=True)
    bootstrap.add_argument("--recovery-secret", default=None)
    bootstrap.set_defaults(func=_run_bootstrap)

    recover = subparsers.add_parser(
        "recover-admin", help="Reset a lost Admin account."
    )
    recover.add_argument("--username", required=True)
    recover.add_argument("--recovery-secret", default=None)
    recover.set_defaults(func=_run_recover)

    args = parser.parse_args(argv)
    if args.recovery_secret is None:
        import os

        args.recovery_secret = os.environ.get("NIRANJAN_RECOVERY_SECRET", "")
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
