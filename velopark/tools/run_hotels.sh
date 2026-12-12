#!/bin/bash
cd /home/user/Viaje/velopark
while IFS='|' read id q ci co; do
  [ -f datos/h_$id.json ] && continue
  timeout 180 node tools/gh2.js "$q" "$ci" "$co" datos/h_$id.json >> datos/log_h.txt 2>&1
done <<'L'
E1_canoas|hotels in Canoas Rio Grande do Sul|Fri, Apr 9, 2027|Sun, Apr 11, 2027
E2_canoas|hotels in Canoas Rio Grande do Sul|Fri, Jun 4, 2027|Sun, Jun 6, 2027
E3_canoas|hotels in Canoas Rio Grande do Sul|Fri, Jul 30, 2027|Sun, Aug 1, 2027
E4_canoas|hotels in Canoas Rio Grande do Sul|Fri, Oct 8, 2027|Sun, Oct 10, 2027
E5_canoas|hotels in Canoas Rio Grande do Sul|Fri, Dec 3, 2027|Sun, Dec 5, 2027
E1_nsr|hotels in Nova Santa Rita Rio Grande do Sul|Fri, Apr 9, 2027|Sun, Apr 11, 2027
E5_nsr|hotels in Nova Santa Rita Rio Grande do Sul|Fri, Dec 3, 2027|Sun, Dec 5, 2027
E1_esteio|hotels in Esteio Rio Grande do Sul|Fri, Apr 9, 2027|Sun, Apr 11, 2027
E5_esteio|hotels in Esteio Rio Grande do Sul|Fri, Dec 3, 2027|Sun, Dec 5, 2027
L
