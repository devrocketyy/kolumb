#!/bin/bash
# Wysyła nagrania podcastu do Cloudflare R2 (bucket indexlab-podcast, klucz mp3/<plik>), skąd odtwarza je aplikacja.
#   narzedzia/r2-wyslij.sh podcast/mp3/biologia-06-woda.mp3 [...]   (bez argumentów: wszystkie)
# Token API (R2 Edit) dokleja proxy środowiska Claude; lokalnie: CF_TOKEN=... narzedzia/r2-wyslij.sh
KONTO=8db094e01b96b7040db167fb2581a921
pliki=("$@"); [ ${#pliki[@]} -eq 0 ] && pliki=(podcast/mp3/*.mp3)
for f in "${pliki[@]}"; do
  c=$(curl -s -o /dev/null -w "%{http_code}" -X PUT -H "Content-Type: audio/mpeg" ${CF_TOKEN:+-H "Authorization: Bearer $CF_TOKEN"} \
      --data-binary @"$f" "https://api.cloudflare.com/client/v4/accounts/$KONTO/r2/buckets/indexlab-podcast/objects/mp3/$(basename "$f")")
  echo "$c $(basename "$f")"
done
