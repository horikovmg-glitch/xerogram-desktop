#!/usr/bin/env python3
"""Normalize line endings of files touched by the desktop wallet patch.

The GitHub Windows checkout and the earlier Python patch scripts leave a mix
of LF and CRLF files. The wallet layer patch is applied with git on Windows
and requires the checked-out CRLF form for all affected files, so normalize
each target to CRLF before applying it.
"""
from pathlib import Path
import sys

FILES = [
    "Telegram/SourceFiles/apiwrap.cpp",
    "Telegram/SourceFiles/boxes/transfer_gift_box.cpp",
    "Telegram/SourceFiles/data/data_histories.cpp",
    "Telegram/SourceFiles/data/data_user.h",
    "Telegram/SourceFiles/history/admin_log/history_admin_log_item.cpp",
    "Telegram/SourceFiles/history/history_item_helpers.cpp",
    "Telegram/SourceFiles/info/profile/info_profile_status_label.cpp",
    "Telegram/SourceFiles/mtproto/scheme/api.tl",
    "Telegram/SourceFiles/settings/settings_credits_graphics.cpp",
    "Telegram/SourceFiles/wallet/wallet_collectible_media.cpp",
    "Telegram/SourceFiles/wallet/wallet_collectibles.cpp",
    "Telegram/SourceFiles/wallet/wallet_content.cpp",
    "Telegram/SourceFiles/wallet/wallet_session.cpp",
    "Telegram/SourceFiles/wallet/wallet_session.h",
]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: normalize_patch_targets.py <source-root>")
    root = Path(sys.argv[1])
    changed = 0
    for rel in FILES:
        path = root / rel
        data = path.read_bytes()
        normalized = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        if normalized != data:
            path.write_bytes(normalized)
            changed += 1
            print("normalized-crlf", rel)
    print("normalized files:", changed)


if __name__ == "__main__":
    main()
