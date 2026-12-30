import json,re
raw=json.load(open('raw.json'));geo=json.load(open('geo.json'))
def blk(k,n=0): return [b for b in raw if k in b['head']][n]
EMO=re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\u2696]')
CJK=re.compile(r'\s*\(([^()]*[\u3040-\u30ff\u4e00-\u9fff][^()]*)\)')
FOOD=['Fuunji','Omoide','47都','Golden Gai','Aiya','Kagari','Three Hundred','Udon Shin','Higuma','Blue Bottle','Pizzeria','Nonbei','Curry Bondy','Onigiri','Kotokiya','Duck Noodles','Toriton','Hoppy','Onsen + jantar','Engine Ramen','Hakugintei','Takoyaki','Grenier','Tama Sushi','Turret','Kurogin','Cloud Club','Ittenbari','Jantar','Nishiki','Kuromon']
SHOP=['Flea','Akihabara','Ameya','Lojas','Takeshita','Miyashita','Parco','Kappabashi','Shinsaibashi','Compras','Tsukiji Outer','Omotesando']
MUS=['Museu','Museum','Kusama','Art Center','DESIGN','ADMT','ggg','Villa']
def stop(t,n,w='',a='',p='',h='',sug=0,chk=0,st='',k=''):
    j=''
    m=CJK.search(n)
    if m: j=m.group(1); n=n[:m.start()]+n[m.end():]
    if not k:
        k='food' if any(x in n for x in FOOD) else 'shop' if any(x in n for x in SHOP) else 'museum' if any(x in n for x in MUS) else 'see'
    n=re.sub(r'\s+',' ',EMO.sub('',n)).strip()
    p=EMO.sub('',p).strip()
    if p.upper().startswith('GRÁTIS') : p='Grátis'+p[6:]
    if p in('—',''): p=''
    if h=='—': h=''
    return dict(t=t.replace('~',''),n=n,j=j,w=EMO.sub('',w).strip(),a='' if a=='—' else a,p=p,h=h,sug=int(bool(sug)),chk=int(bool(chk)),st=st,k=k)
def stops(k,n=0): return [stop(**{x:s[x] for x in s}) for s in blk(k,n)['stops']]
def leg(to,l='',s='',k='',t='',c=''):
    f=lambda x:'' if x.strip() in('—','-') else EMO.sub('',x).strip()
    to,l,s,k,t,c=map(f,(to,l,s,k,t,c))
    c=c.replace('grátis a pé','').replace('(incluído)','incluído')
    if c=='grátis':c=''
    if c=='passe':c='Free Pass'
    if not l: l='A pé'
    if l=='A pé' and not k: k,t=t,''
    return dict(to=to,l=l,s=s,k=k,t=t,c=c)
def legs(k,n=0): return [leg(**x) for x in blk(k,n)['legs']]
def mp(k,n=0): return blk(k,n)['map'][0]
def M(*p): return 'https://www.google.com/maps/dir/'+'/'.join(x.replace(' ','+') for x in p)
def find(L,x): return next(s for s in L if x in s['n'])
D=[]
def day(d,wd,city,title,scene,st,lg,m,tips,sub=''):
    for s in st:
        if s['n'].startswith('SHIBUYA'): s['n']='Shibuya Sky ao pôr do sol'
    D.append(dict(d=d,wd=wd,c=city,title=title,sub=sub,sc=scene,stops=st,legs=lg,map=m,tips=tips))
W=lambda x:['warn',x]; T=lambda x:['tip',x]
AX='Shinjuku Washington Hotel Annex'
# Dias 06 e 07: saída do Brasil e escala em Doha (horários locais de cada aeroporto)
day('06','qua','viagem','Porto Alegre → São Paulo','plane',[
 stop('18:00','Chegar ao Salgado Filho','Com as malas de mão já prontas: cada um leva 1 mala de até 12 kg (55 × 35 × 25 cm) e 1 item pessoal de até 10 kg (45 × 35 × 20 cm). Não há mala despachada na tarifa.','Aeroporto Internacional Salgado Filho, Porto Alegre',k='trip'),
 stop('19:50','Voo LA 4526 para Guarulhos','LATAM. Chega às 21:40.','Salgado Filho → Guarulhos','','1h50',st='ok',k='trip'),
 stop('21:40','Conexão em Guarulhos','O voo nacional chega no Terminal 2 e o da Qatar sai do Terminal 3. Sigam as placas de conexão internacional e passem pela Polícia Federal (saída do país). Há tempo de sobra: o próximo voo sai às 02:10.','Aeroporto de Guarulhos',chk=1,k='trip')],
 [],M('Porto Alegre International Airport','Guarulhos International Airport Terminal 3'),
 [T('Façam o check-in dos voos da Qatar no site ou app da Qatar Airways, que é quem opera de Guarulhos a Tóquio.'),T('Passaportes, os dois QR codes do Visit Japan Web e o comprovante dos hotéis no celular e impressos.')])
D[-1]['tz']='America/Sao_Paulo'
day('07','qui','viagem','Guarulhos → Doha','plane',[
 stop('02:10','Voo LA 5262 para Doha','Operado pela Qatar Airways. São cerca de 14h30 de voo. Chega às 21:40, hora de Doha (15:40 em Brasília).','Guarulhos, Terminal 3 → Doha','','~14h30',st='ok',k='trip'),
 stop('21:40','Escala em Doha','4h35 no aeroporto Hamad. Sigam as placas de “Transfer”: não precisa passar pela imigração do Catar. Corram para a sala Al Maha antes das 22h, quando a entrada pode ser barrada.','Aeroporto Internacional Hamad, Doha',k='trip')],
 [],M('Hamad International Airport'),
 [T('No voo para Doha, tentem dormir na primeira metade: chegam à noite em Doha e o próximo voo também é noturno.'),T('Horários no fuso de cada lugar: Doha está 6h à frente de Brasília e Tóquio, 6h à frente de Doha.')])
D[-1]['tz']='America/Sao_Paulo'
D08=[
 stop('08:15','Decolagem de Doha','Voo LA 6034, operado pela Qatar. Sai às 02:15, hora de Doha (8:15 em Tóquio). São cerca de 9h40 de voo.','Doha → Narita','','~9h40',st='ok',k='trip'),
 stop('17:55','Pouso em Narita','Voo LA 6034, operado pela Qatar. Imigração, malas e alfândega levam cerca de 1 hora. Tenham os dois QR codes do Visit Japan Web salvos como print.','Aeroporto de Narita','','',k='trip'),
 stop('19:00','Ir ao hotel: Keisei + JR ou Limousine','Decidam aqui, depois da alfândega. Com disposição e sem chuva, o Keisei + JR poupa cerca de R$ 150 para os dois. Cansados, ou com chuva, o Limousine deixa na porta do hotel. O passo a passo de cada um está logo abaixo.','Terminal 2 (confiram o terminal no bilhete)','','',k='trip',st='dec'),
 stop('21:30','Shinjuku Washington Hotel Annex','Check-in da primeira base: 7 noites.','3-2-9 Nishi-Shinjuku, Shinjuku-ku',k='hotel',st='ok'),
 stop('22:15','Ichiran — Shinjuku Chūō Higashiguchi','Primeiro jantar: o ramen de tonkotsu (caldo de osso de porco) servido em cabines individuais. Pede-se na máquina de tíquetes e marca-se no papel o ponto do macarrão, a força do caldo e o picante. Fiquem acordados até umas 23h para acertar o fuso.','Peace Bldg. B1F, 3-34-11 Shinjuku, Shinjuku-ku — 2 min da estação Shinjuku-sanchōme e perto da saída Leste-Central da JR Shinjuku','','Aberto até de madrugada (24h segundo o Gurunavi) · confiram no site',chk=1,k='food')]
D08[-1]['j']='一蘭 新宿中央東口店'
# Opções para decidir no dia: [ícone, nome, preço por pessoa, resumo, passos, horários [título, linhas], avisos, link, texto do botão]
# Horários de dia útil, conferidos em 30/12/2026 (Yahoo! 路線情報, NAVITIME e site da Airport Limousine para 08/01)
D08[2]['op']=[
 ['train-front','Keisei comum + JR','¥1.305 · R$ 43','Cerca de 2h até o hotel · 1 troca · sem reserva',[
  'No Terminal 2, desçam à estação no subsolo seguindo as placas de trem (Railways, 鉄道).',
  'Procurem “Keisei Main Line” (京成本線). Não entrem pela JR nem pela área do Skyliner e do Access Express, que custam mais.',
  'Passem o Suica na catraca. Cada um usa o seu, com pelo menos ¥1.500.',
  'Peguem o “Limited Express” (特急) para Keisei Ueno (京成上野). Não há lugar marcado; fiquem com as malas.',
  'Desçam em Nippori (日暮里), cerca de 1h15 depois.',
  'Subam ao andar de baldeação e passem o Suica na catraca de troca para a JR.',
  'Na plataforma 11, peguem a JR Yamanote sentido Ikebukuro e Shinjuku.',
  'Desçam em Shinjuku (新宿), uns 22 min depois, e saiam pela Saída Sul (South Exit, 南口).',
  'Caminhem uns 10 min até o hotel.'],
  ['Saídas do Terminal 2',[['19:31','hotel ~21:35'],['19:52','hotel ~21:55'],['20:13','hotel ~22:15'],['20:31','hotel ~22:35']]],
  'O das 19:13 vai para Nishi-Magome e não passa em Nippori: esperem o das 19:31. Depois das 20:31, vejam a rota no Google Maps.',
  'https://www.google.com/maps/dir/?api=1&travelmode=transit&origin=Narita+Airport+Terminal+2&destination=Shinjuku+Washington+Hotel+Annex','Abrir no Google Maps'],
 ['bus','Limousine Bus','¥3.600 · R$ 119','Cerca de 1h45 · sem troca · para na porta do hotel',[
  'Vejam se há vaga pelo botão abaixo ou no balcão da Airport Limousine, no saguão de desembarque.',
  'Escolham o destino “Shinjuku Washington Hotel” e um dos horários da lista: nem todo ônibus de Shinjuku para lá.',
  'Paguem os dois bilhetes. Pelo site, o QR code no celular já serve para embarcar.',
  'Vão à parada 16 do Terminal 2 uns 10 min antes. No Terminal 1 é a 11; no Terminal 3, a 8.',
  'Entreguem as malas ao funcionário e guardem a etiqueta.',
  'Desçam no anúncio “Shinjuku Washington Hotel”.'],
  ['Saídas do Terminal 2',[['19:20','hotel 21:10'],['19:50','hotel 21:35'],['20:20','hotel 22:05'],['20:35','hotel 22:30 · último']]],
  'Os das 19:05, 19:35 e 20:05 não param no hotel. Comprado pelo site, o horário pode ser trocado até 5 min antes da partida.',
  'https://webservice.limousinebus.co.jp/web/en/ReservationTop.aspx?AirportLine=1&Direction=1','Ver vagas e reservar']]
day('08','sex','toquio','Chegada em Tóquio','plane',D08,
 [leg('Hotel','Keisei + JR ou Limousine Bus','Narita → Shinjuku Washington Hotel','','~2h','¥1.305 · R$ 43 ou ¥3.600 · R$ 119'),leg('Ichiran','A pé','','20 min, atravessando para o lado leste da estação'),leg('Hotel','A pé','','20 min')],
 M('Narita International Airport',AX,'Ichiran Shinjuku Central East Entrance',AX),
 [T('Durmam no voo Doha → Narita: ele cobre exatamente a noite do corpo de vocês.'),T('Saquem de ¥30.000 a ¥50.000 (R$ 990 a 1.650) num caixa do 7-Eleven ou dos Correios.'),W('O último Limousine que para no hotel sai do Terminal 2 às 20:35. Se o voo atrasar muito, o N’EX vai até a Estação de Shinjuku (¥3.330 · R$ 110). O último sai por volta das 21:44: confiram se vai até Shinjuku.')])
s=stops('09/01'); k=find(s,'Kusama'); k.update(st='ok',p='',h='Slot 16h–17h30, entrada até 16h30'); find(s,'47都').update(n='Izakaya dos saquês das 47 províncias',j='夢酒 新宿本店')
find(s,'Mirante')['w']='Torre do governo de Tóquio, projeto de Kenzō Tange. Vista de 360° que, em dia claro de janeiro, alcança o Monte Fuji. Gratuito e perto do hotel.'
find(s,'Kabukicho')['p']='Grátis'
day('09','sáb','toquio','Gōtoku-ji, Kusama e Shinjuku','shinjuku',s,legs('09/01'),mp('09/01'),[W('O ingresso do Kusama não tem reembolso nem troca. Se o dia atrasar, cortem o mirante.'),T('A Odakyu é uma ferrovia privada, com catraca própria no lado sul de Shinjuku. O Suica funciona.'),T('Para fechar a noite: New York Bar, 52º andar do Park Hyatt. Couvert de cerca de ¥2.700 (R$ 89).')])
s=stops('10/01'); i=s.index(find(s,'Lojas de Ginza'))
s.insert(i+1,stop('19:00','Pâtisserie TEN&','Sobremesa depois do soba, na galeria embaixo dos trilhos entre Yurakuchō e Shimbashi. Para comer no local, até 19h30; para levar, até 20h. Confiram o horário perto da data.','Hibiya OKUROJI H01, 1-7-1 Uchisaiwaichō, Chiyoda-ku','','Para levar 12h–16h e 17h30–20h · no local 17h30–19h30',chk=1,k='food'))
s[i+1]['j']='パティスリーテンアンド 日比谷OKUROJI'
lg=legs('10/01'); k=next(n for n,x in enumerate(lg) if x['to'].startswith('Ginza'))
lg[k]['to']='Ginza (Kagari Soba e lojas)'
lg[k+1:k+1]=[leg('Pâtisserie TEN&','','','10 min, sentido Shimbashi'),leg('Three Hundred Bar','','','10 min, de volta a Ginza')]
day('10','dom','toquio','Ueno, Akihabara e Ginza','ginza',s,lg,M(AX,'National Museum of Western Art Tokyo','Ameya-Yokocho','Akihabara Station','Imperial Palace East Gardens','Mitsubishi Ichigokan Museum','Ginza Six','Hibiya OKUROJI','Three Hundred Bar Ginza',AX),[W('Os jardins do Palácio fecham às 16h no inverno. Para conseguir entrar, encurtem Ueno e Akihabara e cheguem até 15h30.'),T('A coleção permanente do Museu de Arte Ocidental é grátis hoje: 2º domingo do mês.'),T('Outra opção de jantar: Kaiten Sushi Ginza Onodera, ¥3.000–5.000 (R$ 99–165).')])
s=stops('11/01'); c=next(x for x in s if 'gatos' in x['n']); s.remove(c)
sk=next(x for x in s if 'SHIBUYA' in x['n']); sk.update(t='13:50',st='ok',p='',h='Entrada 14:00–14:19 · aberto até 22h30, sem limite de tempo lá dentro')
sk['w']=sk['w'].rstrip('. ')+'. Fiquem até umas 17h15: o pôr do sol é perto das 16h50 e logo depois a cidade acende. A entrada é pelo 14º andar do Shibuya Scramble Square, e o bar do 46º andar serve para um café na espera.'
s.remove(find(s,'Hikarie'))
T11={'Takeshita':'12:00','Higuma':'12:30','Omotesando':'12:40','Blue Bottle':'13:00',"Mag's":'17:25','Miyashita':'17:55','Parco':'18:25'}
for k,v in T11.items(): find(s,k)['t']=v
find(s,'Meiji')['t']='07:30'; find(s,'Meiji')['w']=find(s,'Meiji')['w'].rstrip('. ')+'. Às 7h30 o santuário está quase vazio e com a luz baixa da manhã.'
U=find(s,'Udon Shin'); U['t']='11:00'
i=s.index(U)
s[i:i]=[stop('09:00','Senha do Udon Shin','A senha é grátis e sai na porta a partir das 9h. Cada uma marca a hora de voltar para comer: quem chega cedo pega a primeira rodada, às 11h. Guardem o papel.','2-20-16 Yoyogi, Shibuya-ku (Soma Building 1F)',k='trip'),
 stop('09:15','Shinjuku Gyoen','Jardim imperial com três estilos: japonês, inglês e francês. Em janeiro tem as ameixeiras começando a florir e a estufa tropical, boa para esquentar. Abre normalmente nesta segunda porque é feriado.','Portão Shinjuku, 11 Naitomachi, Shinjuku-ku','¥500 · R$ 17','9h–16h30 · fecha às segundas, exceto feriados',chk=1)]
s[i+1]['j']='新宿御苑'
find(s,"Mag's")['w']+=' Agora já de noite, com o cruzamento iluminado.'
find(s,'Blue Bottle')['w']=find(s,'Blue Bottle')['w'].rstrip('. ')+'. Fica a 5 min a pé da estação Omote-sandō, de onde sai o metrô para o Shibuya Sky.'
s.insert(s.index(find(s,'Parco'))+1,stop('19:00','Café de gatos (opcional)','Cat Café MOCHA ou Nyafe Melange, ambos em Shibuya. Só se sobrar tempo antes da pizzaria.','Shibuya','~¥1.500/h · R$ 50','',chk=1,k='food'))
O11=['Meiji','Senha do Udon','Gyoen','Udon Shin','Takeshita','Higuma','Omotesando','Blue Bottle','SHIBUYA',"Mag's",'Miyashita','Parco','gatos','Michele','Nonbei']
s=[next(x for x in s if (x['n']==k if k=='Udon Shin' else k in x['n']) or (k=='SHIBUYA' and 'Shibuya Sky' in x['n'])) for k in O11]
lg=legs('11/01'); lg.insert(1,leg('Udon Shin','','Saída norte do Meiji Jingu, lado de Yoyogi','a pé pelo parque')); lg.insert(2,leg('Takeshita','JR Yamanote','Yoyogi → Harajuku','2 min','8 min','¥150 · R$ 5'))
for x in lg:
    x['to']=x['to'].replace(' · Shi-no-Cafe','').replace('Takeshita · Omotesando','Omotesando')
day('11','seg','toquio','Meiji Jingu, Harajuku e Shibuya','shibuya',s,lg,M(AX,'Meiji Jingu','Udon Shin Yoyogi','Takeshita Street','Omotesando','Blue Bottle Coffee Aoyama','Shibuya Sky',"MAG's PARK Shibuya",'Miyashita Park','Shibuya PARCO',"L'Antica Pizzeria da Michele Ebisu",'Nonbei Yokocho',AX),[W('Levem os passaportes originais. O Shibuya Sky confere na entrada, e o QR code sozinho não basta.'),T('Entrada no Shibuya Sky às 14h; fiquem até depois do pôr do sol, às 16h50. Levem casaco: são 3 horas no terraço aberto, com vento a 229 m. Com chuva ou vento forte, o deck fecha.'),T('Saiam do hotel às 7h05. É feriado (Seijin no Hi). Dia de muita caminhada: uns 90 min somados.')],'Feriado')
day('12','ter','toquio','Tokyo DisneySea','sea',[
 stop('07:50','Saída do hotel','O parque abre às 9h. A baldeação em Hatchōbori evita a caminhada longa da Tokyo Station.',k='trip'),
 stop('09:00','Tokyo DisneySea','Sete “portos” com tema marítimo: Veneza, vila mediterrânea, Nova York dos anos 1910 e um vulcão. Não existe em nenhum outro lugar.','1-13 Maihama, Urayasu, Chiba','','9h–21h',chk=1,st='ok')],
 legs('12/01')[:-1]+[leg('Hotel','Mesmo caminho de volta','Tokyo DisneySea → Maihama → Shinjuku','8 min','~50 min','¥700 · R$ 23')],mp('12/01'),[T('O fura-fila (Disney Premier Access) só se compra no app, no próprio dia: ¥1.500–2.500 (R$ 50–83) por atração.'),T('Jantem no parque: a volta leva uns 50 min.')])
s=stops('13/01'); g=s[0]; g.update(n='Museu Ghibli',st='ok',p='',h='Entrada às 11h, sem hora de saída')
s[2].update(n='À tarde: Tokyo Fuji ou Printing Museum',st='dec',k='museum',w='Tokyo Fuji (Hachiōji): 30 mil obras, de Rubens a Monet, ¥1.300, fecha às 17h. Printing Museum (Bunkyō): tipografia e design gráfico, com oficina e prensa de 1835, ¥400, entrada até 17h30.',a='Hachiōji: 492-1 Yanomachi · Bunkyō: 1-3-3 Suido',p='¥1.300 · R$ 43 ou ¥400 · R$ 13',h='Os dois fecham segunda')
lg=legs('13/01'); lg[3]['to']='Tokyo Fuji Art Museum (opção 1)'; lg[4]['to']='Hotel, saindo de Hachiōji'
lg.insert(4,leg('Printing Museum (opção 2)','JR Chūō + caminhada','Kichijōji → Iidabashi','13 min','~45 min'))
lg.insert(5,leg('Curry Bondy','Toei Shinjuku','Shinjuku → Jimbōchō','1 min','10 min','¥180 · R$ 6')); lg[6].update(to='Hotel',l='Toei Shinjuku',s='Jimbōchō → Shinjuku',k='8 min',t='15 min',c='¥180 · R$ 6')
lg.insert(5,leg('Shinjuku, vindo de Hachiōji','JR Chūō Rapid','Hachiōji → Shinjuku','','48 min','¥570 · R$ 19'))
day('13','qua','toquio','Museu Ghibli e Jimbōchō','forest',s,lg,mp('13/01'),[W('Levem o passaporte do Matheus e a My Page impressa. O Wi-Fi falha em algumas entradas. Os dois entram juntos.'),T('Saíram de Mitaka até 14h15? Dá para ir a Hachiōji. Depois das 14h30, com chuva ou cansaço, vão ao Printing Museum.'),T('Não se pode fotografar dentro do Museu Ghibli.')],'Tarde a decidir no dia')
s=stops('14/01'); s=[x for x in s]; find(s,'Terraço').update(n='Terraço do centro cultural, à noite')
find(s,'Kotokiya').update(w='Confiram endereço e horário antes de ir.')
lg=legs('14/01'); [x.update(l='Toei Asakusa + Toei Ōedo',s='Asakusa → Kuramae → Ryōgoku') for x in lg if 'Hokusai' in x['to']]
day('14','qui','toquio','Asakusa, Kappabashi e Skytree','asakusa',s,lg,mp('14/01'),[T('A iluminação do Skytree acende perto do pôr do sol, às 16h50. É a hora da foto na Jukken Bridge.'),T('A volta a pé pelo Sumida River Walk leva 20 min. Aberto das 7h às 22h.'),W('Último trem de Asakusa por volta de 00h15. Deixem a mala grande pronta: o Takkyūbin sai amanhã cedo.')])
s=stops('15/01'); s[0].update(w='Deixem as mochilas no armário da estação e façam o check-in à noite: poupa 50 min de luz.',k='trip')
s=[stop('10:15','Check-out com as malas','Saem com as 2 malas e as 2 mochilas: a bagagem vai junto até Kyoto.','Recepção do Annex',k='hotel'),stop('10:55','Ônibus 1117 para Kawaguchiko','Do Busta Shinjuku, a uns 10 min a pé do hotel. Chega 12:40.','Busta Shinjuku, 4º andar','¥2.200 · R$ 73','1h45',st='buy',k='trip')]+s
for x in s:
    if x['n'] in('Fujikyu Railway até Shimoyoshida','Trem de volta + shuttle ao hotel'): x['k']='trip'
    if x['n'].startswith('pôr'): x.update(n='Pôr do sol na Honchō-dōri',k='see')
lg=legs('15/01'); lg[0].update(l='Ônibus expresso',t='1h45',s='Busta Shinjuku → Kawaguchiko (河口湖駅)')
day('15','sex','fuji','Kawaguchiko e Pagode Chureito','fuji',s,lg,mp('15/01'),[W('Confirmem o shuttle do hotel nos dois sentidos. O da manhã do dia 16 é o mais importante.'),T('As malas ficam no armário da estação de Kawaguchiko até a noite. Na mochila: remédios, carregadores e um térmico.'),T('O pagode fica no alto de 398 degraus.')])
day('16','sáb','hakone','Lago Kawaguchi e ida a Hakone','lake',[
 stop('08:30','Lago Kawaguchi e Oishi Park','A margem norte tem a vista clássica do Fuji refletido na água. Opcional, se o céu abrir.','Oishi Park, Fujikawaguchiko','Grátis · ônibus ¥200 · R$ 7','24h'),
 stop('11:00','Check-out e shuttle','Shuttle do hotel até a estação Kawaguchiko, às 11:15.','The Gran Resort Princess',k='hotel'),
 stop('11:30','Ônibus Fujikyu para Gotemba','Chega às 13:00.','Estação Kawaguchiko','¥1.810 · R$ 60','70–90 min',st='dia',k='trip'),
 stop('13:00','Almoço em Gotemba','Atravessem a estação: o ônibus chega pela saída Fujisan (富士山口) e o próximo sai pela Hakone Otome (箱根乙女口).','Estação Gotemba',k='food'),
 stop('13:50','Ônibus Odakyu para Sengokukōgen','Desçam em 仙石高原, uma parada depois de Sengoku. Não aceita dinheiro, só Suica ou cartão por aproximação.','Gotemba, saída Hakone Otome, ponto 3','~¥800 a 1.080 · R$ 26 a 36','~30 min',st='dia',k='trip'),
 stop('14:20','Compras para o jantar','Sengokuhara tem pouca coisa aberta à noite. O quarto tem cozinha e churrasqueira.','Sengokuhara',k='shop'),
 stop('15:00','Rakuten STAY Hakone','Check-in por tablet, das 15h às 22h. Sem recepção e sem guarda-volumes. Onsen natural dentro do quarto.','Sengokuhara, Hakone',k='hotel',st='ok'),
 stop('16:00','Campo de susuki','O campo de capim dourado fica a 3 min a pé do hotel.','Sengokuhara','Grátis','')],
 legs('16/01 (manhã)')+legs('16/01 (tarde)')[1:],M('The Gran Resort Princess Fujikawaguchiko','Kawaguchiko Station','Gotemba Station','Sengokukogen Bus Stop Hakone','Rakuten STAY Hakone Susukigahara'),
 [W('São poucos ônibus por dia de Gotemba a Hakone. Se perderem o das 13:50, o próximo é 15:20.'),W('Salvem o código de acesso do Rakuten STAY offline antes de sair de Kawaguchiko.'),T('Com tempo aberto, dá para ficar mais no lago: Fujikyu 13:00, depois Odakyu 15:20.')])
lg=legs('17/01'); lg[-1].update(l='Ônibus substituto do teleférico + ônibus',s='Ōwakudani → Tōgendai → 仙石高原')
day('17','dom','hakone','Circuito de Hakone','torii',[
 stop('09:00','Ônibus até Tōgendai','6 minutos do hotel até o lago.','仙石高原','Free Pass','',k='trip'),
 stop('09:30','Barco pirata no Lago Ashi','Réplica de galeão que cruza o lago de cratera até Moto-Hakone em 30 min.','Tōgendai','Free Pass','30 min'),
 stop('10:15','Santuário de Hakone','Do ano 757, na floresta, com o torii vermelho plantado dentro do lago.','Moto-Hakone','Grátis','24h'),
 stop('11:30','Amazake Chaya','Casa de chá de 400 anos, telhado de sapé, na antiga estrada Tōkaidō. Peçam amazake e mochi grelhado.','O ônibus para na porta','¥400 · R$ 13','7h–17h30',sug=1,k='food'),
 stop('13:00','Hakone Open-Air Museum','120 esculturas ao ar livre, pavilhão Picasso e escalda-pés de água termal.','Chōkoku-no-Mori','¥2.000 · R$ 66','9h–17h, todos os dias',chk=1,k='museum'),
 stop('15:30','Sōunzan e Ōwakudani','Funicular, teleférico e vale vulcânico. Provem os ovos de casca preta.','Ōwakudani','Free Pass · ovos ¥500 · R$ 17','Fecha 17h',chk=1),
 stop('17:00','Volta ao hotel','Ônibus substituto até Tōgendai e ônibus até 仙石高原.','','Free Pass','',chk=1,k='trip'),
 stop('18:30','Jantar no quarto e onsen','Churrasqueira no terraço e onsen privativo.','Rakuten STAY',k='food')],lg,mp('17/01'),
 [W('O teleférico entre Ōwakudani e Tōgendai estará em manutenção de 12/01 a 26/02. Há ônibus substituto a cada 15 min, aceito com o Free Pass. De Sōunzan a Ōwakudani funciona.'),T('Confiram na véspera: vento forte para o barco e gás vulcânico fecha Ōwakudani.')])
P=stops('18/01')[0]; P.update(w='Museu enterrado na floresta, com Monet, Renoir, Picasso e Van Gogh, e trilha de esculturas na mata.')
day('18','seg','kyoto','Pola Museum e Shinkansen para Kyoto','gion',[P,
 stop('11:00','Buscar as malas e check-out','Sem recepção não há guarda-volumes: as malas e as mochilas ficam no quarto enquanto vocês vão ao museu.','Rakuten STAY',k='hotel',chk=1),
 stop('12:00','Ônibus direto a Odawara','Cerca de 1 hora de descida.','Sengokuhara','Free Pass','~1h',k='trip'),
 stop('14:00','Shinkansen Hikari para Kyoto','Assentos D e E. O Fuji aparece de 10 a 20 min depois de Odawara, na janela E.','Estação Odawara','¥12.100 · R$ 399','~2h',st='buy',chk=1,k='trip'),
 stop('16:45','Royal Park Canvas Kyoto Nijo','Check-in a partir das 15h.','Nishinokyo Shokushi-chō 22-7',k='hotel',st='ok'),
 stop('18:30','Gion e Hanamikoji','Casas de madeira, lanternas e casas de chá. Ao anoitecer é quando se vê alguma maiko a caminho de um compromisso.','Gion, Higashiyama-ku','Grátis','')],
 legs('18/01 —')+legs('18/01 (noite)'),M('Rakuten STAY Hakone Susukigahara','Pola Museum of Art','Odawara Station','Kyoto Station','The Royal Park Canvas Kyoto Nijo','Gion Hanamikoji','The Royal Park Canvas Kyoto Nijo'),
 [W('O Hikari para em Odawara só a cada 2 horas, e o Nozomi não para. Planejem o dia em volta do trem.'),W('Várias vielas de Gion proíbem fotos, com multa de ¥10.000 (R$ 330).')])
s=stops('19/01'); s[3].update(n='Yoshikien',w='Jardim vizinho ao Isuien, que fecha às terças.',p='¥250 · R$ 8',h='Aberto na terça',chk=1)
day('19','ter','kyoto','Bate-volta a Nara','nara',s,[x|{'to':x['to'].replace('Isuien','Yoshikien')} for x in legs('19/01')],mp('19/01'),[T('Em Nara tudo é a pé, de 10 a 20 min entre as paradas.'),T('Sobrou manhã ou tarde? O Castelo Nijō fica a 10 min do hotel: ¥1.300 (R$ 43), 8h45–16h.')])
day('20','qua','kyoto','Arashiyama e Miyama, a aldeia de sapé','miyama',[
 stop('07:00','Bosque de bambu de Arashiyama','Na primeira luz o bosque está quase vazio: depois das 9h vira fila de gente. O caminho segue até o santuário Nonomiya, de portal de madeira escura.','Sagano, Ukyō-ku','Grátis','24h'),
 stop('07:45','Ponte Togetsukyō','A ponte sobre o rio Katsura com as montanhas atrás, a vista clássica de Arashiyama. O jardim do Tenryū-ji só abre às 8h30 (¥500 · R$ 17): fica para outra vez.','Arashiyama, Ukyō-ku','Grátis','24h'),
 stop('08:40','Trem para Hiyoshi','Peguem em Saga-Arashiyama o trem da JR San-in que sai de Nijō às 8h30: ele passa por aqui uns 10 min depois e segue sem baldeação até Hiyoshi.','Estação Saga-Arashiyama','¥1.490 · R$ 49','1h40 no total',chk=1,k='trip'),
 stop('10:30','Kayabuki-no-Sato','Aldeia de 50 casas com telhado de sapé de até 200 anos, ainda habitadas. Em janeiro costuma ter neve.','Kitamura, Miyama-chō, Nantan','Grátis','~9h–17h',chk=1),
 stop('12:30','Kayabuki Folk Museum','Uma das casas, aberta como museu.','Kitamura','¥300 · R$ 10','',chk=1,k='museum'),
 stop('15:00','Volta a Kyoto','Confiram o último ônibus Nantan logo na chegada.','','¥1.490 · R$ 49','1h50',chk=1,k='trip')],legs('20/01'),M('The Royal Park Canvas Kyoto Nijo','Arashiyama Bamboo Grove','Togetsukyo Bridge','Saga-Arashiyama Station','Miyama Kayabuki no Sato','The Royal Park Canvas Kyoto Nijo'),
 [W('O ônibus Nantan tem poucas saídas e pode ser cancelado com neve. Confirmem na véspera.'),T('Saiam do hotel às 6h40. O sol nasce perto das 7h.'),T('Plano B, se o ônibus para Miyama não sair: fiquem em Arashiyama (Tenryū-ji, ¥500 · R$ 17) e à tarde vão ao Kinkaku-ji (¥500 · R$ 17).')])
s=stops('21/01'); find(s,'Engine').update(n='Kyoto Engine Ramen',j='京都炎神',w='Ramen perto do cruzamento Shijō-Kawaramachi.',a='580-2 Nakano-chō, Nakagyō-ku — 3 min a pé da estação Kawaramachi (Hankyu)',h='12h–22h · fecha terça e quarta (confiram)')
day('21','qui','kyoto','Fushimi Inari, Oyamazaki e Kiyomizu','inari',s,legs('21/01'),M('The Royal Park Canvas Kyoto Nijo','Fushimi Inari Taisha','Asahi Group Oyamazaki Villa Museum of Art','Nishiki Market','Sanjusangendo','Kiyomizu-dera','The Royal Park Canvas Kyoto Nijo'),[T('Cheguem ao Fushimi Inari às 7h. Depois das 9h, lota.'),T('O ônibus 206 serve Kiyomizu, Gion e Sanjūsangen-dō: ¥230 (R$ 8), pago ao descer.'),W('O dia tem cinco deslocamentos. Se pesar, cortem Oyamazaki.')])
s=[stop('11:00','Check-out e trem para Osaka','JR San-in até Kyoto e Special Rapid até Osaka.','Royal Park Canvas','¥770 · R$ 25','~45 min',k='trip'),stop('12:15','Malas no APA Namba Ekihigashi','O check-in é depois. Peçam o quarto Standard Twin de 15 m².','4-29 Sennichimae, Chūō-ku',k='hotel',st='ok')]+stops('22/01')
day('22','sex','osaka','Chegada em Osaka e Dōtonbori','neon',s,legs('22/01') and [leg('Osaka','JR San-in + JR Special Rapid','Nijō → Kyoto → Osaka','','45 min','¥770 · R$ 25')]+legs('22/01'),M('The Royal Park Canvas Kyoto Nijo','Osaka Station','APA Hotel Namba Ekihigashi','Hakugintei Honmachi','Shinsaibashi Parco','Kuromon Ichiba Market','Dotonbori','APA Hotel Namba Ekihigashi'),[W('O Hakugintei fecha às 15h e só abre de segunda a sexta. Cheguem até 14h.'),T('A noite inteira é a pé, e termina na porta do hotel.')])
s=stops('23/01'); C=find(s,'Castelo'); N=find(s,'Nakanoshima')
C.update(t='15:15',h='Torre 9h–17h, última entrada 16h30 · parque aberto',chk=1)
C['w']=C['w'].rstrip('. ')+'. Cheguem até 15h15 para ver a torre com calma: o museu ocupa 8 andares, contem 1h a 1h30, e depois deem a volta pelas muralhas.'
N.update(t='17:15'); N['w']=N['w'].rstrip('. ')+'. Fica para o fim da tarde, já na volta: do castelo até aqui é caminho, e a estação Kitahama leva direto ao hotel.'
s.remove(N); s.insert(s.index(C)+1,N)
lg=legs('23/01'); lg=[x for x in lg if x['to']!='(na volta)']; lg[-1]['s']='Tanimachi 4-chōme → Tanimachi 9-chōme → Nippombashi'
day('23','sáb','osaka','Katsuō-ji, Minoh e Castelo','daruma',s,lg,M('APA Hotel Namba Ekihigashi','Katsuoji Temple','Minoh Falls','Grenier Kitahama Osaka','Osaka Castle','Nakanoshima Park','APA Hotel Namba Ekihigashi'),[W('A torre do castelo fecha às 17h e a última entrada é às 16h30. Saiam da Grenier até 14h45.'),W('O ônibus 29 para Katsuō-ji passa a cada 1 ou 2 horas. Táxi de Senri-Chūō: cerca de ¥4.000 (R$ 132).')])
day('24','dom','osaka','Universal Studios Japan','park',[
 stop('08:00','Saída do hotel','A fila da catraca toma uns 20 min num domingo.',k='trip'),
 stop('09:00','Wizarding World of Harry Potter','Forbidden Journey e Flight of the Hippogriff não estão no Express Pass. Façam primeiro.','2-1-33 Sakurajima, Konohana-ku','','Parque ~9h–21h',st='ok',chk=1),
 stop('11:00','Jurassic Park, Minions e Hollywood Dream','O Flying Dinosaur está no Express Pass: confiram a janela no voucher.','','','',st='ok',chk=1),
 stop('13:30','Almoço','Comam antes das 15h. Depois não há intervalo.',k='food'),
 stop('15:25','Portão da Super Nintendo World','Entrada na área das 15:30 às 16:30.','','','',st='ok'),
 stop('15:30','Mario Kart: Koopa’s Challenge','Vão direto, sem parar para fotos.','','','15:30–16:00',st='ok'),
 stop('16:00','Mine Cart Madness','Direto da saída do Mario Kart.','','','16:00–16:30',st='ok'),
 stop('16:30','Yoshi’s Adventure e lojas','Se puderem ficar na área: pôr do sol por volta de 17h15 e tudo aceso depois.','','','',chk=1)],legs('24/01'),mp('24/01'),
 [W('As janelas do Express Pass são coladas, de 30 min cada. Estejam no portão às 15h25.'),T('Registrem os ingressos no app do USJ antes de sair do Brasil.')])
day('25','seg','osaka','Dia livre: Himeji, Kobe ou Osaka','himeji',[
 stop('A','Himeji','O castelo mais bem preservado do Japão, original do século XVII, a 15 min a pé da estação. Combina com o jardim Kōko-en.','1h de trem de Osaka','¥1.000 · R$ 33','9h–16h',sug=1,st='dec'),
 stop('B','Kobe','Casas ocidentais de Kitano, teleférico de Nunobiki e Kobe beef.','20 min de trem de Osaka','Trem ¥420 · R$ 14','',sug=1,st='dec'),
 stop('C','Osaka devagar','Abeno Harukas (¥2.000), Shitennō-ji (¥300), aquário Kaiyukan (¥2.700) e o bairro retrô Shinsekai.','Osaka','Conforme a escolha','',sug=1,st='dec')],
 [x|{'to':x['to'].replace('Castelo de Himeji','Himeji')} for x in legs('25/01')]+[leg('Kobe','JR Special Rapid','Osaka → Sannomiya','','20 min','¥420 · R$ 14')],M('APA Hotel Namba Ekihigashi','Himeji Castle','Koko-en Garden','APA Hotel Namba Ekihigashi'),[T('Segunda-feira é bem mais vazia que domingo em Himeji e Kobe.'),T('Não fazer nada também vale. O dia anterior é exaustivo e o seguinte tem trem.')],'Escolham no dia')
s=stops('26/01 (tarde'); s[0].update(k='hotel',st='ok',n='Park Hotel Tokyo',w='Ligado à estação Shiodome por passagem interna. A vista do lobby, no 25º andar, pega a Torre de Tóquio.')
s=[stop('10:00','Umeda Sky Building','Dois arranha-céus ligados por um mirante em anel no 39º andar.','1-1-88 Ōyodonaka, Kita-ku','¥2.000 · R$ 66','9h30–22h30',sug=1),stop('11:30','Grand Front Osaka','Últimas compras e almoço, colado na estação.','Umeda',k='shop',sug=1),stop('13:30','Shinkansen para Tóquio','Nozomi, 2h30. Assentos D e E: o Fuji fica na janela E.','Estação Shin-Osaka','¥14.720 · R$ 486','2h30',st='buy',chk=1,k='trip')]+s
lg=legs('26/01 (manhã')+legs('26/01 (tarde'); lg[-1].update(l='A pé',s='',k='15 min',t='',c='')
day('26','ter','toquio','Umeda, Shinkansen e Ginza','tower',s,lg,M('APA Hotel Namba Ekihigashi','Umeda Sky Building','Shin-Osaka Station','Tokyo Station','Park Hotel Tokyo Shiodome','Ad Museum Tokyo Caretta Shiodome','Ginza Graphic Gallery','Tsukiji Tama Sushi Honten','Park Hotel Tokyo Shiodome'),[W('O ADMT fecha às 18h. Se chegarem depois das 17h15, pulem para o ggg.'),T('As lojas de Ginza fecham às 20h.')])
s=stops('27/01')
s[-1].update(w='Voltem a Shiodome e jantem por perto, sem malas. O hotel tem restaurantes no 25º andar, com vista.',k='food')
lg=legs('27/01')[:-2]+[leg('Hotel','Toei Ōedo','Daimon → Shiodome','5 min','10 min','¥180 · R$ 6')]
day('27','qua','toquio','Tsukiji, Roppongi e Torre de Tóquio','tower',s,lg,mp('27/01').replace('Haneda+Airport+Terminal+3','Park+Hotel+Tokyo+Shiodome'),[W('O Kurogin não aceita cartão de crédito. Levem dinheiro.'),T('Quatro museus é muito. O prédio do National Art Center é grátis: dá para ver só a arquitetura.'),T('O ingresso do Suntory dá ¥100 de desconto no 21_21. Façam as malas hoje à noite.')],'Último dia inteiro')
day('28','qui','toquio','Voo de volta','plane',[
 stop('05:40','Acordar e check-out','Deixem as malas prontas na véspera.','Park Hotel Tokyo',k='hotel'),
 stop('06:10','Ōedo até Daimon','Pela passagem interna do hotel até a estação Shiodome. Uma parada.','Estação Shiodome','','2 min',k='trip'),
 stop('06:20','Toei Asakusa até Haneda','Desçam no Terminal 3.','Estação Daimon','¥540 · R$ 18','~22 min',chk=1,k='trip'),
 stop('07:00','Check-in no Terminal 3','LA7491, operado pela Japan Airlines.','Haneda Terminal 3',k='trip'),
 stop('09:50','Decolagem para Londres','Conexão de 5h em Heathrow, sem sair do aeroporto. Porto Alegre dia 29, 08:30.','',k='trip')],
 [leg('Haneda T3','Toei Ōedo + Toei Asakusa','Shiodome → Daimon → Haneda Terminal 3','por dentro do prédio','~24 min','¥540 · R$ 18')],mp('28/01'),[T('Confiram na véspera o horário do primeiro trem.'),T('Plano B: táxi até Haneda, ¥6.000–8.000 (R$ 198–264), uns 25 min.'),W('A conexão apertada é Guarulhos: 1h45 para pegar as malas, passar na alfândega e redespachar.')])
f=lambda x:round((x-32)*5/9)
def wx(c,rows): return {d:dict(h=f(h),l=f(l),i=i,t=t) for d,h,l,i,t in rows}
WX={'toquio':wx('',[('08',47,37,'cloud','Nublado'),('09',54,39,'cloud-sun','Sol e nuvens'),('10',54,39,'cloud-sun','Mais sol que nuvens'),('11',53,40,'cloud-drizzle','Nublado, garoa isolada'),('12',54,39,'cloud','Muitas nuvens'),('13',54,40,'cloud-rain','Chuva fraca à tarde'),('14',53,39,'cloud-sun','Parcialmente ensolarado'),('26',46,32,'cloud-sun','Sol, depois nuvens'),('27',45,35,'cloud','Nublado'),('28',46,35,'cloud-sun','Parcialmente ensolarado')]),
'kyoto':wx('',[('18',43,29,'cloud','Nublado'),('19',44,31,'cloud','Bastante nublado'),('20',46,33,'cloud-snow','Neve e chuva de manhã'),('21',43,30,'cloud-sun','Sol e algumas nuvens')]),
'osaka':wx('',[('22',48,35,'cloud-rain','Nublado, chuva à tarde'),('23',53,41,'cloud-rain','Nublado, chuva à tarde'),('24',52,41,'cloud','Muitas nuvens'),('25',51,35,'cloud','Nublado')])}
days={}
for c in WX: days.update(WX[c])
U={'toquio':'https://www.accuweather.com/en/jp/hiro/1508872/january-weather/1508872?year=2027','kyoto':'https://www.accuweather.com/en/jp/hotoku/2334447/january-weather/2334447?year=2027','osaka':'https://www.accuweather.com/en/jp/osaka-shi/3-225007_1_al/january-weather/3-225007_1_al?year=2027','fuji':'https://www.accuweather.com/en/jp/fujikawaguchiko-machi/2334040/january-weather/2334040','hakone':'https://www.accuweather.com/en/jp/hakone-machi/218562/january-weather/218562'}
CK=[
['s2','buy','29/12','Shinkansen Odawara → Kyoto, 18/01','Smart EX, Hikari, assentos D e E.','R$ 798'],
['s3','buy','29/12','Shinkansen Shin-Osaka → Tóquio, 26/01','As vendas abrem 25/12 às 22h. Assentos D e E.','~R$ 972'],
['s4','buy','30/12','Ônibus Shinjuku → Kawaguchiko, 15/01','Nº 1117, 10:55 → 12:40, em highway-buses.jp.','R$ 145'],
['s8','buy','31/12','Hakone Free Pass, 2 dias','App EMot. Usem em 17 e 18/01.','R$ 330'],
['s9','buy','31/12','Carregar o Suica','¥5.000 na Apple Wallet. Cada um precisa do seu já na chegada, com pelo menos ¥1.500, para o Keisei + JR.','R$ 165'],
['s10','buy','31/12','eSIM da Monique','Saily Japão, 20 GB. Confiram se o celular aceita eSIM.','R$ 128'],
['s11','buy','31/12','Reservar a sala VIP em Heathrow','My Lounge, Terminal 3, no app do Priority Pass.','£12'],
['p1','prep','','Visit Japan Web','Gerar os dois QR codes, imigração e alfândega, e salvar como print.',''],
['p2','prep','','Imprimir a My Page do Ghibli','Depois do e-mail “Notification of Ticket Display Start”.',''],
['p3','prep','','Registrar os ingressos no app do USJ','E ver se dá para ficar na Nintendo World depois das 16h30.',''],
['p4','prep','','Confirmar o shuttle do Gran Resort Princess','Por escrito, nos dois sentidos.',''],
['p5','prep','','Confirmar o check-out do Rakuten STAY','E salvar o código de acesso offline.',''],
['p6','prep','','Confirmar os ônibus de Miyama','Podem ser cancelados com neve.',''],
['p7','prep','','Conferir o ônibus substituto em Hakone','Teleférico Ōwakudani–Tōgendai em manutenção de 12/01 a 26/02.',''],
['p8','prep','','Checar o seguro viagem do cartão','Se não cobrir, contratar um.',''],
['p9','prep','','Desligar o roaming de dados da Vivo','E definir o eSIM como linha de dados.',''],
['p10','prep','','Confirmar o terminal do LA8085','A JAL chega no Terminal 3 de Heathrow.',''],
['p11','prep','','Pedir o Standard Twin no APA Namba','15 m², em vez do Standard de 11 m².',''],
['p12','prep','','Anotar o plantão consular de Tóquio e de Nagoia','No site de cada consulado. Fora do horário, atende só emergências, como prisão ou óbito.','']]
H=[['08–15/01','toquio','Shinjuku Washington Hotel Annex','3-2-9 Nishi-Shinjuku, Shinjuku-ku','Estação Shinjuku, Saída Sul, 8 min','7 noites','新宿ワシントンホテル 別館(ANNEX)','〒160-8336 東京都新宿区西新宿3-2-9','03-3343-3111'],
['15–16/01','fuji','The Gran Resort Princess Fujikawaguchiko','Kodachi 3919, Fujikawaguchiko','Shuttle da estação Kawaguchiko','1 noite','ザ グラン リゾート プリンセス富士河口湖','〒401-0302 山梨県南都留郡富士河口湖町小立3919',''],
['16–18/01','hakone','Rakuten STAY Hakone Susuki Grass Fields','Sengokuhara, Hakone','Parada 仙石高原, 5 min. Sem recepção','2 noites','Rakuten STAY 箱根すすき草原','神奈川県足柄下郡箱根町仙石原字六郎兵衛1246-80',''],
['18–22/01','kyoto','The Royal Park Canvas Kyoto Nijo','Nishinokyo Shokushi-chō 22-7, Nakagyō-ku','Estação Nijō, 5 min','4 noites','ザ ロイヤルパーク キャンバス 京都二条','〒604-8381 京都府京都市中京区西ノ京職司町22-7',''],
['22–26/01','osaka','APA Hotel Namba Ekihigashi','4-29 Sennichimae, Chūō-ku','Estação Nippombashi, 3 min','4 noites','アパホテル〈なんば駅東〉','〒542-0075 大阪府大阪市中央区難波千日前4-29',''],
['26–28/01','toquio','Park Hotel Tokyo','Shiodome Media Tower, 1-7-1 Higashi-Shimbashi','Ligado à estação Shiodome','2 noites','パークホテル東京','〒105-7227 東京都港区東新橋1-7-1 汐留メディアタワー 25階','03-6252-1111']]
B=[['bus','1h45','Ônibus 1117','Sex 15/01','¥2.200 · R$ 73'],['bus','~2h45','Dois ônibus, com troca em Gotemba','Sáb 16/01','¥1.810 · R$ 60 + Odakyu ~¥800 a 1.080'],['train-front','~3h','Ônibus a Odawara + Shinkansen Hikari','Seg 18/01','¥12.100 · R$ 399'],['train-front','45 min','JR Special Rapid','Sex 22/01','¥770 · R$ 25'],['train-front','2h30','Shinkansen Nozomi','Ter 26/01','¥14.720 · R$ 486']]
days['15']=dict(h=5,l=-4,i='cloud-sun',t='Média de jan/2026',ref=1)
for d in('16','17'): days[d]=dict(h=11,l=-1,i='cloud-sun',t='Média de jan/2026',ref=1)
# Compromissos com hora marcada: [dia, hora, o quê, janela, sair às, de onde, observação]
AP=[
 ['06','19:50','Voo LA 4526 para Guarulhos','Salgado Filho, embarque uns 40 min antes','18:00','Cheguem ao aeroporto até','Só bagagem de mão: 1 mala de até 12 kg e 1 item pessoal de até 10 kg cada.','br'],
 ['07','02:10','Voo LA 5262 (Qatar) para Doha','Guarulhos, Terminal 3','','','Conexão de 4h30 em Guarulhos: do Terminal 2 para o 3, com saída pela Polícia Federal.','br'],
 ['08','02:15','Voo LA 6034 (Qatar) para Narita','Doha, hora local','','','Escala de 4h35 em Doha. Chegam a Narita às 17:55.','qa'],
 ['09','16:00','Yayoi Kusama Museum','Slot 16h–17h30, entrada até 16h30','15:30','Saiam do Santuário Suga até','Toei Shinjuku + Toei Ōedo até Ushigome-Yanagichō, 18 min.'],
 ['11','14:00','Shibuya Sky','Entrada 14:00–14:19','13:35','Saiam da Blue Bottle até','5 min a pé até Omote-sandō, metrô Ginza até Shibuya (2 min) e 5 min a pé. Levem os passaportes.'],
 ['12','09:00','Tokyo DisneySea','Abertura às 9h','07:50','Saiam do hotel até','Cerca de 50 min, com baldeação em Ginza e em Hatchōbori.'],
 ['13','11:00','Museu Ghibli','Entrada às 11h','10:00','Saiam do hotel até','JR Chūō Rapid até Mitaka (32 min) e 15 min a pé pela alameda do rio, ou o ônibus Gatobus.'],
 ['15','10:55','Ônibus 1117 para Kawaguchiko','Busta Shinjuku, 10:55','10:30','Saiam do hotel até','10 min a pé até o Busta, com as malas. Elas vão no bagageiro do ônibus. O ônibus sai no horário exato.'],
 ['16','11:15','Shuttle e ônibus para Gotemba','Shuttle 11:15 · ônibus Fujikyu 11:30','11:00','Check-out e saída do hotel até','O shuttle leva à estação Kawaguchiko, de onde sai o ônibus para Gotemba.'],
 ['16','13:50','Ônibus Odakyu para Sengokukōgen','Gotemba, saída Hakone Otome (箱根乙女口)','13:35','Saiam do almoço em Gotemba até','Atravessar a estação leva uns 10 min. Só Suica ou cartão por aproximação.'],
 ['16','15:00','Check-in no Rakuten STAY Hakone','Por tablet, das 15h às 22h','','','Sem recepção: cheguem antes das 22h.'],
 ['18','14:00','Shinkansen Hikari para Kyoto','Odawara, 14h · assentos D e E','12:00','Ônibus para Odawara, em Sengokuhara, às','Cerca de 1h de descida até Odawara.'],
 ['24','09:00','Universal Studios Japan','Abertura por volta das 9h','08:00','Saiam do hotel até','29 min de trem e uns 20 min de fila na catraca.'],
 ['24','15:30','Super Nintendo World e Mario Kart','Área 15:30–16:30 · Mario Kart 15:30–16:00','15:10','Sigam para a área até','Mine Cart Madness logo depois, 16:00–16:30. Almocem antes das 15h.'],
 ['26','13:30','Shinkansen Nozomi para Tóquio','Shin-Osaka, 13h30 · assentos D e E','13:05','Saiam do Grand Front Osaka até','Peguem as malas no armário da estação Osaka antes. JR de Osaka a Shin-Osaka, 1 estação, 4 min. A estação é grande: contem uns 10 min até a plataforma.'],
 ['28','09:50','Voo para Londres','Haneda, Terminal 3 · check-in às 7h','06:10','Saiam do hotel até','Toei Ōedo até Daimon e Toei Asakusa até Haneda, uns 24 min. Acordar às 5h40.'],
]
out=dict(days=D,wx=dict(updated='24/12/2026',days=days),wurl=U,ck=CK,hotels=H,between=B,geo=geo,ap=AP)
# Bagagem: 2 malas de 55 × 35 × 25 cm (115 cm somando os lados) e 2 mochilas, sempre com vocês
for x in D:
    for st in x['stops']:
        n=st['n'];w=st['w']
        if x['d']=='14': x['tips']=[[k,t.replace('Deixem a mala grande pronta: o Takkyūbin sai amanhã cedo.','Deixem as malas prontas: amanhã saem com tudo para Kawaguchiko.')] for k,t in x['tips']]
        if n=='Ônibus 1117 para Kawaguchiko': st['w']=w+' As malas vão no bagageiro, embaixo do ônibus; as mochilas, com vocês.'
        if n=='Chegada em Kawaguchiko': st.update(w='Deixem as 2 malas nos armários grandes atrás do prédio da Fujikan, em frente à estação (80 × 35 × 57 cm, ¥800 cada, só moedas de ¥100), e façam o check-in à noite: poupa 50 min de luz. Há também um balcão de guarda-volumes, das 9h às 18h.',p='2 armários grandes ¥1.600 · R$ 53')
        if n=='Trem de volta + shuttle ao hotel': st['w']='Em Kawaguchiko, peguem as malas no armário antes do shuttle.'
        if n=='Check-out e shuttle' and x['d']=='16': st['w']=w+' Com as 2 malas e as 2 mochilas.'
        if n=='Ônibus Fujikyu para Gotemba': st['w']=w+' É ônibus de linha, sem bagageiro: as malas vão com vocês. Embarquem entre os primeiros e deixem as malas à frente dos pés, sem ocupar assentos.'
        if n=='Almoço em Gotemba': st['w']=w+' Escolham um lugar perto da estação: vocês estão com as malas.'
        if n=='Ônibus Odakyu para Sengokukōgen': st['w']=w+' É ônibus rodoviário: as malas vão no bagageiro, e vocês mesmos colocam.'
        if n=='Rakuten STAY Hakone': st['w']=w+' São 5 min a pé da parada, puxando as malas.'
        if n=='Ônibus direto a Odawara': st['w']=w+' Ônibus de linha, sem bagageiro. Malas de 55 cm são tamanho de bagagem de mão e cabem se o ônibus não estiver cheio: deixem à frente dos pés.'
        if n=='Shinkansen Hikari para Kyoto' or n=='Shinkansen para Tóquio': st['w']=w+' As malas (115 cm somando os lados) ficam abaixo de 160 cm: não precisam de reserva de bagagem e cabem no bagageiro acima dos assentos.'
        if n=='Umeda Sky Building' and x['d']=='26': st['w']=w+' Antes, deixem as malas num armário grande da estação JR Osaka, para passear sem elas até o trem.'
        if n=='Acordar e check-out': st['w']='Deixem as malas prontas na véspera. O metrô sai de dentro do prédio do hotel: dá para ir com as malas sem sair na rua.'
# Revisão de 28/12/2026: correções de horário e rota, almoços e sugestões aprovadas
DD={x['d']:x for x in D}
def S(d,n): return find(DD[d]['stops'],n)
def ins(d,after,st):
    L=DD[d]['stops']; L.insert(L.index(S(d,after))+1 if after else 0,st); return st
def tip(d,old,new):
    t=DD[d]['tips']; i=next(i for i,(k,x) in enumerate(t) if old in x); t[i]=new if new else None; DD[d]['tips']=[x for x in t if x]
# 07: duração do voo para Doha
S('07','5262').update(w=S('07','5262')['w'].replace('cerca de 14h30','cerca de 13h30'),h='~13h30')
# 09: Kagurazaka entre o Suga e o Kusama; à noite, Omoide antes de Kabukichō
S('09','Suga')['w']+='. Uns 40 min bastam: depois sigam para Kagurazaka, a caminho do museu.'
kg=ins('09','Suga',stop('14:30','Kagurazaka','Antigo bairro de gueixas numa ladeira: vielas de pedra (Hyōgo Yokochō), o templo Bishamonten Zenkoku-ji e cafés. Subam a ladeira devagar; do alto, o museu fica a 15 min a pé.','Kagurazaka, Shinjuku-ku','Grátis','',k='see')); kg['j']='神楽坂'
L=DD['09']['stops']
for n,t in (('Omoide','18:15'),('Kabukicho','19:30'),('47','20:45'),('Golden Gai','22:00')): S('09',n)['t']=t
o=S('09','Omoide'); L.remove(o); L.insert(L.index(S('09','Hanazono'))+1,o)
DD['09']['map']=M(AX,'Gotokuji Temple','Fuunji Shinjuku','Tokyo Metropolitan Government Building Observatory','Suga Shrine Tokyo','Kagurazaka','Yayoi Kusama Museum','Hanazono Shrine','Omoide Yokocho','Kabukicho Tower','Golden Gai',AX)
# 10: Jardins do Palácio antes da última entrada (15h30)
for n,t in (('Ameya','13:45'),('Akihabara','14:15'),('Palácio','15:15'),('Kagari','17:45'),('Lojas de Ginza','18:45'),('TEN&','19:15')): S('10',n)['t']=t
# National Art Center vai do dia 27 para o fim da tarde do dia 10; o Suntory sai
L27=DD['27']['stops']; na=S('27','National Art'); L27.remove(na); L27.remove(S('27','Suntory'))
na.update(t='16:15',h='10h–18h · fecha terça · abre neste domingo')
na['w']+='. Cheguem até 16h30 para ter uma hora antes de fechar.'
L10=DD['10']['stops']; L10.insert(L10.index(S('10','Palácio'))+1,na)
lg=DD['10']['legs']; i=next(i for i,x in enumerate(lg) if x['to'].startswith('Ginza'))
lg.insert(i,leg('National Art Center','Metrô Chiyoda','Ōtemachi → Nogizaka','12 min','20 min','¥210 · R$ 7'))
lg[i+1].update(l='Metrô Chiyoda',s='Nogizaka → Hibiya',k='8 min',t='15 min',c='¥180 · R$ 6')
DD['27']['legs']=[x for x in DD['27']['legs'] if not x['to'].startswith('National')]
for n,t in (('21_21','10:30'),('Mori Art','13:15'),('Azabudai','16:15'),('Zojo','18:00')): S('27',n)['t']=t
S('27','Azabudai')['w']+=' Cheguem antes do pôr do sol, perto das 17h, para ver a cidade acender.'
tip('27','Quatro museus',T('Dois museus hoje, o 21_21 e o Mori: sobra tempo para o pôr do sol no Azabudai Hills.'))
tip('27','Suntory',T('Façam as malas hoje à noite.'))
S('27','21_21')['a']=S('27','21_21')['a'].replace(' — 5 min a pé do Suntory, no mesmo complexo','')
for x in DD['27']['legs']:
    if '21_21' in x['to']: x.update(l='Metrô Chiyoda',s='Kokkai-gijidōmae → Nogizaka',k='5 min',t='15 min',c='¥180 · R$ 6')
DD['10']['stops'].remove(S('10','Mitsubishi'))
lg=DD['10']['legs']; i=next(i for i,x in enumerate(lg) if x['to'].startswith('Mitsubishi')); del lg[i]; lg[i].update(k='20 min do portão Ōtemon até Ginza, por Marunouchi')
DD['10']['map']=DD['10']['map'].replace('/Mitsubishi+Ichigokan+Museum','/The+National+Art+Center+Tokyo')
S('10','Akihabara')['w']+=' Hoje é uma passada de 40 min: saiam até 14h55 para pegar os jardins abertos.'
S('10','Palácio')['h']='9h–16h, última entrada 15h30 · fecha seg e sex'
tip('10','Os jardins do Palácio',W('A última entrada nos jardins do Palácio é às 15h30. Saiam de Akihabara até 14h55.'))
# 14: Hokusai mais curto, sumô à tarde, Skytree e Asakusa à noite
S('14','Hokusai').update(t='13:15'); S('14','Hokusai')['w']+='. Uma hora basta.'
sm=ins('14','Hokusai',stop('14:30','Sumô no Ryōgoku Kokugikan','Torneio de janeiro (Hatsu Basho), de 10 a 24/01. As lutas começam de manhã com as divisões de baixo; a principal (makuuchi) entra por volta das 15h45 e termina perto das 18h, com os yokozuna no fim. Ingressos no Ticket Oosumo, o site oficial; costumam esgotar. Sobrando lugar, há venda no dia na bilheteria.','1-3-28 Yokoami, Sumida-ku — ao lado da estação JR Ryōgoku','','Lutas da divisão principal ~15h45–18h',st='buy',chk=1,k='see')); sm['j']='両国国技館'
for n,t in (('Skytree','18:20'),('Jukken','18:40'),('Toriton','19:00'),('Terraço','20:45'),('iluminado','21:05'),('Hoppy','21:30')): S('14',n)['t']=t
S('14','Skytree')['w']=S('14','Skytree')['w'].replace('a torre acende ao pôr do sol','a torre fica acesa até a meia-noite')
S('14','Toriton')['w']=S('14','Toriton')['w'].replace('10 min a pé de volta da Jukken Bridge','10 min a pé de volta da Jukken Bridge. Peguem a senha ao chegar')
tip('14','A iluminação do Skytree',T('Com o sumô à tarde, o Skytree e a Jukken Bridge ficam para a noite: a torre fica acesa até a meia-noite, e o reflexo na água é melhor no escuro.'))
DD['14']['map']=M(AX,'Senso-ji','Asakusa Culture Tourist Information Center','Gion Duck Noodles Asakusa','Kappabashi Street','Sumida Hokusai Museum','Ryogoku Kokugikan','Tokyo Skytree','Jukken Bridge Tokyo','Tokyo Solamachi','Asakusa Culture Tourist Information Center','Senso-ji','Hoppy Street',AX)
# 15: almoço no Lawson
S('15','Lawson')['w']+='. Aproveitem para almoçar ali mesmo: onigiri, sanduíche ou bentō da loja, antes do trem das 13h30.'
# 16: check-out cedo, malas no armário da estação, Retro Bus das 9h
L=DD['16']['stops']; L.remove(S('16','Check-out e shuttle'))
lk=S('16','Oishi'); lk.update(t='09:25'); lk['w']+=' O ônibus da linha do lago (Retro Bus, linha vermelha) começa às 9h na estação, a cada 15 min.'
L[0:0]=[stop('08:00','Check-out e shuttle à estação','Saiam com as 2 malas e as 2 mochilas: o hotel não fica no caminho do lago. Confirmem o horário do shuttle na recepção na véspera.','The Gran Resort Princess',k='hotel',chk=1),
 stop('08:30','Malas no armário da estação','Os mesmos armários grandes atrás do prédio da Fujikan, em frente à estação: ¥800 cada, só moedas de ¥100.','Estação Kawaguchiko','¥1.600 · R$ 53','',k='trip')]
L.insert(L.index(lk)+1,stop('10:45','Volta à estação e malas','Peguem as malas no armário. O ônibus para Gotemba sai às 11:30, da própria estação.','Estação Kawaguchiko',k='trip'))
tip('16','Com tempo aberto',T('Com tempo aberto, dá para ficar mais no lago: Fujikyu 13:00, depois Odakyu 15:20. As malas esperam no armário.'))
DD['16']['map']=M('The Gran Resort Princess Fujikawaguchiko','Kawaguchiko Station','Oishi Park','Kawaguchiko Station','Gotemba Station','Sengokukogen Bus Stop Hakone','Rakuten STAY Hakone Susukigahara')
# 17: jantar comprado em Hakone-Yumoto
S('17','Jantar')['w']='Churrasqueira no terraço e onsen privativo. Comprem o jantar de dia, na troca do ônibus para o trem em Hakone-Yumoto (perto de 12h30): as lojas da rua da estação vendem bentō e petiscos. Em Sengokuhara há pouca coisa aberta à noite.'
DD['17']['tips'].append(T('Jantar de hoje: comprem em Hakone-Yumoto, na passagem do meio-dia.'))
# 18: ekiben em Odawara
ins('18','Ônibus direto',stop('13:05','Ekiben na estação Odawara','Almoço para comer no Shinkansen: as lojas da estação vendem ekiben, as marmitas de estação. Odawara é conhecida pelo kamaboko e pelo aji (carapau).','Estação Odawara','~¥1.200 · R$ 40 por pessoa','',k='food'))
# 19: almoço em Nara; castelo Nijō fechado na terça
for n,t in (('Yoshikien','13:00'),): S('19',n)['t']=t
ins('19','Tōdai',stop('12:00','Almoço em Nara','Na descida do Tōdai-ji para a rua Higashimuki há muitos restaurantes. A especialidade local é o kakinoha-zushi, sushi enrolado em folha de caqui.','Rua Higashimuki, Nara','~¥1.500 · R$ 50 por pessoa','',k='food'))
tip('19','Castelo Nijō',T('O Castelo Nijō fecha às terças em janeiro: fica para a manhã do dia 22, antes do check-out.'))
# 21: trem Keihan até o Sanjūsangen-dō
tip('21','206',T('Do Engine Ramen ao Sanjūsangen-dō, vão de trem Keihan: o ônibus 206 não passa em Shijō-Kawaramachi. Depois, o 206 liga Sanjūsangen-dō, Kiyomizu e Gion: ¥230 (R$ 8), pago ao descer.'))
# 22: Castelo Nijō de manhã; Kuromon vai para a manhã do dia 25
nj=ins('22','',stop('08:45','Castelo Nijō','Castelo dos xoguns Tokugawa, de 1603. No palácio Ninomaru, o piso de rouxinol (uguisubari) range de propósito a cada passo, para denunciar intrusos. Hoje, sexta, o palácio abre. Deixem as malas prontas antes de sair.','541 Nijōjō-chō, Nakagyō-ku — portão leste (Higashi Ōte-mon)','¥1.300 · R$ 43','8h45–17h, última entrada 16h · palácio fecha às terças em janeiro',chk=1)); nj['j']='二条城'
L=DD['22']['stops']; km=S('22','Kuromon'); L.remove(km)
S('22','Shinsaibashi-suji')['w']+=' Desçam a galeria sem pressa: ela termina no Dōtonbori.'
S('22','Dōtonbori').update(t='17:15'); S('22','Takoyaki').update(t='18:45')
S('22','Dōtonbori')['w']+='. Cheguem no fim da tarde para ver o neon acender, por volta das 17h20.'
DD['22']['map']=M('The Royal Park Canvas Kyoto Nijo','Nijo Castle','The Royal Park Canvas Kyoto Nijo','Osaka Station','APA Hotel Namba Ekihigashi','Hakugintei Honmachi','Shinsaibashi Parco','Dotonbori','APA Hotel Namba Ekihigashi')
DD['22']['tips'].append(T('O Kuromon ficou para a manhã do dia 25: à tarde, a maioria das bancas fecha por volta das 17h.'))
km.update(t='09:00',n='Kuromon Ichiba Market, de manhã',sug=0)
km['w']+='. Fica a 3 min do hotel. De manhã as bancas estão abertas e cheias; à tarde, a maioria fecha por volta das 17h. Bom para o café da manhã antes de escolher o dia.'
DD['25']['stops'].insert(0,km)
DD['25']['map']=M('APA Hotel Namba Ekihigashi','Kuromon Ichiba Market','Himeji Castle','Koko-en Garden','APA Hotel Namba Ekihigashi')
# 26: ekiben em Shin-Osaka, se não almoçarem antes
S('26','Shinkansen para')['w']+=' Se não almoçarem no Grand Front, peguem um ekiben na estação Shin-Osaka antes de embarcar.'
# 27: Tsukiji numa quarta; almoço no Tokyo Midtown
L=DD['27']['stops']; it=S('27','Ittenbari')
L[L.index(it)]=stop('12:00','Almoço no Tokyo Midtown','O subsolo e o térreo do Tokyo Midtown têm restaurantes e uma praça de alimentação, colados ao 21_21. Poupa uns 35 min de caminhada até Akasaka e de volta.','Tokyo Midtown, 9-7-1 Akasaka, Minato-ku','','~11h–23h',k='food')
DD['27']['tips'].insert(0,W('O mercado de Tsukiji fecha em algumas quartas, conforme o calendário do mercado central de Tóquio. Confiram se 27/01 é dia de folga em tsukiji.or.jp. Se for, troquem o Tsukiji e o Kurogin pelo café da manhã do Tsumugi, no templo Tsukiji Hongwan-ji, ali do lado.'))
DD['27']['map']=DD['27']['map'].replace('/Akasaka+Ittenbari','/Tokyo+Midtown').replace('/The+National+Art+Center+Tokyo','').replace('/Suntory+Museum+of+Art','')
# 28: só bagagem de mão
tip('28','Guarulhos',W('A conexão apertada é Guarulhos: 1h45 para imigração, alfândega e o raio-x do voo para Porto Alegre. Com só bagagem de mão, não há mala para pegar; se despacharem algo na volta, contem mais tempo.'))
# 12 e 24: o mapa também volta ao hotel
for d in('12','24'):
    u=DD[d]['map']; DD[d]['map']=u+'/'+u.split('/dir/')[1].split('/')[0]
# Horários marcados
def apset(d,o,new):
    i=next(i for i,a in enumerate(AP) if a[0]==d and o in a[2]); AP[i]=new
def apadd(new):
    i=next((i for i,a in enumerate(AP) if (a[0],a[1])>(new[0],new[1])),len(AP)); AP.insert(i,new)
apset('09','Kusama',['09','16:00','Yayoi Kusama Museum','Slot 16h–17h30, entrada até 16h30','15:30','Saiam do alto da Kagurazaka até','15 min a pé até o museu.'])
apset('13','Ghibli',['13','11:00','Museu Ghibli','Entrada às 11h','10:00','Saiam do hotel até','JR Chūō Rapid até Mitaka (15 a 17 min) e 15 min a pé pela alameda do rio, ou o ônibus Gatobus.'])
apset('16','Shuttle',['16','08:00','Check-out e shuttle à estação','Com as malas · ônibus para Gotemba às 11:30','07:50','Check-out até','Malas no armário da estação, Retro Bus das 9h até o Oishi Park e volta à estação até 10h45.'])
apadd(['10','15:30','Jardins do Palácio (Higashi Gyoen)','Última entrada às 15h30','14:55','Saiam de Akihabara até','JR Yamanote até Tokyo (5 min) e 10 min a pé até o portão Ōtemon.'])
apadd(['11','09:00','Senha do Udon Shin','Senha grátis na porta, a partir das 9h','08:40','Saiam do Meiji Jingu até','20 min a pé pelo portão norte. A senha marca a hora de voltar, a partir das 11h.'])
apadd(['16','11:30','Ônibus Fujikyu para Gotemba','Estação Kawaguchiko, 11:30','10:45','Saiam do Oishi Park até','Peguem as malas no armário antes. O ônibus não tem bagageiro.'])
apadd(['23','16:30','Torre do Castelo de Osaka','Última entrada às 16h30','14:45','Saiam da Grenier até','Keihan de Kitahama a Temmabashi (2 min) e 15 min a pé até a torre.'])
# Pendências
CK.insert(next(i for i,c in enumerate(CK) if c[0]=='p1'),['s12','buy','29/12','Sumô, 14/01 (opcional)','Ticket Oosumo, site oficial da Associação de Sumô. Os lugares mais baratos são as cadeiras do 2º andar.',''])
CK.append(['p13','prep','','Calendário do mercado de Tsukiji','Ver se 27/01 (quarta) é dia de folga em tsukiji.or.jp. Se for, café da manhã no Tsumugi, do Tsukiji Hongwan-ji.',''])
for c in CK:
    if c[0]=='p4': c[4]='Por escrito, nos dois sentidos. No dia 16, saída para a estação às 8h, com as malas.'
# Ingressos: onde estão (Drive compartilhado e apps oficiais)
DRIVE='https://drive.google.com/drive/folders/1teVzvmXu2P2a4bdNjs_UIGc-zZ5ufXc8?usp=sharing'
SMARTEX='4371750766'
out['drive']=DRIVE; out['smartex']=SMARTEX
S('12','DisneySea')['tk']=['No app oficial do Tokyo Disney Resort e na pasta do Drive.',DRIVE,'Ingressos no Drive']
S('11','Shibuya Sky')['tk']=['PDF na pasta do Drive. Levem também os passaportes.',DRIVE,'Ingresso no Drive']
S('24','Wizarding')['tk']=['Ingressos e Express Pass no app oficial do USJ, com acesso offline, e na pasta do Drive.',DRIVE,'Ingressos no Drive']
for d in('18','26'): S(d,'Shinkansen')['tk']=[f'Bilhetes no Smart EX. Membership ID {SMARTEX}.','https://smart-ex.jp/en/','Abrir o Smart EX']
g=S('13','Ghibli'); g['tk']=['Pelo link do e-mail “Notification of Ticket Display Start”, salvo nos favoritos. Precisa de internet no celular; levem também a My Page impressa, com os QR codes dos dois.','','']
g['w']+='. Na entrada: mostrem os ingressos eletrônicos e o passaporte do Matheus, que fez a compra. Os dois entram juntos, depois de conferida a reserva.'
tip('13','passaporte do Matheus',W('Levem o passaporte do Matheus, o link dos ingressos aberto no celular e a My Page impressa. O Wi-Fi falha em algumas entradas. Os dois entram juntos.'))
tip('24','Registrem os ingressos',T('Ingressos e Express Pass: registrem no app do USJ antes de sair do Brasil e deixem disponíveis offline. Cópia na pasta do Drive.'))
# Lembretes dos ingressos do Ghibli: ao chegar no Japão e na véspera
ins('08','Washington',stop('21:45','Conferir os ingressos do Ghibli','Já no Japão, com a internet do celular: abram o link do e-mail “Notification of Ticket Display Start” e confiram se os QR codes dos dois aparecem. Salvem o link nos favoritos.','Quarto do hotel',k='trip'))
DD['12']['tips'].append(W('Hoje à noite, abram de novo os ingressos do Ghibli e confiram os dois QR codes. Deixem o passaporte do Matheus e a My Page impressa separados para amanhã.'))
for c in CK:
    if c[0]=='p2': c[3:5]=['Ingressos do Ghibli: conferir antes de viajar','Abram o link do e-mail “Notification of Ticket Display Start”, salvem nos favoritos e vejam se os QR codes dos dois aparecem. Imprimam a My Page.']
    if c[0]=='p3': c[3:5]=['Ingressos do USJ no app, com acesso offline','Registrem os ingressos e o Express Pass no app oficial do USJ e deixem disponíveis offline. Cópia na pasta do Drive. Vejam também se dá para ficar na Nintendo World depois das 16h30.']
    if c[0]=='p5': c[3:5]=['Rakuten STAY: mandar o e-mail para o PIN','Respondam à mensagem do hotel com o e-mail no formato endereco(AT)mail(DOT)com. O PIN da porta chega por e-mail em 15/01: salvem offline.']
# Recados dos hotéis
h=S('08','Washington'); h['w']+=' O check-in começa às 14h; se chegarem antes, há armários para as malas no 2º andar do Annex. Dúvidas: FAQ e concierge com IA no site oficial do hotel.'
r=S('16','Rakuten'); r['w']=r['w'].replace('Check-in por tablet, das 15h às 22h.','Check-in por tablet, das 15h às 22h, sem entrada antecipada. O PIN da porta chega por e-mail na véspera, 15/01.')
tip('16','Salvem o código',W('O PIN da porta do Rakuten STAY chega por e-mail em 15/01. Salvem offline antes de sair de Kawaguchiko.'))
# Museus por dia (30/12): Shinjuku Gyoen no dia 9; National Art Center e Printing Museum no dia 11;
# tarde livre no dia 13; sai o 21_21; Mori às 15h com a exposição da Mariko Mori
# 09: Shinjuku Gyoen entre o mirante e o Suga; a Kagurazaka vira caminho até o Kusama
gy=S('11','Gyoen'); DD['11']['stops'].remove(gy)
gy.update(t='13:15',h='9h–16h30 · fecha às segundas',w='Jardim imperial com três estilos: japonês, inglês e francês. Em janeiro tem as ameixeiras começando a florir e a estufa tropical, boa para esquentar. Saiam pelo portão Ōkido, do lado de Yotsuya, que fica perto do Suga.')
L=DD['09']['stops']; L.remove(S('09','Kagurazaka')); L.insert(L.index(S('09','Mirante'))+1,gy)
sg=S('09','Suga'); sg['t']='14:45'; sg['w']=sg['w'].replace('. Uns 40 min bastam: depois sigam para Kagurazaka, a caminho do museu.','. Daqui ao Kusama vocês passam pela Kagurazaka, antigo bairro de gueixas com vielas de pedra.')
DD['09']['map']=M(AX,'Gotokuji Temple','Fuunji Shinjuku','Tokyo Metropolitan Government Building Observatory','Shinjuku Gyoen','Suga Shrine Tokyo','Yayoi Kusama Museum','Hanazono Shrine','Omoide Yokocho','Kabukicho Tower','Golden Gai',AX)
apset('09','Kusama',['09','16:00','Yayoi Kusama Museum','Slot 16h–17h30, entrada até 16h30','15:15','Saiam do Santuário Suga até','JR de Yotsuya a Iidabashi (4 min) e 20 min a pé subindo a Kagurazaka.'])
# 10: o National Art Center sai do fim da tarde; Kagari volta para 16h30
na=S('10','National Art'); DD['10']['stops'].remove(na)
for n,t in (('Kagari','16:30'),('Lojas de Ginza','17:45'),('TEN&','19:00')): S('10',n)['t']=t
lg=DD['10']['legs']; lg[:]=[x for x in lg if not x['to'].startswith('National')]
for x in lg:
    if x['to'].startswith('Ginza'): x.update(l='A pé',s='',k='20 min do portão Ōtemon até Ginza, por Marunouchi',t='',c='')
DD['10']['map']=DD['10']['map'].replace('/The+National+Art+Center+Tokyo','')
# 11: Printing Museum na espera do udon, National Art Center depois do almoço; sai a Takeshita
L=DD['11']['stops']; L.remove(S('11','Takeshita'))
pm=stop('09:45','Printing Museum','Museu da impressão, da Toppan: de xilogravuras e tipos móveis a cartazes, livros e embalagens, com uma oficina de tipografia. Abre às 10h; como é feriado, abre hoje e fecha amanhã. Uns 35 min bastam: saiam às 10h35 para voltar ao udon.','Toppan Koishikawa Building, 1-3-3 Suidō, Bunkyō-ku — 10 min da estação Iidabashi','¥400 · R$ 13','10h–18h, última entrada 17h30 · fecha segunda, exceto feriados',chk=1,k='museum'); pm['j']='印刷博物館'
L.insert(L.index(S('11','Senha do Udon'))+1,pm)
US=next(x for x in L if x['n']=='Udon Shin'); US['t']='11:05'
na.update(t='12:05',h='10h–18h · fecha terça · abre neste feriado')
na['w']=na['w'].replace('. Cheguem até 16h30 para ter uma hora antes de fechar.','. Uns 40 min dão para ver o prédio e uma exposição.')
L.insert(L.index(US)+1,na)
for n,t in (('Higuma','12:55'),('Omotesando','13:05'),('Blue Bottle','13:15'),('Shibuya Sky','13:55')): S('11',n)['t']=t
DD['11']['title']='Meiji Jingu, dois museus e Shibuya'
DD['11']['map']=M(AX,'Meiji Jingu','Udon Shin Yoyogi','Printing Museum Tokyo','Udon Shin Yoyogi','The National Art Center Tokyo','Higuma Doughnuts Omotesando','Omotesando','Blue Bottle Coffee Aoyama','Shibuya Sky',"MAG's PARK Shibuya",'Miyashita Park','Shibuya PARCO',"L'Antica Pizzeria da Michele Ebisu",'Nonbei Yokocho',AX)
DD['11']['legs']=[x for x in DD['11']['legs'] if x['to']!='Takeshita']
tip('11','Saiam do hotel às 7h05',T('Saiam do hotel às 7h05. É feriado (Seijin no Hi): o Printing Museum e o National Art Center abrem. Dia cheio, com dois museus curtos entre a senha do udon e o Shibuya Sky.'))
apset('11','Shibuya Sky',['11','14:00','Shibuya Sky','Entrada 14:00–14:19','13:40','Saiam da Blue Bottle até','5 min a pé até Omote-sandō, metrô Ginza até Shibuya (2 min) e 5 min a pé. Levem os passaportes.'])
# 13: sem museu à tarde; Kichijōji e os sebos de Jimbōchō antes do curry
L=DD['13']['stops']; L.remove(S('13','À tarde'))
jb=stop('15:30','Sebos de Jimbōchō','O maior bairro de livrarias de Tóquio: mais de cem sebos e livrarias, com livros antigos, gravuras ukiyo-e e mangá. Bom para garimpar antes do curry.','Jimbōchō, Chiyoda-ku','Grátis','Lojas ~10h–18h30 · muitas fecham domingo',k='shop')
L.insert(L.index(S('13','Bondy')),jb)
DD['13']['sub']=''
DD['13']['legs']=[x for x in DD['13']['legs'] if not any(k in x['to'] for k in ('Tokyo Fuji','Printing','Hachiōji'))]
DD['13']['map']=M(AX,'Ghibli Museum Mitaka','Inokashira Park','Kichijoji Station','Jimbocho Book Town','Curry Bondy Jimbocho',AX)
tip('13','Hachiōji',T('Tarde sem museu: almocem com calma em Kichijōji e sigam para os sebos de Jimbōchō antes do curry.'))
# 27: sai o 21_21; Roppongi Hills antes do Mori, às 15h
L=DD['27']['stops']; L.remove(S('27','21_21'))
mt=S('27','Midtown'); mt.update(t='11:30',w='O subsolo e o térreo do Tokyo Midtown têm restaurantes e uma praça de alimentação. Depois, deem uma volta pelo jardim do complexo.')
L.insert(L.index(mt)+1,stop('13:30','Roppongi Hills e jardim Mōri','O complexo do museu: o jardim japonês Mōri, a aranha gigante Maman, de Louise Bourgeois, e lojas. Sem pressa antes da exposição.','6-10-1 Roppongi, Minato-ku','Grátis','',k='see'))
mo=S('27','Mori Art'); mo.update(t='15:00',p='¥2.800 · R$ 92 (bilheteria, dia útil)',h='10h–22h, última entrada 21h30 · terça até 17h',chk=1)
mo['w']='Exposição Mariko Mori: All That Shines (31/10/2026 a 28/03/2027), a primeira grande retrospectiva dela no Japão em mais de 20 anos: instalações, fotografia e escultura. O ingresso inclui a mostra de Katayama Mari, no mesmo andar. No 53º andar da Mori Tower; o ingresso se compra no térreo do Museum Cone.'
for n,t in (('Azabudai','17:00'),('Zojo','18:15')): S('27',n)['t']=t
tip('27','Dois museus',T('Um museu hoje, o Mori, às 15h. Antes, Hie Shrine, Tokyo Midtown e Roppongi Hills, sem pressa.'))
DD['27']['legs']=[x for x in DD['27']['legs'] if '21_21' not in x['to']]
DD['27']['map']=DD['27']['map'].replace('/21_21+DESIGN+SIGHT','').replace('/Tokyo+Midtown','/Tokyo+Midtown/Roppongi+Hills')
# Reserva nos lugares de comida: [situação, link, valor para dois, observação]
# situação: rec = aceita reserva e vale reservar · tel = só por telefone · nao = não aceita ou não precisa
GRATIS='sem taxa de reserva informada'
RES={
 ('09','47'):['rec','https://r.gnavi.co.jp/hv5ef79b0000/',GRATIS,'Pela Gurunavi (em japonês) ou por telefone. É sábado à noite em Kabukicho.'],
 ('10','Kagari'):['nao','','','Não aceita reserva. A fila pode passar de 1 hora. Só dinheiro.'],
 ('10','TEN&'):['tel','tel:0368075622','','Mesa para comer no local só por telefone, no próprio dia: 03-6807-5622. Para levar não precisa.'],
 ('11','Udon Shin'):['nao','','','Vão pela senha grátis, retirada na porta a partir das 9h. A reserva paga (¥2.000 por pessoa) fica de fora.'],
 ('11','Michele'):['rec','https://www.tablecheck.com/shops/damichele-ebisu/reserve',GRATIS,'Mesa de 90 min. 11/01 é feriado (Dia da Maioridade): a casa cobra 5% de serviço em fins de semana e feriados.'],
 ('14','Duck'):['nao','','','Fila. Não achei reserva para a loja de Asakusa.'],
 ('14','Toriton'):['nao','','','Não aceita reserva. A espera pode passar de 1 hora: peguem a senha na chegada.'],
 ('21','Engine'):['nao','','','Só aceita reserva para grupos de 3 ou mais pessoas.'],
 ('26','Tama Sushi'):['rec','https://www.hotpepper.jp/strJ000117853/',GRATIS,'Reserva de mesa pela Hot Pepper (em japonês) ou por telefone.'],
}
for x in D:
    for st in x['stops']:
        if st['n']=='Udon Shin': st['w']=st['w'].replace('A fila passa de 1h depois das 12h, então o segredo é chegar na abertura, às 11h.','Abre às 11h. Sem reserva: peguem a senha na porta às 9h e voltem na hora marcada nela.')
SEMRES=('Onsen + jantar','Almoço em Gotemba','Jantar no quarto','Jantar de despedida','Almoço em Nara','Ekiben','Almoço no Tokyo Midtown')
for x in D:
    for st in x['stops']:
        if st['k']!='food' or st['n'].startswith(SEMRES) or (x['d']=='24' and st['n']=='Almoço'): continue
        r=[v for (d,nm),v in RES.items() if d==x['d'] and nm in st['n']]
        st['r']=r[0] if r else ['nao','','','']
# deslocamentos no programa de cada dia (via.py)
from via import VIA,parse
for x in D:
    for nm,src in VIA.get(x['d'],[]):
        st_=parse(src);r=[y for y in st_ if y[0]=='ride']
        m={'trem':'trem','metrô':'metro','ônibus':'onibus','barco':'barco','cabo':'cabo'}[r[0][1]] if r else 'pe'
        m,t=m,st_
        if nm=='>': x['back']=[m,t];continue
        hit=[st for st in x['stops'] if nm==st['n']] or [st for st in x['stops'] if nm in st['n']]
        assert len(hit)==1,(x['d'],nm,[st['n'] for st in hit])
        hit[0]['v']=[m,t]
out['days']=D
ic={}
for n in 'train-front-tunnel repeat ship cable-car house calendar-days map list-checks book-open bell search map-pin sun cloud cloud-sun cloud-rain cloud-snow cloud-drizzle arrow-up-right chevron-left chevron-right train-front footprints bus plane bed-double check ticket snowflake luggage clock utensils shopping-bag landmark camera x wallet credit-card banknote phone armchair cloud-lightning cloud-fog wind mountain-snow car navigation wifi-off refresh-cw volume-2 clock-3 house-plus languages arrow-left-right'.split():
    t=open(f'node_modules/lucide-static/icons/{n}.svg').read(); ic[n]=re.sub(r'\s+',' ',t[t.index('>',t.index('<svg'))+1:t.rindex('</svg>')]).strip()
out['ic']=ic
json.dump(out,open('data.json','w'),ensure_ascii=False,separators=(',',':'))
for d in D: print(d['d'],d['title'],len(d['stops']),len(d['legs']),[ (s['t'],s['n'],s['k']) for s in d['stops']][:14])
