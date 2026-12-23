#!/usr/bin/env python3
"""Normalize line endings of files touched by the desktop wallet patch.

Earlier Python patch scripts write text with CRLF on Windows. The wallet
layer patch is generated with LF, so `git apply` rejects those files even
though their contents match. Normalize the affected files back to LF before
applying the patch.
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
        normalized = data.replace(b"\r\n", b"\n")
        if normalized != data:
            path.write_bytes(normalized)
            changed += 1
            print("normalized", rel, data.count(b"\r\n"))
    print("normalized files:", changed)


if __name__ == "__main__":
    main()
