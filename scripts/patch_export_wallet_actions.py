#!/usr/bin/env python3
"""Teach Telegram Desktop about new LAYER 232 MessageAction.

The XeroGram wallet patch adds messageActionNoPaidMessagesTokenUsed to the
TL scheme, so exhaustive MTPMessageAction::match call sites must handle it:
- export_data_types.cpp: service action is not exported;
- history_item.cpp: show the standard empty/error service text.
"""
from pathlib import Path
import sys

EXPORT_MARKER = "MTPDmessageActionNoPaidMessagesTokenUsed"
EXPORT_OLD = """\t}, [](const MTPDmessageActionEmpty &data) {});
\treturn result;
}

File &Message::file() {
"""
EXPORT_NEW = """\t}, [](const MTPDmessageActionNoPaidMessagesTokenUsed &) {
\t\t// XeroGram: paid-message token action is not exported.
\t}, [](const MTPDmessageActionEmpty &data) {});
\treturn result;
}

File &Message::file() {
"""

HISTORY_OLD = """\t\tprepareGramTransfer,
\t\tprepareTonConnectRequest,
\t\tPrepareErrorText<MTPDmessageActionEmpty>));
"""
HISTORY_NEW = """\t\tprepareGramTransfer,
\t\tprepareTonConnectRequest,
\t\tPrepareErrorText<MTPDmessageActionNoPaidMessagesTokenUsed>,
\t\tPrepareErrorText<MTPDmessageActionEmpty>));
"""


def patch(path: Path, old: str, new: str, marker: str, label: str) -> None:
    text = path.read_text(encoding="utf-8")
    if marker in text:
        print(f"{label} already patched")
        return
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected 1 anchor, found {count}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")
    print(f"{label} patched")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: patch_export_wallet_actions.py <source-root>")
    root = Path(sys.argv[1])
    patch(
        root / "Telegram/SourceFiles/export/data/export_data_types.cpp",
        EXPORT_OLD,
        EXPORT_NEW,
        EXPORT_MARKER,
        "export wallet actions",
    )
    patch(
        root / "Telegram/SourceFiles/history/history_item.cpp",
        HISTORY_OLD,
        HISTORY_NEW,
        HISTORY_NEW.strip(),
        "history wallet actions",
    )


if __name__ == "__main__":
    main()
