cd /home/claude/odd/full; P=../bv/bin/python
while ps aux | grep -q "[d]28.py go K"; do sleep 3; done
$P d28.py go KA KB KC KD KE KF KG KH KI KJ KZ >> ../d28/log/k.log 2>&1
$P d28.py go L01 L02 L03 L05 L06 L07 L08 L09 L10 L11 L12 L13 L14 L15 L16 L17 L18 L19 L22 L23 L24 L25 L26 L27 L28 L29 L30 L31 L32 L33 L34 > ../d28/log/l.log 2>&1
$P d28.py go TA TB TC TD TE TF TG TH TI TZ > ../d28/log/t.log 2>&1
echo DONE > ../d28/log/chain.done
