#!/usr/bin/env bash

current=$(swaymsg -t get_workspaces -r |
  jq -r '.[] | select(.focused) | .num')

if [ "$current" -lt 10 ]; then
  next=$((current + 1))
elif [ "$current" -eq 10 ]; then
  next=11
else
  exit 0
fi

serpantinum msg "$next"
