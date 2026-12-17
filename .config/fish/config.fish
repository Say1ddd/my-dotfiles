# ~/.config/fish/config.fish

# User-specific environment
fish_add_path {
	$HOME/.local/bin
	$HOME/bin
	$HOME/AppImages
#	$HOME/jetbrains-toolbox/bin
}
# Uncomment if you don't like systemctl's auto-paging feature
# set -gx SYSTEMD_PAGER ""

# User-specific aliases
alias reload-sway="swaymsg reload"
alias source-fish="source ~/.config/fish/config.fish"
alias get-tree="swaymsg -t get_tree | jq '.. | objects | select(.app_id != null) | {name, app_id}'"
alias x11-get-tree="swaymsg -t get_tree | jq '.. | objects | select(.window_properties != null) | {name, class: .window_properties.class}'"

# Replace greetings
function fish_greeting
    if status is-interactive; and not set -q TMUX; and set -q SWAYSOCK
        exec tmux new-session
    end
end
