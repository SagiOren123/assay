---
repo: tesseract-ocr/tesseract
url: https://github.com/tesseract-ocr/tesseract
clone_path: research/2026-09-30-arch-perf-explore/clones/tesseract
sha: db20f322d03664d1e878e2fbf6e904f5da755594
indexed: codegraph
index_state: complete
wall_clock_min: 15
status: complete
---

# tesseract — arch/perf craft note

## Method

Shallow clone + codegraph. Explored `TessBaseAPI::Recognize` / `GetUTF8Text` / LSTM.

## 1. Boundary

C++ `TessBaseAPI` + C wrappers (`api/capi.cpp`). Typical: Init → SetImage → Recognize → GetUTF8Text / HOCR / TSV.

## 2. Hot path

`Recognize` (`baseapi.cpp:763`): FindLines → PAGE_RES → `recog_all_words` (LSTM/legacy) → optional DetectParagraphs → iterators assemble text (`GetUTF8Text` `:1308` walks RIL_PARA).

## 3. Seams

**Deep:** `ccmain` recognition + `lstm/` network. **Glue:** C API / renderers (HOCR, Alto, LSTMBox). Thresholder/image set before recognize.

## 4. Concurrency

API object is effectively single-threaded per instance; OEM mode chooses LSTM vs legacy. No internal request pool in the API layer explored.

## 5. Structures & algos

Page layout → blocks/lines/words; LSTM network (`lstm.cpp`); ResultIterator hierarchy; blacklist/whitelist before recog.

## 6. Leverage

Traineddata models; OEM_LSTM_ONLY vs legacy; multiple export formats from same PAGE_RES.

## 7. Steal

**Reuse:** Separate “recognize into internal graph” from “serialize format” (Recognize vs Get*Text) — Pass1 C5.  
**Avoid:** Re-running Recognize for every export format; GetUTF8Text will Recognize once if needed, then iterate.

## Gaps / open

LSTM forward kernel / OpenMP usage not opened; leptonica threshold path skimmed.
