import React from 'react';
import {Composition} from 'remotion';
import {ReelAuto, totalFrames, ReelProps} from './auto/ReelAuto';
import {LongAuto, longFrames, LongProps} from './auto/LongAuto';
import {HireBold, boldFrames, BoldProps} from './auto/HireBold';
import {Toon, toonFrames, ToonProps} from './auto/Toon';
import {Explain, exFrames, ExProps} from './auto/Explain';
import {Desk, DThumb, dFrames} from './auto/Desk';
import {System3D, s3Frames} from './auto/System3D';
import {Kinetic, kFrames, KProps, KThumb} from './auto/Kinetic';

import {Doodle, doodleFrames} from './auto/Doodle';
import {Kathputli, kathFrames} from './auto/Kathputli';

const demo: ReelProps = {accent: '#F26B1D', handle: 'Couper Ai', scenes: [
  {type: 'coins', dur: 75, chap: 'DENTAL CLINIC · USA', tag: 'DENTAL CLINIC · USA', icon: '🦷', big: '$4,800', sub: 'har mahine gayab', cap: 'हर महीने चार हज़ार आठ सौ डॉलर गायब... क्यों?'},
  {type: 'call', dur: 75, chap: 'PROBLEM', name: 'Mrs. Patel', status: 'Missed call ×3', cap: 'मिसेज़ पटेल ने तीन बार फ़ोन किया... किसी ने नहीं उठाया।'},
  {type: 'phone', dur: 90, chap: 'TURN', title: 'Mrs. Patel', msgs: [{from: 'c', t: 'Kal appointment mil sakta hai?'}, {from: 'b', t: 'Ji haan! 11 AM ya 4 PM?'}, {from: 'c', t: '4 PM please'}, {from: 'b', t: 'Booked ✅ Reminder bhej dunga'}], cap: 'पर इस बार जवाब तीन सेकंड में आया।'},
  {type: 'steps', dur: 90, chap: 'HOW', title: 'Kaise?', items: ['Call ya WhatsApp turant uthaya', 'Hindi + English mein baat', 'Slot book, reminder set'], cap: 'कूपर एआई ने कॉल उठाई, हिंदी में बात की, और स्लॉट बुक कर दिया।'},
  {type: 'globe', dur: 75, chap: 'RESULT', from: '🇮🇳 India', to: '🇺🇸 USA', label: '24x7 jawab', cap: 'इंडिया से बैठे-बैठे, अमेरिका के मरीज़ों को।'},
  {type: 'stat', dur: 75, chap: 'RESULT', num: 47, suffix: '', label: 'appointments / month', sub: 'zero missed calls', cap: 'एक महीने में सैंतालीस अपॉइंटमेंट।'},
  {type: 'compare', dur: 75, chap: 'FARAK', left: {t: 'Bina AI', items: ['Missed calls', 'Late reply']}, right: {t: 'Couper Ai', items: ['3 sec reply', '24x7 booking']}, cap: 'फ़र्क़ साफ़ है।'},
  {type: 'cta', dur: 90, chap: 'AAPKI BAARI', kw: 'DENTIST', big: 'Aapke clinic mein bhi?', cap: 'कमेंट करो डेंटिस्ट, पूरा सेटअप डीएम करेंगे।'},
]};

const ldemo: LongProps = {title: 'Demo', scenes: [{...(demo.scenes[0] as any), head: 'Missed calls = lost money', points: ['Point one', 'Point two']}]};

export const RemotionRoot: React.FC = () => (
  <>
  <Composition id="Doodle" component={Doodle as any} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{scenes: []} as any} calculateMetadata={({props}: any) => ({durationInFrames: Math.max(1, doodleFrames(props))})} />
  <Composition id="Kathputli" component={Kathputli as any} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{scenes: []} as any} calculateMetadata={({props}: any) => ({durationInFrames: Math.max(1, kathFrames(props))})} />
  <Composition id="System3D" component={System3D as any} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{scenes: []} as any} calculateMetadata={({props}: any) => ({durationInFrames: s3Frames(props)})} />
  <Composition id="LongAuto" component={LongAuto as any} width={1920} height={1080} fps={30}
    durationInFrames={longFrames(ldemo)} defaultProps={ldemo}
    calculateMetadata={({props}) => ({durationInFrames: longFrames(props as LongProps)})} />
  <Composition id="ReelAuto" component={ReelAuto as any} width={1080} height={1920} fps={30}
    durationInFrames={totalFrames(demo)} defaultProps={demo}
    calculateMetadata={({props}) => ({durationInFrames: totalFrames(props as ReelProps)})} />
  <Composition id="HireBold" component={HireBold as any} width={1080} height={1920} fps={30}
    durationInFrames={boldFrames({scenes: demo.scenes as any})} defaultProps={{scenes: []} as any}
    calculateMetadata={({props}) => ({durationInFrames: Math.max(1, boldFrames(props as BoldProps))})} />
  <Composition id="Toon" component={Toon as any} width={1080} height={1920} fps={30}
    durationInFrames={300} defaultProps={{scenes: []} as any}
    calculateMetadata={({props}) => ({durationInFrames: Math.max(1, toonFrames(props as ToonProps))})} />
  <Composition id="DThumb" component={DThumb as any} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={{l1: "TEXT"} as any} />
  <Composition id="Desk" component={Desk as any} width={1080} height={1920} fps={30} durationInFrames={30} defaultProps={{scenes: []} as any} calculateMetadata={({props}: any) => ({durationInFrames: dFrames(props)})} />
  <Composition id="KThumb" component={KThumb as any} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={{l1: ""} as any} />
  <Composition id="Kinetic" component={Kinetic as any} width={1080} height={1920} fps={30} defaultProps={{scenes: []} as any}
    calculateMetadata={({props}) => ({durationInFrames: Math.max(1, kFrames(props as KProps))})} />
  <Composition id="Explain" component={Explain as any} width={1080} height={1920} fps={30}
    durationInFrames={300} defaultProps={{scenes: []} as any}
    calculateMetadata={({props}) => ({durationInFrames: Math.max(1, exFrames(props as ExProps))})} />
  </>
);
