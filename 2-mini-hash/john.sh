#!/bin/bash

SHADOW_FILE="/etc/shadow"
WORKFILE="/tmp/hash_to_crack.txt"
WORDLIST="/usr/share/wordlists/rockyou.txt"

#tar fram sista raden i etc/shadow
sista_raden=$(tail -n 1 "$SHADOW_FILE")

echo "$sista_raden" > "$WORKFILE"

#kör John med yescrypt mot rockyou 
john --format=crypt --wordlist="$WORDLIST" "$WORKFILE"

#skriver ut användarnamn:lösenord
john --show "$WORKFILE" | cut -d: -f1,2
