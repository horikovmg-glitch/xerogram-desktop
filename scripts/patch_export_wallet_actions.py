#!/usr/bin/env python3
"""Teach Telegram Desktop export about new LAYER 232 MessageAction.

The XeroGram wallet patch adds messageActionNoPaidMessagesTokenUsed to the
TL scheme, so td_export's exhaustive MTPMessageAction::match must handle it.
"""
from pathlib import Path
import sys

MARKER = "MTPDmessageActionNoPaidMessagesTokenUsed"
OLD = """\t}, [](const MTPDmessageActionEmpty &data) {});
\treturn result;
}

File &Message::file() {
"""
NEW = """\t}, [](const MTPDmessageActionNoPaidMessagesTokenUsed &) {
\t\t// XeroGram: paid-message token action is not exported.
\t}, [](const MTPDmessageActionEmpty &data) {});
\treturn result;
}

File &Message::file() {
"""


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: patch_export_wallet_actions.py <source-root>")
    path = Path(sys.argv[1]) / "Telegram/SourceFiles/export/data/export_data_types.cpp"
    text = path.read_text(encoding="utf-8")
    if MARKER in text:
        print("export wallet actions already patched")
        return
    count = text.count(OLD)
    if count != 1:
        raise SystemExit(f"expected 1 export anchor, found {count}")
    path.write_text(text.replace(OLD, NEW, 1), encoding="utf-8", newline="\n")
    print("export wallet actions patched")


if __name__ == "__main__":
    main()
