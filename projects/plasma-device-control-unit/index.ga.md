---
hero_caption: >
  Léann an tAonad Rialaithe brúnna, teochtaí agus sruth an phlasma, agus
  stiúrann sé sreabhadh an gháis agus an plasma. Is samhail CAD an bosca,
  tarraingíodh na cuair ar a scáileán, agus is grianghraf ó 2024 an plasma.
period: 2019–anois
links:
  - label: GitHub
    url: https://github.com/queezz/ControlUnit
  - label: Doiciméadacht
    url: https://queezz.github.io/ControlUnit/
gallery:
  - src: /projects/plasma-device-control-unit/controlunit-render.jpg
    caption: >
      Leagan amach CAD den aonad i bhfráma alúmanaim — Raspberry Pi le HAT
      cruachta air, cláir DAC, agus painéal tosaigh le nascóirí tréfhotha,
      poirt teirmeachúplaí agus ionraon príomhlíonra.
  - src: /projects/plasma-device-control-unit/controlunit-spaghetti.jpg
    caption: 2019 — Raspberry Pi lom agus HAT i gcoimeádán bia, ceangailte go díreach leis an mbinse plasma.
  - src: /projects/plasma-device-control-unit/controlunit-prototype.jpg
    caption: 2020 — an fhréamhshamhail ar losaid in aice lena rindreáil CAD agus leis an gcéad iniamh as alúmanam easbhrúite.
  - src: /projects/plasma-device-control-unit/controlunit-pcb.jpg
    caption: Meán Fómhair 2025 — clár nasctha ADC aklab (leagan 1) taobh thiar den phainéal BNC. Tugann cábla ribín amháin na hionchuir analógacha chuig clár amháin ar a bhfuil na nascóirí, scagairí feiríte agus toilleora, agus cosaint TVS, in áit foraoise sreang chuig nascóirí feistithe sa phainéal.
  - src: /projects/plasma-device-control-unit/controlunit-panel-2026.jpg
    caption: 2026 — slacht a chur ar chomhéadain na bplocóidí — géilleann an painéal scríobtha le lipéid lámhscríofa (thíos) do nascóirí le heochair, do nascóirí BNC le lipéid agus do RJ45 don LAN (thuas).
  - src: /projects/plasma-device-control-unit/controlunit-heater.jpg
    caption: Modúl gaolmhar priontáilte 3T — an bosca téitheora don tóireadóir — beag, féinchuimsitheach, agus sleamhnaíonn sé isteach ina áit; sin é an treo ina bhfuil an dearadh ag dul.
  - src: /projects/plasma-device-control-unit/controlunit-tclogger.jpg
    caption: An treo nua ina steillbheatha — logálaí teirmeachúpla ESP32 líonraithe, priontáilte 3T, le taispeáint OLED agus rochtain ó fhón thar Wi-Fi.
  - src: /projects/plasma-device-control-unit/controlunit-hall-head-breakout.jpg
    caption: Mí na Nollag 2026 — ceann Hall an bhosca srutha (thuas) os cionn an chláir nasctha don logálaí ESP32, iad araon ina gcláir shaincheaptha aklab, ar bhonn priontáilte 3T.
  - src: /projects/plasma-device-control-unit/controlunit-hall-head.jpg
    caption: An ceann Hall, an chéad leagan — trasduchtóir LEM HO 6-P agus an tsreang atá á tomhas ag dul trína chró, á léamh ag ADC ADS1220 24 giotán.
  - src: /projects/plasma-device-control-unit/controlunit-current-box.jpg
    caption: An bosca srutha curtha le chéile, agus a léamh ar taispeáint ar an OLED. Mar gach bosca eile, logálann sé ar a chárta SD féin agus cuireann sé a leathanach Wi-Fi féin ar fáil.
---

Aonad foinse oscailte a rialaíonn mo thurgnaimh ar ionradaíocht phlasma agus ar
iompar hidrigine (PIHTI) agus a bhailíonn a gcuid sonraí. Ritheann sé ar
Raspberry Pi le comhéadan Python/PyQt — logálann sé paraiméadair an fholúis
agus an phlasma, stiúrann sé sreafaí an gháis, agus dúnann sé an lúb ar shruth
an phlasma — agus fanann sé saor, éasca le hathrú agus doiciméadaithe go
hiomlán.

<!--more-->

## Cad a dhéanann sé

- Stiúrann sé rith plasma ó thús go deireadh — logálann sé brúnna an tseomra
  agus sruthanna an phlasma agus an tóireadóra trí chláir ADC ar bord, le linn
  oibríochtaí fada i staid sheasmhach.
- Stiúrann sé na rialaitheoirí sreafa maise don ghás próisis (H₂ agus O₂) agus,
  ó Aibreán 2026 i leith, dúnann sé lúb PID ar shruth an phlasma trí DAC atá
  leithlisithe go galbhánach.
- Cuireann sé comharthaí sioncrónaithe amach, mar aon le LED ar an bpainéal
  tosaigh, chun ionstraimí seachtracha ar nós an QMS a ailíniú in am.
- Taifeadann sé voltas agus sruth an tsoláthair cumhachta don phlasma thar LAN,
  más mian.
- Freagraíonn sé do bhrabhsálaí freisin: le hamharc gréasáin inléite amháin, is
  féidir le duine ar bith ar líonra na saotharlainne staid an ghléis a fheiceáil
  gan baint leis.
- Tógtha ar Raspberry Pi, le cláir PCB shaincheaptha (PiHat agus clár nasctha
  ADC), braiteoirí srutha Hall, soláthar cumhachta ceart, agus talmhúchán agus
  cosaint ar EMI a pleanáladh d'aon ghnó.
- Bogearraí Python — foinse oscailte agus doiciméadaithe. Lasmuigh den ghléas,
  tosaíonn an clár céanna ar Windows nó ar macOS le crua-earraí bréige, le
  haghaidh forbartha agus teagaisc.

## Ó spaigití go hionstraim

Tá an t-aonad tar éis fás ó 2019 i leith. Thosaigh sé mar Raspberry Pi lom agus
HAT ina gcónaí i mbosca bia plaisteach, ceangailte go díreach leis an turgnamh.
Thuill an fhréamhshamhail sin baile ceart — iniamh as alúmanam easbhrúite, a
dearadh i CAD agus a tógadh ina dhiaidh sin, agus na cláir, an losaid agus na
nascóirí tréfhotha leagtha amach taobh thiar d'fhíorphainéal tosaigh. Cuireann
an ghlúin reatha PSU ceart MeanWell leis, chomh maith le cláir nasctha PCB
shaincheaptha agus fíoraird ar an talmhúchán agus ar ródú na gcomharthaí: sin
an difríocht idir "oibríonn sé ar an mbinse" agus ionstraim ar féidir brath
uirthi.

## An leanúint: boscaí beaga líonraithe

Ba é an plean ná an bosca aonair a mhalartú ar **mhodúil bheaga
fhéinchuimsitheacha** — cásanna priontáilte 3T, ESP32 i ngach ceann acu a
labhraíonn thar an líonra. D'iompródh an líonra an fad, agus d'fhanfadh na
busanna tapa, torannacha SPI/I²C áitiúil i ngach modúl, ionas nach mbeadh ar an
gcuid analógach de bhraiteoir an tsaotharlann a thrasnú choíche.

Is crua-earraí ar an mbinse an plean sin anois:

- **Logálaí TC (2025–).** An chéad bhosca: ESP32 le haimplitheoir
  teirmeachúpla MAX31855, clog fíor-ama, cárta SD agus OLED beag. Logálann sé
  ar a chárta SD féin, cuireann sé a leathanach gréasáin féin ar fáil thar
  Wi-Fi, agus is féidir é a léamh ó fhón.
- **Na dochtearraí céanna, teaghlach boscaí.** Tógann an cód céanna anois
  logálaí teirmeachúpla, bosca aimsire (teocht agus bogthaise), agus bosca
  srutha a léann trasduchtóir éifeacht Hall trí ADC 24 giotán. Sroicheann
  ceartúchán don Wi-Fi, don logáil nó don leathanach gréasáin gach bosca ag an
  am céanna.
- **LabKeeper (2026).** Freastalaí gréasáin beag i Python a aimsíonn na boscaí
  ar an líonra, a thaispeánann iad beo i mbrabhsálaí, agus a thaifeadann rití
  ainmnithe, comhad CSV amháin do gach bosca. Ní bhíonn na boscaí ag brath air
  riamh: leanann gach ceann acu air ag tomhas agus ag scríobh ar a chárta SD
  féin, agus is é sin an taifead bunaidh i gcónaí.
- **Cláir.** Cláir KiCad shaincheaptha, ginte ó chód foinseach Python: ceann
  braite don bhosca srutha (tógadh an chéad leagan agus bhí sé ag léamh i mí na
  Nollag 2026), painéal tosaigh leis an taispeáint, na cnaipí agus soilse LED
  stádais ar chábla amháin, agus máthairchlár logálaí den dara glúin a chuireann
  an clog agus an cárta SD ar an gclár féin.

Is geall d'aon ghnó é i gcoinne an chur chuige atá ag National Instruments /
LabVIEW: rud níos solúbtha, i bhfad níos saoire, agus — le fírinne — níos
gleoite. Is é an t-aonad Raspberry Pi a stiúrann an plasma fós; fásann na
boscaí timpeall air, ionstraim amháin ag an am.
