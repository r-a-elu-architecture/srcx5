
## 2026-12-07T14:28:10Z: chain re-linked

Two publisher runs wrote at the same time and the merged log held a fork at entries [17, 18]. Every record (id, content, signature) is unchanged and in the same order; only seq, prev and entry_hash were recomputed. The forked file is kept as `forked_20261207T142810Z.jsonl`. A lock now allows one publisher run at a time.

## Line endings of seals 1-12 and their outcome files

These files were hashed and timestamped as written on Windows (CRLF line endings); the repository stores them with LF. To check one, convert LF to CRLF first, then compare its sha256 with the record and verify its .ots stamp. From the next seal on, files are written, hashed and stamped with LF, exactly as stored.
