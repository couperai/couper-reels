import sys;sys.path.insert(0,'/home/claude/odd');import tts
S="""This elevator button has been ignoring you since 1990.

So be honest. How many times do you press it? Tell me in the comments, send this to the person who won't stop pushing it, and follow for more odd stories.

[low voice] Your office thermostat... might be fake.

So, is yours real? Go check. Then tell me in the comments, share this with your coldest coworker, and follow for more odd stories."""
print(tts.tts("Say in a dry, suspenseful, slightly amused American storyteller voice with a natural General American accent, at a brisk pace, with a clear pause between paragraphs:\n\n"+S,'/home/claude/odd/reel/new.wav'))
