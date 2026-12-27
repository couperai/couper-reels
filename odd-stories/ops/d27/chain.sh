cd /home/claude/odd/full
while pgrep -f "d27.py go H" >/dev/null; do sleep 2; done
P=../bv/bin/python
$P d27.py go HA HB HC HD HE HF HG HH HI HZ > ../d27/log/h2.log 2>&1
$P d27.py go BA BB BC BD BE BF BG BH BZ > ../d27/log/b.log 2>&1
$P d27.py go $(seq -f "L%02g" 1 38) > ../d27/log/l.log 2>&1
$P d27.py go $(seq -f "L%02g" 1 38) >> ../d27/log/l.log 2>&1
echo CHAINDONE > ../d27/log/chain.done
