"""Stable application entry point for Railway, Docker, systemd, and local runs."""

from __future__ import annotations

from bot import main as run_bot


def main() -> None:
    """Start the VordexFX Telegram bot."""
    run_bot()


if __name__ == "__main__":
    main()
