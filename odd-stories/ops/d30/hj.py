src=open('../d29/hookjudge.py').read();i=src.index("judge('PLANE'");i=src.rfind('\n',0,i);head=src[:i]
# keep everything before the __main__ body
j=head.rfind('if __name__');head=head[:j] if j>0 else head
exec(head.replace('YouTube Shorts','YouTube long videos (first 8 seconds after clicking or autoplay)'))
J='jumbo jet upside down against bright clouds, then a wide-eyed raccoon passenger strapped in upside down with pudding floating past his face'
for r in range(2):
    judge('LONG',[(J,"UPSIDE DOWN","This jumbo jet is upside down. Two hundred seventy-four people are inside. And nothing blew up. The captain just switched off the autopilot."),
 (J,"6 MILE FALL","This jet is about to fall six miles. The autopilot wasn't broken. It was the only thing holding it up."),
 ('close-up of a cockpit: the steering wheel is slowly turning by itself, two raccoon pilots look the other way',"NOBODY NOTICED","The steering wheel in this cockpit is turning by itself. Nobody notices. In four minutes, this plane will fall six miles."),
 (J,"YOUR PUDDING IS ON THE CEILING","You're ten hours into a flight. Your pudding just hit the ceiling. And the ceiling is now the floor."),
 ('a paw presses a glowing AUTOPILOT OFF button, the jet rolls over',"1 CLICK. 6 MILES.","One click. That's all it took to drop a jumbo jet six miles."),
 ('jumbo jet parked on tarmac, ten feet of its tail torn off, raccoon looking up',"IT LANDED LIKE THIS","This plane landed like this. Ten feet of the tail is gone. And every single person walked off alive." )])
