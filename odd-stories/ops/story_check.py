import sys,re,statistics as st
t=open(sys.argv[1]).read().replace('...','.');S=[s.strip() for s in re.split(r'(?<=[.?!])\s+',t) if len(s.split())>0];n=[len(s.split()) for s in S];w=sum(n)
b=len(re.findall(r'\b(but|except|until|instead|yet)\b',t,re.I));so=len(re.findall(r'\b(so|because|therefore|that\'s why|which means)\b',t,re.I));an=len(re.findall(r'\b(and then|then)\b',t,re.I));q=sum(s.endswith('?') for s in S);you=len(re.findall(r'\byou(r|\'ve)?\b',t,re.I))
print(f'{w} words, {len(S)} sentences | lengths avg {st.mean(n):.1f} spread {st.pstdev(n):.1f} max {max(n)} (want spread>=3.5, one 12+)')
print(f'turns BUT {b} + SO {so} vs THEN {an} -> one turn per {w/max(1,b+so):.0f} words (short: <=20, long: <=45; THEN must be fewer)')
print(f'questions {q} | you/your {you} | longest run without a turn or question:',end=' ')
r=m=0
for s,k in zip(S,n):
    r=0 if s.endswith('?') or re.search(r"\b(but|so|except|until|because|instead)\b",s,re.I) else r+k;m=max(m,r)
print(m,'words (short: <=25, long: <=60)')
