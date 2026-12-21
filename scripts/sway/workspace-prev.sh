#!/usr/bin/env bash

current=$(swaymsg -t get_workspaces -r |
  jq -r '.[] | select(.focused) | .num')

if [ "$current" -gt 1 ]; then
  prev=$((current - 1))
else
  exit 0
fi

serpantinum msg "$prev"
