#!/bin/bash

#färger
PINK=$'\e[38;5;212m'
echo -e "${PINK}==============================================="
echo "SYSTEMINFO - LINUX"
echo "Datum och tid: $(date '+%Y-%m-%d %H:%M:%S')"
echo "Inloggad användare: $(whoami)"
echo "==============================================="
echo ""
echo "----------Användare med aktivt shell-----------"
grep "sh$" /etc/passwd | cut -d: -f1
echo ""
echo "_________Information om OS & Kernel------------"
uname -a
echo""
echo "-------------------Uptime----------------------"
uptime
echo ""
echo "----------Information om CPU & Minne-----------"
lscpu | grep "Model name" | sed 's/Model name:\s*/CPU: /'
echo "Minne: $(free -h | awk '/Mem:/ {print "RAM: "$3 " använt av totalt "$2}')"
echo ""
echo "--------------Nätverksinformation--------------"
echo "Ip-adress: $(ip -4 -o addr show eth0 | awk '{print $4}' | cut -d/ -f1)"
echo "Mac-adress: $(cat /sys/class/net/eth0/address)"
echo "Standard gateway: $(ip route | grep default | awk '{print $3}')"
echo ""
echo "------------Information om clipboard-----------" #taget från linPEAS
echo "Senast kopierad text: $(xclip -o 2>/dev/null)"
echo ""
echo "--------------Information om VM----------------"
if command -v systemd-detect-virt >/dev/null 2>&1; then #detekterar om man använder VM, från linPEAS
	VIRT=$(systemd-detect-virt)
	if [ "$VIRT" = "none" ]; then
		echo "Du använder inte en virtuell maskin"
	else 
		echo "Virtuell maskin upptäckt:  $VIRT" 
	fi
fi 


