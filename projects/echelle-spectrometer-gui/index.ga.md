---
subtitle: Ó fhrámaí echelle 2T amha go speictrim chalabraithe, do speictriméadar atreodóra LHD.
hero_caption: >
  Fráma fíor ó speictriméadar LHD lena oird chuartha, 28 acu, daite de réir
  tonnfhaid, agus an speictream amháin a dhéanann na bogearraí as. Tá scála
  na déine logartamach.
period: 2017–anois
lab: An Institiúid Náisiúnta um Eolaíocht an Chomhleá / Ollscoil Kyoto
links:
  - label: GitHub
    url: https://github.com/queezz/echelle_spectra
  - label: Doiciméadacht
    url: https://queezz.github.io/echelle_spectra
  - label: DOI ar Zenodo
    url: https://doi.org/10.5281/zenodo.21371984
films:
  boron-reel:
    licence: cc-by-4.0
    src: /projects/echelle-spectrometer-gui/boron-powder-reel.mp4
    poster: /projects/echelle-spectrometer-gui/boron-powder-reel.webp
    wide:
      src: /projects/echelle-spectrometer-gui/boron-powder-reel-wide.mp4
      poster: /projects/echelle-spectrometer-gui/boron-powder-reel-wide.webp
    alt: >
      Fráma ceamara de stríocaí daite a osclaíonn amach ina speictream, a
      athraíonn ansin tríd an díluchtú agus líne bhóróin ag fás in aice leis an
      hidrigin.
    caption: >
      Díluchtú amháin, ar luas mall. Tá scála na déine logartamach, agus is é an
      speictream liath sa chúlra an ceann díreach roimh theacht an phúdair.
gallery:
  - src: /img/echellegui.png
    caption: >
      An t-amharcóir fráma aonair, le fráma LHD amh agus na speictrim a baineadh
      as.
---
Pacálann speictriméadar echelle speictream leathan, le taifeach ard, in íomhá
2T d'oird díraonta chuartha. Chun speictrim chalabraithe a bhaint aisti, ní
mór na hoird a aimsiú, an tonnfhad a chalabrú, agus gach ord a bhaint amach go
comhsheasmhach, díluchtú i ndiaidh díluchtaithe. Déanann an slabhra uirlisí
seo é sin don speictriméadar echelle ar an héileatrón LHD. Thosaigh sé ag NIFS
mar m'uirlis féin chun íomhánna amha ón speictriméadar a phróiseáil, agus tá
sé anois ina phacáiste oscailte.

<!--more-->

## Cad a dhéanann sé

- Amharcóir fráma aonair, scríofa i
  <a href='https://wiki.python.org/moin/PyQt' target='_blank' rel='noopener noreferrer'>PyQt</a>
  le <a href='https://www.pyqtgraph.org/' target='_blank' rel='noopener noreferrer'>pyqtgraph</a>
  chun graif a bhreacadh go tapa.
- Calabrú ar phatrún na n-ord agus ar an tonnfhad, lena n-áirítear binse
  calabraithe beo a úsáidtear fad is a bhíonn na lampaí calabraithe á
  dtaifeadadh.
- Roghbhlúirí calabraithe, agus clárlann a thaispeánann cé na díluchtuithe
  atá faoi gach calabrú, ionas go gcoinníonn gach speictream próiseáilte
  taifead ar an gcalabrú óna dtáinig sé.
- Ordú feachtais a iompaíonn tiomántán iomlán d'fhrámaí amha ina gciúbanna
  speictreacha calabraithe, chomh maith le leathanach gréasáin beag a thugann
  achoimre ar fheachtas.
- Trealamh iniompartha, le leaganacha socraithe, a ritheann ar ríomhaire
  glúine cuairteora gan cearta riarthóra.

Cothaíonn a aschur an anailís a thagann ina dhiaidh, lena n-áirítear
[Anailíseoir astúcháin Fulcher-α](projects/fulcher-alpha-analizer/). Cuirtear
na leaganacha a eisítear i gcartlann ar Zenodo le DOI.

## An speictriméadar

Tagann na frámaí ó speictriméadar echelle scátháin ag NIFS, a bhailíonn solas
LHD trí shnáithíní optúla. Thóg H. Tanaka é le haghaidh tráchtas máistreachta
in Ollscoil Kyoto in 2012 ([Hasuo et al., J. Phys.: Conf. Ser.
2012](https://doi.org/10.1088/1742-6596/397/1/012016)), agus chuir M.
Shinohara an optaic cheartaitheach os comhair na scoilte an bhliain chéanna,
le haghaidh tráchtas baitsiléara. Déantar íomhá de cheann an tsnáithín ar
scoilt chúng. Déanann scáthán cuasach an solas comhthreomhar agus seolann sé
chuig an ngreille echelle é, a scaipeann ina lear mór ord ard forluiteach é.
Tarraingíonn priosma, a dtéann an solas tríd roimh an ngreille agus ina
diaidh, na hoird seo óna chéile trasna an bhraiteora, agus luíonn siad mar
stríocaí cuartha an fhráma ag barr an leathanaigh seo. Rinneadh na tomhais in
[Ishihara et al., JQSRT
2021](publications.html#paper-10-1016-j-jqsrt-2021-107592) leis an ionstraim
seo.

![Plean den speictriméadar echelle, tarraingthe de réir scála. Téann solas ó shnáithín optúil isteach i mbosca beag optaic cheartaitheach, gabhann sé trí scoilt agus trasna an phríomhbhosca chuig scáthán comhthreomhaithe. Ansin téann sé trí phriosma chuig an ngreille echelle, ar ais tríd an bpriosma, agus chuig scáthán fócasaithe a dhéanann íomhá de ar an gceamara.](/projects/echelle-spectrometer-gui/nifs-echelle-plan.png "An speictriméadar i bplean, de réir scála ó chomhad CAD M. Shinohara; thíos, bosca na hoptaice ceartaithí ón taobh. Tá cuaire na scáthán áibhéalaithe.")

## Díluchtú amháin, ó fhráma go speictream

San fhíseán thíos, déantar na céimeanna seo ar dhíluchtú amháin, agus púdar
bóróin ag titim isteach sa phlasma. Scarann
fráma amh an cheamara ina stríocaí cuartha, a dhíríonn agus a thagann le chéile
ina speictream amháin ó 400 go 800 nm. Ansin seinntear an speictream
calabraithe ar luas mall tríd an díluchtú, agus fásann líne an bhóróin ag
703 nm in aice le líne na hidrigine. Seasann na dathanna don tonnfhad.

[[boron-reel]]
