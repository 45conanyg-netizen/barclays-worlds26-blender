# Each end is built into the same cut-out as the omitted lower-bowl sectors.
def endzone():
 floor=-9.205
 def low(j):return loop(24+j*.84,15+j*.84,floor+.37*j)
 group('08C   WEST   /   Player and crew tunnel')
 # View from floor towards -X. Stage entrance is permanently open.
 box('matte',-31.64,0,floor-.119,17.96,6.34,.232)
 box('rubber',-31.46,0,floor+.003,17,4.14,.011)
 for s in (-1,1):
  idx=62 if s>0 else 66
  for j in range(10):
   p,q=low(j)[idx],low(j+1)[idx]
   wall('truss',p,q,floor-.08,max(q[2],floor+.27))
   wall('matte',p,q,min(p[2],floor+.12),-5.59)
   quad('tin',(*xy(p),-5.586),(*xy(q),-5.586),(q[0],s*2.17,-5.586),(p[0],s*2.17,-5.586))
   if j>2:
    bar('tin',(*xy(p),p[2]+.08),(*xy(q),q[2]+.08),.067)
  box('matte',-31.76,s*2.29,-7.45,15.99,.2,3.52)
  box('truss',-24.04,s*3.08,-7.43,.27,1.97,3.65)
  for k in range(7):box('frame',-23.87,s*(2.32+.255*k),-7.46,.13,.104,3.47)
  sign('poster' if s<0 else 'poster2',-23.78,3.25*s,-7.47,1.46,2.84,pi/2,.61)
  box('tin',-23.77,s*2.208,-7.416,.28,.181,3.55)
  box('ice',-23.609,s*2.142,-7.39,.026,.046,3.47)
  for j in range(8):
   x=-24.17-j*1.99
   box('truss',x,s*2.11,-7.475,.174,.16,3.45)
   box('electric',x+.09,s*2.02,-7.475,.055,.025,3.39)
   box('letter',x-.77,s*2.046,floor+.22,1.64,.035,.031)
   if j%2:sign('badge_blg' if s==1 else 'badge_gen',x-.97,s*2.168,-7.61,1.26,.73,0 if s==1 else pi,.65)
  for j in range(5):box('letter',-24.66-j*2.91,1.71*s,floor+.014,2.45,.052,.012)
  # Return the barrier inwards instead of placing a door on the floor LED.
  pt=fencePoint(148 if s>0 else 156,.01,0)
  wall('truss',pt,(-23.83,s*2.12),floor,ZLED) if s<0 else None
  line('Perimeter LED',pt,(-23.83 if s<0 else -22.96,s*2.12),ZLED,.061,.139)
 # Ribbed acoustic cap and perimeter kick rail over the bore
 for j in range(33):
  x=-24.4-j*.246;w=5.51+j*.085
  box('truss',x,0,-5.561,.221,w,.047)
  for s in (-1,1):box('tin',x,w*s*.49,-5.478,.244,.075,.178)
 box('coal',-32.31,0,-5.658,16.26,4.48,.134)
 for j in range(8):
  x=-24.18-j*1.99
  box('truss',x,0,-5.813,.18,4.4,.17)
  for s in (-1,1):box('ice',x+.091,s*1.47,-5.9,.048,1.17,.035)
  if j%2==0:light('Tunnel reflected light',(x,0,-6.01),68,'437bff',1.68)
 box('truss',-23.93,0,-5.524,.73,9.49,.74)
 sign('led',-23.553,0,-5.52,4.28,.62,pi/2,.91)
 box('ice',-23.555,0,-5.918,.041,4.31,.046)
 # Lateral dog-leg at the rear with rail, black curtains and transport cases
 box('rubber',-40.84,0,floor-.041,4.26,12.16,.083)
 box('matte',-42.88,0,-7.415,.16,12.22,3.61)
 box('matte',-40.91,0,-5.594,4.3,12.24,.15)
 for s in (-1,1):
  box('frame',-39.06,s*4.22,-7.416,.146,4.15,3.64)
  box('truss',-40.84,s*6.08,-7.416,4.14,.175,3.6)
  box('steel',-40.84,s*5.92,-7.754,2.16,.056,2.84)
  box('electric',-40.84,s*5.87,-6.144,.82,.064,.19)
  box('pearl',-40.84,s*4.87,-5.74,1.39,.27,.037)
  light('Backstage',(-40.9,s*4.63,-5.88),52,'ffdeaa',1.6)
  for j in range(2):
   y=s*(1.41+.82*j)
   box('frame',-42.055,y,-8.67,1.09,.76,.91)
   for z in (-9.095,-8.41,-8.21):box('steel',-42.055,y,z,1.12,.79,.044)
   for u in (-.365,.365):box('steel',-41.511,y+u,-8.66,.059,.06,.94)
   box('black',-41.461,y,-8.64,.02,.288,.108)
 flush('Stage door    /    4.2 m clear opening + undercroft')
 group('08D   EAST   /   Commentary and broadcast')
 mat('Desk skirt','101323',.87,.01,noise=('24273a',5,.009))
 mat('Soft panel','c1d6ff',.39,.04,1.83)
 mat('Monitor wash','355575',.34,.16,.5)
 deck=-6.92
 a,b=low(0),low(10)
 for i in range(-8,8):
  l,r=xy(a[i]),xy(a[i+1]);u,v=xy(b[i]),xy(b[i+1])
  quad('rubber',(*l,deck),(*r,deck),(*v,deck),(*u,deck))
  wall('Desk skirt',l,r,floor,deck)
  line('tin',l,r,deck-.067,.08,.088)
  wall('matte',u,v,deck,-5.511)
  for j in range(5):
   p=between(l,r,j/5)
   cy('frame',*p,(deck+floor)/2,.029,deck-floor,6)
 for idx in (8,-8):
  for j in range(10):
   p,q=low(j)[idx],low(j+1)[idx]
   wall('truss',p,q,min(deck,p[2]),max(q[2],deck))
   bar('tin',(*xy(p),deck+.97),(*xy(q),deck+.97),.055)
   cy('tin',*xy(p),deck+.485,.038,.97,8)
 # rear pipe-and-drape, clear central passage
 for s in (-1,1):
  for j in range(96):
   y=s*(1.64+.085*j)
   x=29.17+.073*cos(j*.88)
   box('Desk skirt',x,y,deck+1.66,.119,.12,3.32)
  bar('truss',(29.13,1.69*s,deck+3.33),(29.13,9.84*s,deck+3.33),.083)
  for y in (1.68,9.77):cy('tin',29.07,s*y,deck+1.65,.05,3.32)
  if s<0:
   for j in range(6):box('frame',29.53+j*.467,0,deck+.118*(j+1),.494,3.28,.236*(j+1))
  for y in (1.61,8.18):
   for x in (24.63,26.27,27.98):cy('tin',x,s*y,deck+.536,.031,1.07)
   for z in (.54,1.071):box('tin',26.28,s*y,deck+z,3.36,.04,.041)
  for z in (.54,1.071):box('tin',27.98,4.895*s,deck+z,.044,6.57,.045)
  box('coal',25.19,s*4.882,deck+.445,.862,6.44,.89)
  box('truss',25.16,s*4.882,deck+.923,.968,6.5,.074)
  for j in range(99):
   y=s*(1.698+j*.065)
   box('Desk skirt',24.699+.028*cos(j*.91),y,deck+.444,.063,.085,.863)
  # Full-sized rental equipment and small unobtrusive status lights.
  for k in range(2):
   y=s*(2.01+5.72*k)
   box('black',25.8,y,deck+.39,.635,.61,.78)
   for j in range(6):
    box('truss',25.46,y,deck+.092+j*.11,.041,.557,.094)
    for l in range(4):box('letter' if l%3 else 'green',25.43,y+.169-.044*l,deck+.085+j*.11,.02,.019,.014)
  n=4 if s>0 else 3
  for j in range(n):
   y=s*(1.73+6.33*(j+.5)/n)
   x=25.76
   # low-profile seated commentators looking west
   box('seat',x+.145,y,deck+.445,.493,.533,.124)
   box('seat',x+.37,y,deck+.903,.099,.499,.88)
   cy('tin',x+.1,y,deck+.213,.056,.43)
   cy('rubber',x+.1,y,deck+.037,.31,.075)
   cy('black' if j%2 else 'navy',x,y,deck+.862,.234,.73,12,.201)
   cy('frame',x+.02,y,deck+1.218,.117,.153)
   cy('tan' if j%2 else 'rose',x-.06,y,deck+1.343,.122,.279,12,.111)
   cy('black',x-.042,y,deck+1.477,.134,.133,12,.079)
   for t in (-1,1):
    bar('coal',(x,y+.164*t,deck+1.105),(x-.122,y+.26*t,deck+.856),.128)
    bar('coal',(x-.122,y+.26*t,deck+.856),(25.246,y+.154*t,deck+.992),.103)
    box('frame',x-.05,y+.133*t,deck+1.348,.126,.05,.156)
    bar('tin',(x-.049,y+.124*t,deck+1.389),(x-.043,y+.105*t,deck+1.518),.023)
   bar('frame',(x-.082,y+.144,deck+1.342),(x-.233,y+.06,deck+1.27),.018)
   for u in (-.289,.289):
    box('black',24.958,y+u,deck+1.194,.052,.544,.334)
    box('Monitor wash',24.991,y+u,deck+1.194,.012,.514,.306)
    box('steel',24.864,y+u,deck+1.049,.073,.052,.204)
    box('frame',24.867,y+u,deck+.97,.221,.195,.019)
    box('letter',24.922,y+u+.216,deck+1.05,.014,.029,.016)
   box('frame',25.3,y,deck+.984,.156,.399,.036)
   cy('bottle',25.254,y+.48,deck+1.065,.038,.21,10)
   cy('steel',25.254,y+.48,deck+1.18,.028,.043,10)
   # Four practical panels on the left, three on the right.
   z=deck+2.45+(.134 if s<0 else 0)+.025*(j%2)
   cy('tin',26.52,y,(deck+z)/2,.033,z-deck,8)
   box('truss',26.51,y,z,.151,.655,.315)
   box('Soft panel',26.423,y,z,.018,.554,.214)
   box('frame',26.412,y,z+.165,.176,.663,.049)
   light('Desk task light',(25.19,y,deck+1.865),13,'bdd6ff',.59,(25.88,y,deck+1.181))
   light('Program monitor',(25.158,y,deck+1.234),1.9,'5f97ff',.41,(25.792,y,deck+1.32))
 flush('Twin low-light booths    /    4 + 3 practical panels')
endzone()
