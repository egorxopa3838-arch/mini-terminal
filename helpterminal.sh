#!/data/data/com.termux/files/usr/bin/bash
# helpterminal.sh — help screen and mini terminal launcher

GREEN="\033[92m"
YELLOW="\033[93m"
RESET="\033[0m"

echo -e "${YELLOW}"
echo "=============================="
echo "   HELP: MINI TERMINAL"
echo "=============================="
echo -e "${RESET}"

echo -e "${GREEN}To run the terminal:${RESET}"
echo "  python ter.py"
echo ""
echo -e "${GREEN}Commands inside the terminal:${RESET}"
echo "  help          — command list"
echo "  hello         — greeting"
echo "  ls [path]     — list files in a folder"
echo "  cat <file>    — show a file"
echo "  echo <text>   — print text"
echo "  date          — date and time"
echo "  whoami        — current user"
echo "  calc 2+2*10   — calculator"
echo "  mkdir <name>  — create a folder"
echo "  rm <file>     — delete a file"
echo "  clear         — clear the screen"
echo "  exit          — quit"
echo ""
echo -e "${GREEN}Unknown commands${RESET} go straight to bash,"
echo "so ls, cd, git and so on work too."
echo ""

if [ -f ter.py ]; then
    echo -e "${YELLOW}File ter.py found. Run it now? (y/n)${RESET}"
    read -r answer
    if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
        python ter.py
    fi
else
    echo -e "${YELLOW}ter.py not found in this folder. Put it next to this script.${RESET}"
fi
