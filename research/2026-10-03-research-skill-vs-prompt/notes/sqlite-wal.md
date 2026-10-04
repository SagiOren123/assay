# SQLite WAL mode: how it works and its documented limitations vs rollback-journal mode

Sources are all primary (sqlite.org), fetched 2026-10-03. Each claim carries its owning page. Quotes were extracted through a page-summarizing fetch tool, so treat wording as near-verbatim and re-check any quote before reusing it formally.

Repo note: the repo had no commits and no notes/docs/research directory, so no convention existed. This file is at `./research/sqlite-wal.md`.

## 1. How WAL works

- **Inversion of the rollback journal.** The original content stays in the database file and changes are appended to a separate WAL file. A COMMIT is a special commit record appended to the WAL, so a commit can happen without writing to the database file. Readers keep working from the unaltered database meanwhile. (https://sqlite.org/wal.html)
- **WAL file.** It is named `<db>-wal`. It is "a roll-forward journal that records transactions that have been committed but not yet applied to the main database." (https://sqlite.org/walformat.html, https://sqlite.org/tempfiles.html)
  - A commit frame is a frame whose "size of database" field (frame-header bytes 4-7) is non-zero. Frames carry checksums, and two salt values from the WAL header tie frames to the current WAL generation. (https://sqlite.org/walformat.html)
  - The WAL file is created when the first connection opens. It is normally removed when the last connection closes. After an unclean shutdown it remains and is cleaned up or recovered on next open. (https://sqlite.org/tempfiles.html)
  - The last connection to close does a final checkpoint and then deletes the WAL and shm files. Exception: with `SQLITE_FCNTL_PERSIST_WAL` the WAL may be retained. (https://sqlite.org/wal.html)
- **wal-index / `-shm`.** All connections share a wal-index so readers can find the latest copy of a page in the WAL without scanning it. (https://sqlite.org/wal.html)
  - In most implementations it is an `mmap()` of the `-shm` file. The file "contains no persistent content". It has the same lifetime as the WAL, and it is rebuilt from the WAL during recovery. (https://sqlite.org/tempfiles.html)
  - Format: a 136-byte header followed by hash tables of 32,768 bytes each.
  - Header fields include `iVersion` (3007000), `mxFrame` (the number of valid committed frames), `nBackfill` (frames already copied to the database, never greater than mxFrame), and `aFrameCksum`.
  - There are five read-marks, `read-mark[0..4]`. (https://sqlite.org/walformat.html)
- **Readers and end marks.**
  - A reader first records the last valid commit record in the WAL, its "end mark". Each reader has its own end mark, which gives snapshot isolation. It reads a page from the WAL (newest version before its end mark) if present, otherwise from the database file. (https://sqlite.org/wal.html)
  - Format-level mechanism: holding a shared `WAL_READ_LOCK(N)` is "a promise by the connection that it will use the WAL and not the database file for pages modified by the first read-mark[N] entries." `read-mark[0]` is always 0, meaning the reader ignores the WAL entirely and uses the database file. (https://sqlite.org/walformat.html)
- **Locks.** There are eight WAL locks: `WAL_WRITE_LOCK`, `WAL_CKPT_LOCK`, `WAL_RECOVER_LOCK` and `WAL_READ_LOCK(0..4)`. All except `READ_LOCK(0)` are held exclusively while the wal-index is rebuilt during recovery. (https://sqlite.org/walformat.html)
- **Checkpointing.** "Moving the WAL file transactions back into the database is called a checkpoint." It can run concurrently with readers but must stop at pages beyond any active reader's end mark. (https://sqlite.org/wal.html)
  - Automatic checkpoint: it fires on a COMMIT that makes the WAL 1000 pages or larger. `PRAGMA wal_autocheckpoint=N` or `sqlite3_wal_autocheckpoint()` changes the threshold. (https://sqlite.org/wal.html, https://sqlite.org/pragma.html)
  - Modes of `PRAGMA wal_checkpoint` (https://sqlite.org/pragma.html):
    - PASSIVE does as much as it can without waiting on readers or writers. The busy handler is never invoked.
    - FULL blocks until there is no writer and all readers are on the newest snapshot.
    - RESTART is FULL, then it also blocks until all readers have finished with the log.
    - TRUNCATE is RESTART, then it truncates the WAL to zero bytes.
  - A checkpoint does not shrink the WAL. It lets SQLite start overwriting the WAL from the beginning. (https://sqlite.org/wal.html)
  - `journal_size_limit` limits the size of journal and WAL files left on disk after transactions or checkpoints. (https://sqlite.org/pragma.html)
- **Concurrency.** "Writers merely append new content to the end of the WAL file... writers and readers can run at the same time. However, since there is only one WAL file, there can only be one writer at a time." (https://sqlite.org/wal.html)
- **Sync behavior.** The WAL is synced at every commit when `synchronous=FULL`, and that sync is omitted with NORMAL. (https://sqlite.org/wal.html)
  - `synchronous=FULL` is ACID in WAL mode. NORMAL is safe from corruption, but a transaction committed with NORMAL "might roll back following a power loss." (https://sqlite.org/pragma.html)

## 2. Advantages (as documented)

Source for all of these: https://sqlite.org/wal.html
- It is significantly faster in most scenarios.
- Readers do not block writers and a writer does not block readers.
- Disk I/O is more sequential.
- It uses many fewer `fsync()` calls, so it is less exposed to broken-fsync systems.

## 3. Comparison with rollback-journal mode

- **Rollback mode** copies original pages to a journal. It then takes an EXCLUSIVE lock and writes the database. The commit point is deleting the journal, and a super-journal coordinates multi-database commits. (https://sqlite.org/atomiccommit.html)
- **Rollback locking** has SHARED, RESERVED, PENDING and EXCLUSIVE locks. Writing needs EXCLUSIVE, which blocks readers. PENDING stops new readers so a waiting writer is not starved. (https://sqlite.org/lockingv3.html)
- That page says it describes only rollback mode. WAL locking is described separately (see walformat above). (https://sqlite.org/lockingv3.html)
- The atomic-commit page says WAL achieves atomic commit "by a different mechanism". (https://sqlite.org/atomiccommit.html)

## 4. Documented limitations of WAL

All items below are from https://sqlite.org/wal.html unless another source is given.

1. **Same host only, no network filesystems.** "All processes using a database must be on the same host computer; WAL does not work over a network filesystem", because WAL needs shared memory.
   - Corroboration: network filesystems and NFS often have broken locking, and that is a corruption cause. (https://sqlite.org/howtocorrupt.html, section 2.1)
2. **Shared memory / VFS requirement.** The VFS must support "version 2" shared memory: `xShmMap`, `xShmLock`, `xShmBarrier`, `xShmUnmap`.
   - WAL can work without shared memory only if `locking_mode=EXCLUSIVE` is set before the first access. (https://sqlite.org/wal.html, https://sqlite.org/pragma.html)
   - If the locking mode is EXCLUSIVE when entering WAL, it cannot go back to NORMAL until WAL mode is exited. (https://sqlite.org/pragma.html)
   - A connection in exclusive locking mode makes all queries from other connections return SQLITE_BUSY. (https://sqlite.org/wal.html)
3. **Single writer.** Only one writer at a time, because there is one WAL file. Readers are unaffected. (Same as rollback mode in allowing one writer, but WAL does not block readers.)
4. **Read-only databases.** Older versions could not open a read-only WAL database. From 3.22.0 it works if:
   - the `-shm` and `-wal` files exist and are readable, or
   - the directory is writable so they can be created, or
   - the connection is opened with the `immutable` query parameter.

   Older text: "The opening process must have write privileges for '-shm'".
5. **Large transactions.** "WAL works best with smaller transactions." Above about 100 MB, rollback-journal modes will likely be faster. Above a gigabyte, "WAL mode may fail with an I/O or disk-full error."
6. **Checkpoint starvation and file growth.**
   - "If a database has many concurrent overlapping readers and there is always at least one active reader, then no checkpoints will be able to complete and hence the WAL file will grow without bound."
   - A reader with an open transaction prevents the WAL from being reset, because that "might delete content out from under the reader."
   - The doc suggests manual `RESTART` or `TRUNCATE` checkpoints. These are described in https://sqlite.org/pragma.html.
   - Read cost grows with WAL size, since the time to check the WAL is proportional to its size, so regular checkpointing is needed.
   - Checkpointing is extra work that applications must be mindful of, even though it is automatic by default.
7. **Read-heavy workloads.** WAL "might be very slightly slower (perhaps 1% or 2% slower)" than rollback journal for mostly-read, seldom-write applications.
8. **Atomicity across ATTACHed databases.** Transactions touching multiple attached databases are atomic per database, "but are not atomic across all databases as a set." In rollback mode a super-journal gives multi-file atomicity (https://sqlite.org/atomiccommit.html). I did not find a statement on this in the pages I fetched on whether the super-journal covers a mixed-mode set. This is a gap.
9. **Page size.** The page size cannot change after entering WAL mode, whether on an empty database, via VACUUM, or when restoring with the backup API. You must be in a rollback mode to change it. (https://sqlite.org/pragma.html says a new page size takes effect at the next VACUUM "while not in WAL mode".)
10. **Persistence and compatibility.**
    - "Unlike the other journaling modes, PRAGMA journal_mode=WAL is persistent." It survives close and reopen. (https://sqlite.org/wal.html, https://sqlite.org/pragma.html)
    - The file-format version numbers go from 1 to 2, so pre-3.7.0 SQLite reports an error. Leaving WAL mode resets the version numbers to 1.
    - `journal_mode` cannot be changed during a transaction. In-memory databases only support MEMORY or OFF. (https://sqlite.org/pragma.html)
11. **Extra files.** There are quasi-persistent `-wal` and `-shm` files, which "can make SQLite less appealing for use as an application file-format."
    - Corruption hazards: moving, deleting or renaming "hot" `-journal` or `-wal` files after a crash breaks recovery. Copying a database without its journal or WAL, or swapping them between databases, can corrupt it. (https://sqlite.org/howtocorrupt.html, sections 1.3 and 1.4)
    - Safe backup of a live database: `sqlite3_rsync`, `VACUUM INTO`, or the backup API. (https://sqlite.org/howtocorrupt.html, section 1.2)
12. **WAL-reset bug.** A data race in WAL mode is "likely present in all version of SQLite from 3.7.0 (2010-07-21) through 3.51.2 (2026-01-09)" and is fixed in 3.51.3 (2026-03-13). It needs two or more connections writing or checkpointing at the same instant, and is described as unlikely in common use. Date and version strings were reported by the fetch tool. Verify them on the page.

## 5. Gaps and caveats
- The `tempfiles.html` and `howtocorrupt.html` extractions were summaries, not full text. Specific section numbers come from the summary and should be checked.
- I did not independently confirm the exact wording of the `wal.html` "read-only" bullets (the "or" structure above comes from the extraction). Re-check the 3.22.0 conditions on the page.
