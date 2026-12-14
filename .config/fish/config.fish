# ~/.config/fish/config.fish

# User-specific environment
fish_add_path $HOME/.local/bin $HOME/bin

# Uncomment if you don't like systemctl's auto-paging feature
# set -gx SYSTEMD_PAGER ""

# User-specific aliases
alias reload-sway="swaymsg reload"

alias get-tree="swaymsg -t get_tree | jq '.. | objects | select(.app_id != null) | {name, app_id}'"

alias x11-get-tree="swaymsg -t get_tree | jq '.. | objects | select(.window_properties != null) | {name, class: .window_properties.class}'"
