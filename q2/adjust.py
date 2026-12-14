from pathlib import Path
p=Path('art.js')
s=p.read_text().replace('sm(t,2.73,3.23)','sm(t,2.53,3.0)').replace('433*drop-zoom*320','377*drop-zoom*277').replace('1444-140*drop','1444-196*drop').replace('520*(1-side)-320*zoom','520*(1-side)-277*zoom').replace('1304-320*zoom','1248-277*zoom').replace('push(0,-490*fade)','push(0,-603*fade)').replace('c.setLineDash([19,23])','alpha(1-sm(t,2.57,2.95));c.setLineDash([19,23])').replace('push(0,-310*away);headline','push(-offset,-310*away,1/scale);c.translate(X*(scale-1),0);headline').replace('1560+372','1560+561').replace('sm(t,3.66,4.11)*.156-sm(t,5.94,6.55)*.156','sm(t,3.66,4.11)*.114-sm(t,5.94,6.55)*.114').replace('1.02,l*.21-.23','1.02,l*.21-.23').replace('790+sy+15','790+sy+49').replace('X+sx,761','X+sx+8,761').replace("text('Lagos  ·  WAT',0,443,47,milk","text('Lagos  ·  WAT',0,443,47,night>.25?milk:ink").replace("let col=tint([29,25,39]","let col=tint([29,25,39]").replace("let f=out(t,7.18,7.95)","let f=out(t,7.18,7.95)").replace("night>.25?milk:ink,560","milk,640")
s=s.replace("text('Lagos  ·  WAT'","box(-196,376,392,99,'#161523bb',52);text('Lagos  ·  WAT'")
s=s.replace("let col=tint([29,25,39],[255,255,245],night)","let col=tint([29,25,39],[255,255,245],sm(night,.41,.5))")
s=s.replace('let p=sm(t,8.06,10.32)','let p=sm(t,8.06,10.32)').replace('let bg=ramp','let bg=ramp')
s=s.replace('push();alpha(shrink);','push();alpha(shrink);').replace('push(-1190*done,0)', 'push(-1190*done,0);alpha(sm(t,12.49,12.8))')
p.write_text(s)
