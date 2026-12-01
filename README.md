# Roblox SaveInstance Snapshot

Unofficial source snapshot for static review. Files are stored as plain text and have not been executed. This is not a self-contained runtime: the upstream code still refers to external URLs and a runtime cache. Archiving these files does not establish that executing them is safe.

| Local file | Source |
| --- | --- |
| `loader.luau.txt` | [rbxlx/UniversalSynSaveInstance](https://github.com/rbxlx/UniversalSynSaveInstance/blob/80f427d6dc18c47ace9cc800df82a3712ee403a9/saveinstance.luau) |
| `saveinstance.luau.txt` | [phoriah/UniversalSynSaveInstance](https://codeberg.org/phoriah/UniversalSynSaveInstance/src/branch/main/saveinstance.luau) |
| `deps/StreamBuffer.luau.txt`, `deps/UniversalMethodFinder.luau.txt` | [phoriah/SomeHub](https://codeberg.org/phoriah/SomeHub) |
| `deps/Base64.luau.txt` | [daily3014/rbx-algorithms](https://github.com/daily3014/rbx-algorithms) |
| `deps/llz4.luau.txt` | [RiskoZS/llz4](https://github.com/RiskoZS/llz4) |

See `licenses/` for upstream license texts. From the repository root, verify the archived bytes with `shasum -a 256 -c SHA256SUMS` and `shasum -a 256 -c deps/SHA256SUMS`.
