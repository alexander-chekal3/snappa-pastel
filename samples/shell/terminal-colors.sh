#!/usr/bin/env bash
# Print the 16 ANSI colors so you can screenshot the terminal palette.
names=(black red green yellow blue magenta cyan white)

printf '\n  normal   '
for i in {0..7}; do printf '\e[4%dm  %-7s\e[0m ' "$i" "${names[$i]}"; done
printf '\n  bright   '
for i in {0..7}; do printf '\e[10%dm  %-7s\e[0m ' "$i" "${names[$i]}"; done
printf '\n\n  text     '
for i in {1..7}; do printf '\e[3%dm%-9s\e[0m' "$i" "${names[$i]}"; done
printf '\n  bold     '
for i in {1..7}; do printf '\e[1;3%dm%-9s\e[0m' "$i" "${names[$i]}"; done
printf '\n\n'
