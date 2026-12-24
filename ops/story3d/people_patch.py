s=open('people.js').read()
s=s.replace("if(typeof fx=='number')mt.color.set(fx);else fx?.(mt)","if(typeof fx=='number')mt.color.set(fx);else if(fx?.plain!==undefined){mt.map=null;mt.color.set(fx.plain);mt.sheen=.3;if(fx.map)mt.map=tex(fx.map)}else if(typeof fx=='function')fx(mt)")
s=s.replace(" done(){",""" // sit on a seat of height h (character space), feet forward f
 sit(h,f=.42,w=.13,lean=0,ft=[0,0]){const hy=this.rest('upperleg01.L').y,ay=this.rest('foot.L').y;this.lift(h+.085-hy,0);if(lean)this.rot('spine05',lean*.4).rot('spine04',lean*.25).rot('spine03',lean*.2).rot('spine02',lean*.15);const z=this.rest('foot.L').z;this.leg('L',w,ay,f+z+ft[0]).foot('L');this.leg('R',-w,ay,f+z+ft[1]).foot('R');return this}
 legs(w=.1,dz=0){const ay=this.rest('foot.L').y,z=this.rest('foot.L').z;this.lift(-.012);this.leg('L',w,ay,z+dz).foot('L');this.leg('R',-w,ay,z-dz).foot('R');return this}
 hold(o,s,off=[0,0,0]){const a=this.pos('finger3-1.'+s),b=this.pos('wrist.'+s);const m=a.clone().lerp(b,.25);o.position.set(m.x+off[0],m.y+off[1],m.z+off[2]);this.g.add(o);return this}
 done(){""")
s=s.replace("this.arm('L',w+.07","this.legs(.1);this.arm('L',w+.07")
open('people.js','w').write(s)
