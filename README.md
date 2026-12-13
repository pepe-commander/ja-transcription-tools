# ja-transcription-tools

Utilities for cleaning up Japanese transcripts before delivery.

## clean_transcript.py

Takes a raw transcript (for example a speech-to-text export) and produces a clean reading copy:

- strips timestamps like `[00:12:34]` and `00:12:34` at line starts
- joins lines that were split mid-sentence, keeping paragraph breaks
- normalizes half-width / full-width punctuation mixing
- optionally marks filler words (えーと、あのー) instead of deleting them, because whether fillers stay is the client's call, not the tool's

```bash
python3 clean_transcript.py raw.txt --out clean.txt
python3 clean_transcript.py raw.txt --mark-fillers --out marked.txt
```

Python 3.10+, standard library only.
