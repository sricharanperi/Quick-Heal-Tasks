#!/bin/bash
# Opens the deck in your browser from a small local web server.
# Double-click this file (or run it in Terminal). Press Ctrl+C to stop.
cd "$(dirname "$0")/../.."
PORT=8766
URL="http://127.0.0.1:$PORT/presentation/seqrite-deck/index.html"
echo "Deck: $URL"
(sleep 1 && open "$URL") &
python3 -m http.server "$PORT" --bind 127.0.0.1
