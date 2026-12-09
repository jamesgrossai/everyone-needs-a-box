# Finding something from an old session

Claude Code keeps every session as a transcript on this box. This tool
makes them searchable, so "what did we decide about X" takes seconds.

    python3 tools/session_search.py search pricing rule
    python3 tools/session_search.py search --recent --role user refund
    python3 tools/session_search.py sessions --since 2027-01-01
    python3 tools/session_search.py show 5f3c61c5 --grep invoice

It indexes your words, Claude's visible replies and the commands that were
run. The index is `data/session_search/index.db` (gitignored, rebuilt from
the transcripts any time with `refresh --rebuild`). The first build reads
every transcript and can take a few minutes; after that each search updates
it in under a second.

Tell Claude Code to use it: when you ask "when did we..." or "what did I
say about...", it should search here before answering from memory.
