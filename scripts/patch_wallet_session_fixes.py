#!/usr/bin/env python3
"""Fix compile issues in wallet_session.cpp after the LAYER 232 wallet patch."""
from pathlib import Path
import sys

OLD_PEER = """\t\t}, [](const MTPDwalletTransactionPeerUnsupported &) {
"""
NEW_PEER = """\t\t}, [&](const MTPDwalletTransactionPeerChannel &data) {
\t\t\tsetCounterparty(data);
\t\t}, [](const MTPDwalletTransactionPeerTelegramGift &) {
\t\t\t// XeroGram: gift transfer has no on-chain counterparty address.
\t\t}, [](const MTPDwalletTransactionPeerUnsupported &) {
"""

OLD_END = "\t\tdone(local != end(_collectibles) ? *local : Gram::NftItem());\n"
NEW_END = "\t\tdone(local != _collectibles.end() ? *local : Gram::NftItem());\n"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: patch_wallet_session_fixes.py <source-root>")
    path = Path(sys.argv[1]) / "Telegram/SourceFiles/wallet/wallet_session.cpp"
    text = path.read_text(encoding="utf-8")
    changed = False
    if "MTPDwalletTransactionPeerChannel" not in text:
        count = text.count(OLD_PEER)
        if count != 1:
            raise SystemExit(f"wallet peer anchor: expected 1, found {count}")
        text = text.replace(OLD_PEER, NEW_PEER, 1)
        changed = True
    if OLD_END in text:
        text = text.replace(OLD_END, NEW_END, 1)
        changed = True
    if changed:
        path.write_text(text, encoding="utf-8", newline="\n")
        print("wallet_session fixes applied")
    else:
        print("wallet_session fixes already applied")


if __name__ == "__main__":
    main()
