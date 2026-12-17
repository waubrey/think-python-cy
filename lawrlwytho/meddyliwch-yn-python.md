![Clawr: Meddyliwch yn Python](https://waubrey.github.io/think-python-cy/lawrlwytho/clawr.png)

# Meddyliwch yn Python

**Sut i Feddwl fel Gwyddonydd Cyfrifiadurol**

Cyfieithiad Cymraeg o [*Think Python*, 3ydd argraffiad](https://allendowney.github.io/ThinkPython/index.html),
gan [Allen B. Downey](https://allendowney.com). Cyfieithwyd gan Wayne Aubrey.

Hawlfraint © 2024 Allen B. Downey. Trwydded testun:
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Darllenwch y llyfr ar-lein: <https://waubrey.github.io/think-python-cy/>

## Cynnwys

- [Rhagair](#rhagair)
- [1. Rhaglennu fel ffordd o feddwl](#pennod-1)
- [2. Newidynnau a Gosodiadau](#pennod-2)
- [3. Swyddogaethau](#pennod-3)
- [4. Swyddogaethau a Rhyngwynebau](#pennod-4)
- [5. Amodau a Dychweliad](#pennod-5)
- [6. Gwerthoedd Dychwelyd](#pennod-6)
- [7. Iteriad a Chwilio](#pennod-7)
- [8. Llinynnau a Mynegiadau Rheolaidd](#pennod-8)
- [9. Rhestri](#pennod-9)
- [10. Geiriaduron](#pennod-10)
- [11. Tŵpls](#pennod-11)
- [12. Dadansoddi a Chynhyrchu Testun](#pennod-12)
- [13. Ffeiliau a Chronfeydd Data](#pennod-13)
- [14. Dosbarthiadau a Swyddogaethau](#pennod-14)
- [15. Dosbarthiadau a Dulliau](#pennod-15)
- [16. Dosbarthiadau a Gwrthrychau](#pennod-16)
- [17. Etifeddiaeth](#pennod-17)
- [18. Ychwanegion Python](#pennod-18)
- [19. Meddyliau Terfynol](#pennod-19)
- [Rhestr Termau](#rhestr-termau)


<a id="rhagair"></a>

# Rhagair


## Ar Gyfer Pwy Mae'r Llyfr Hwn?

Os ydych am ddysgu rhaglennu, rydych wedi dod i'r lle iawn. Python yw un o'r ieithoedd
rhaglennu gorau i ddechreuwyr — ac mae hefyd yn un o'r sgiliau y mae'r galw mwyaf
amdanynt.

Rydych hefyd wedi dod ar yr adeg iawn, oherwydd mae'n debyg ei bod yn haws dysgu
rhaglennu nawr nag erioed o'r blaen. Gyda chynorthwywyr rhithwir fel ChatGPT, nid oes
rhaid i chi ddysgu ar eich pen eich hun. Drwy gydol y llyfr hwn, byddaf yn awgrymu
ffyrdd y gallwch ddefnyddio'r teclynnau hyn i gyflymu eich dysgu.

Mae'r llyfr hwn yn bennaf ar gyfer pobl nad ydynt erioed wedi rhaglennu o'r blaen, a
phobl sydd â rhywfaint o brofiad mewn iaith raglennu arall. Os oes gennych brofiad
sylweddol o Python, efallai y bydd yr ychydig benodau cyntaf yn rhy araf i chi.

Un o heriau dysgu rhaglennu yw bod yn rhaid i chi ddysgu *dwy* iaith: un yw'r iaith
raglennu ei hun; y llall yw'r eirfa a ddefnyddiwn i siarad am raglenni. Os dysgwch yr
iaith raglennu yn unig, rydych yn debygol o gael problemau pan fydd angen i chi
ddehongli neges gwall, darllen dogfennaeth, siarad â pherson arall, neu ddefnyddio
cynorthwywyr rhithwir. Os ydych wedi gwneud rhywfaint o raglennu, ond heb ddysgu'r ail
iaith hon hefyd, gobeithio y bydd y llyfr hwn yn ddefnyddiol i chi.

## Nodau'r Llyfr

Wrth ysgrifennu'r llyfr hwn, ceisiais fod yn ofalus gyda'r eirfa. Rwy'n diffinio pob
term pan fydd yn ymddangos gyntaf. Ac mae rhestr termau ar ddiwedd pob pennod sy'n
adolygu'r termau a gyflwynwyd.

Ceisiais hefyd fod yn gryno. Po leiaf o ymdrech feddyliol sydd ei hangen i ddarllen y
llyfr, y mwyaf o allu fydd gennych ar gyfer rhaglennu.

Ond ni allwch ddysgu rhaglennu drwy ddarllen llyfr yn unig — mae'n rhaid i chi
ymarfer. Am y rheswm hwnnw, mae'r llyfr hwn yn cynnwys ymarferion ar ddiwedd pob
pennod lle gallwch ymarfer yr hyn rydych wedi'i ddysgu.

Os darllenwch yn ofalus a gweithio ar yr ymarferion yn gyson, byddwch yn gwneud
cynnydd. Ond fe'ch rhybuddiaf nawr — nid yw dysgu rhaglennu'n hawdd, a gall fod yn
rhwystredig hyd yn oed i raglenwyr profiadol. Wrth i ni fynd ymlaen, byddaf yn awgrymu
strategaethau i'ch helpu i ysgrifennu rhaglenni cywir a thrwsio rhai anghywir.

## Llywio Drwy'r Llyfr

Mae pob pennod yn y llyfr hwn yn adeiladu ar y rhai blaenorol, felly dylech eu darllen
mewn trefn a chymryd amser i weithio ar yr ymarferion cyn symud ymlaen.

Mae'r chwe phennod gyntaf yn cyflwyno elfennau sylfaenol fel rhifyddeg, gosodiadau amodol, a dolenni. Maent hefyd yn cyflwyno'r cysyniad pwysicaf ym maes
rhaglennu, sef swyddogaethau, a ffordd bwerus o'u defnyddio, sef
dychweliad.

Mae Penodau 7 ac 8 yn cyflwyno llinynnau — a all gynrychioli llythrennau,
geiriau, a brawddegau — ac algorithmau ar gyfer gweithio gyda nhw.

Mae Penodau 9 i 12 yn cyflwyno strwythurau data craidd Python — rhestri,
geiriaduron, a tŵpls — sy'n declynnau pwerus ar gyfer ysgrifennu
rhaglenni effeithlon. Mae Pennod 12 yn cyflwyno algorithmau ar gyfer dadansoddi testun
a chynhyrchu testun newydd ar hap. Mae algorithmau fel y rhain wrth wraidd modelau iaith fawr (LLMs), felly bydd y bennod hon yn rhoi syniad i chi o sut mae teclynnau
fel ChatGPT yn gweithio.

Mae Pennod 13 yn ymwneud â ffyrdd o storio data mewn storfa hirdymor — ffeiliau a
chronfeydd data. Fel ymarfer, gallwch ysgrifennu rhaglen sy'n chwilio system ffeiliau
ac yn dod o hyd i ffeiliau dyblyg.

Mae Penodau 14 i 17 yn cyflwyno rhaglennu gwrthrych-gyfeiriadol (OOP), sy'n ffordd o
drefnu rhaglenni a'r data y maent yn gweithio gydag ef. Mae llawer o lyfrgelloedd
Python wedi'u hysgrifennu mewn arddull wrthrych-gyfeiriadol, felly bydd y penodau hyn
yn eich helpu i ddeall eu dyluniad — a diffinio eich gwrthrychau eich hun.

Nid nod y llyfr hwn yw trafod yr iaith Python gyfan. Yn hytrach, rwy'n canolbwyntio ar
is-set o'r iaith sy'n darparu'r gallu mwyaf gyda'r nifer lleiaf o gysyniadau. Serch
hynny, mae gan Python lawer o nodweddion y gallwch eu defnyddio i ddatrys problemau
cyffredin yn effeithlon. Mae Pennod 18 yn cyflwyno rhai o'r nodweddion hyn.

Yn olaf, mae Pennod 19 yn cyflwyno fy meddyliau terfynol ac awgrymiadau ar gyfer
parhau â'ch taith raglennu.

## Beth Sy'n Newydd yn y Trydydd Argraffiad?

Dwy dechnoleg newydd a ysgogodd y newidiadau mwyaf yn yr argraffiad hwn — llyfrau
nodiadau Jupyter a chynorthwywyr rhithwir.

Mae pob pennod o'r llyfr hwn yn llyfr nodiadau Jupyter, sef dogfen sy'n cynnwys testun
cyffredin a chod. I mi, mae hynny'n ei gwneud yn haws ysgrifennu'r cod, ei brofi, a'i
gadw'n gyson â'r testun. I chi, mae'n golygu y gallwch redeg y cod, ei addasu, a
gweithio ar yr ymarferion, i gyd mewn un lle. Mae cyfarwyddiadau ar gyfer gweithio
gyda'r llyfrau nodiadau yn y bennod gyntaf.

Y newid mawr arall yw fy mod wedi ychwanegu cyngor ar weithio gyda chynorthwywyr
rhithwir fel ChatGPT a'u defnyddio i gyflymu eich dysgu. Pan gyhoeddwyd argraffiad
blaenorol y llyfr hwn yn 2016, roedd rhagflaenwyr y teclynnau hyn yn llawer llai
defnyddiol ac nid oedd y rhan fwyaf o bobl yn ymwybodol ohonynt. Nawr maent yn
declynnau safonol ym maes peirianneg meddalwedd, ac rwy'n credu y byddant yn
trawsnewid y ffordd rydym yn dysgu rhaglennu — ac yn dysgu llawer o bethau eraill
hefyd.

Cafodd y newidiadau eraill yn y llyfr eu hysgogi gan bethau roeddwn yn eu difaru am yr
ail argraffiad.

Y cyntaf yw na roddais bwyslais ar brofi meddalwedd. Roedd hynny eisoes yn ddiffyg
anffodus yn 2016, ond gyda dyfodiad cynorthwywyr rhithwir, mae profi awtomataidd wedi
dod yn bwysicach fyth. Felly mae'r argraffiad hwn yn cyflwyno teclynnau profi mwyaf
poblogaidd Python, `doctest` ac `unittest`, ac yn cynnwys sawl ymarfer lle gallwch
ymarfer gweithio gyda nhw.

Y peth arall rwy'n ei ddifaru yw bod yr ymarferion yn yr ail argraffiad yn anwastad —
roedd rhai yn fwy diddorol na'i gilydd ac roedd rhai yn rhy anodd. Gwnaeth symud i
lyfrau nodiadau Jupyter fy helpu i ddatblygu a phrofi dilyniant mwy diddorol ac
effeithiol o ymarferion.

Yn y diwygiad hwn, mae trefn y pynciau bron yr un fath, ond rwyf wedi aildrefnu rhai
o'r penodau a chywasgu dwy bennod fer yn un. Hefyd, rwyf wedi ehangu'r drafodaeth ar
linynnau i gynnwys mynegiadau rheolaidd.

Mae ambell bennod yn defnyddio graffeg crwban. Mewn argraffiadau blaenorol,
defnyddiais fodiwl `turtle` Python, ond yn anffodus nid yw'n gweithio mewn llyfrau
nodiadau Jupyter. Felly rwyf wedi ei ddisodli â modiwl crwban newydd a ddylai fod yn
haws ei ddefnyddio.

Yn olaf, ailysgrifennais gyfran sylweddol o'r testun, gan egluro mannau lle'r oedd
angen hynny a thocio mewn mannau lle nad oeddwn mor gryno ag y gallwn fod.

Rwy'n falch iawn o'r argraffiad newydd hwn — gobeithio y byddwch yn ei hoffi!

## Dechrau Arni

Ar gyfer y rhan fwyaf o ieithoedd rhaglennu, gan gynnwys Python, mae llawer o
declynnau y gallwch eu defnyddio i ysgrifennu a rhedeg rhaglenni. Gelwir y teclynnau
hyn yn amgylcheddau datblygu integredig (IDEau). Yn gyffredinol, mae dau fath o IDE:

* Mae rhai yn gweithio gyda ffeiliau sy'n cynnwys cod, felly maent yn darparu
  teclynnau ar gyfer golygu a rhedeg y ffeiliau hyn.

* Mae eraill yn gweithio'n bennaf gyda llyfrau nodiadau, sef dogfennau sy'n cynnwys
  testun a chod.

I ddechreuwyr, rwy'n argymell dechrau gydag amgylchedd datblygu llyfrau nodiadau fel
Jupyter.

Mae'r llyfrau nodiadau ar gyfer y llyfr hwn ar gael o ystorfa ar-lein yn
<https://allendowney.github.io/ThinkPython>. Sylwch mai yn Saesneg y mae'r
llyfrau nodiadau hyn.

Mae dwy ffordd o'u defnyddio:

* Gallwch lawrlwytho'r llyfrau nodiadau a'u rhedeg ar eich cyfrifiadur eich hun. Yn yr
  achos hwnnw, mae'n rhaid i chi osod Python a Jupyter, nad yw'n anodd, ond os ydych
  am ddysgu Python, gall fod yn rhwystredig treulio llawer o amser yn gosod
  meddalwedd.

* Dewis arall yw rhedeg y llyfrau nodiadau ar Colab, sef amgylchedd Jupyter sy'n rhedeg
  mewn porwr gwe, felly nid oes rhaid i chi osod unrhyw beth. Google sy'n gweithredu
  Colab, ac mae'n rhad ac am ddim i'w ddefnyddio.

Os ydych newydd ddechrau, rwy'n argymell yn gryf eich bod yn dechrau gyda Colab.

## Adnoddau i Athrawon

Os ydych yn addysgu gyda'r llyfr hwn, dyma rai adnoddau a allai fod yn ddefnyddiol i
chi.

* Gallwch ddod o hyd i lyfrau nodiadau gydag atebion i'r ymarferion yn
  <https://allendowney.github.io/ThinkPython>, ynghyd â dolenni i'r adnoddau
  ychwanegol isod.

* Mae cwisiau ar gyfer pob pennod, a chwis crynodol ar gyfer y llyfr cyfan, ar gael ar
  gais.

* Mae *Teaching and Learning with Jupyter* yn llyfr ar-lein gydag awgrymiadau ar gyfer
  defnyddio Jupyter yn effeithiol yn yr ystafell ddosbarth. Gallwch ddarllen y llyfr
  yn <https://jupyter4edu.github.io/jupyter-edu-book>.

* Un o'r ffyrdd gorau o ddefnyddio llyfrau nodiadau yw codio byw, lle mae hyfforddwr yn
  ysgrifennu cod a myfyrwyr yn dilyn yn eu llyfrau nodiadau eu hunain. I ddysgu am
  godio byw — a chael llawer o gyngor gwych arall am addysgu rhaglennu — rwy'n argymell
  yr hyfforddiant i hyfforddwyr a ddarperir gan The Carpentries, yn
  <https://carpentries.github.io/instructor-training>.

## Cydnabyddiaethau

Diolch yn fawr i Jeff Elkner, a drosodd fy llyfr Java i Python, gan roi cychwyn ar y
prosiect hwn a'm cyflwyno i'r iaith sydd, fel y digwyddodd, wedi dod yn hoff iaith i
mi. Diolch hefyd i Chris Meyers, a gyfrannodd sawl adran i *How to Think Like a
Computer Scientist*.

Diolch i'r Free Software Foundation am ddatblygu'r GNU Free Documentation License, a
helpodd i wneud fy nghydweithrediad â Jeff a Chris yn bosibl, a diolch i Creative
Commons am y drwydded rwy'n ei defnyddio nawr.

Diolch i ddatblygwyr a chynhalwyr yr iaith Python a'r llyfrgelloedd a ddefnyddiais,
gan gynnwys y modiwl graffeg Turtle; y teclynnau a ddefnyddiais i ddatblygu'r llyfr,
gan gynnwys Jupyter a JupyterBook; a'r gwasanaethau a ddefnyddiais, gan gynnwys
ChatGPT, Copilot, Colab a GitHub.

Diolch i'r golygyddion yn Lulu a weithiodd ar *How to Think Like a Computer Scientist*
a'r golygyddion yn O'Reilly Media a weithiodd ar *Think Python*.

Diolch arbennig i adolygwyr technegol yr ail argraffiad, Melissa Lewis a Luciano
Ramalho, ac adolygwyr y trydydd argraffiad, Sam Lau a Luciano Ramalho (eto!). Rwyf
hefyd yn ddiolchgar i Luciano am ddatblygu'r modiwl graffeg crwban rwy'n ei ddefnyddio
mewn sawl pennod, o'r enw `jupyturtle`.

Diolch i'r holl fyfyrwyr a weithiodd gyda fersiynau cynharach o'r llyfr hwn ac i'r holl
gyfranwyr a anfonodd gywiriadau ac awgrymiadau. Mae dros 100 o ddarllenwyr craff a
meddylgar wedi anfon awgrymiadau a chywiriadau dros yr ychydig flynyddoedd diwethaf.
Mae eu cyfraniadau, a'u brwdfrydedd dros y prosiect hwn, wedi bod yn help enfawr.

Os oes gennych awgrym neu gywiriad, anfonwch e-bost at `wayneaubrey@gmail.com`. Os
byddwch yn cynnwys o leiaf ran o'r frawddeg y mae'r gwall yn ymddangos ynddi, mae
hynny'n ei gwneud yn hawdd i mi chwilio. Mae rhifau tudalennau ac adrannau yn iawn
hefyd, ond nid ydynt cweit mor hawdd gweithio gyda nhw. Diolch!


<a id="pennod-1"></a>

# 1. Rhaglennu fel ffordd o feddwl

Nod cyntaf y llyfr hwn yw eich dysgu sut i raglennu yn Python.
Ond mae dysgu rhaglennu yn golygu dysgu ffordd newydd o feddwl, felly ail nod y llyfr
hwn yw eich helpu i feddwl fel gwyddonydd cyfrifiadurol.
Mae'r ffordd hon o feddwl yn cyfuno rhai o nodweddion gorau mathemateg, peirianneg, a
gwyddoniaeth naturiol.
Fel mathemategwyr, mae gwyddonwyr cyfrifiadurol yn defnyddio iaith ffurfiolau i
ddynodi syniadau — cyfrifiannau yn benodol.
Fel peirianwyr, maen nhw'n dylunio pethau, yn cydosod cydrannau i systemau ac yn
gwerthuso cyfaddawdau ymhlith dewisiadau amgen.
Fel gwyddonwyr, maen nhw'n arsylwi ymddygiad systemau cymhleth, yn llunio
damcaniaethau, ac yn profi rhagfynegiadau.

Byddwn yn dechrau gydag elfennau mwyaf sylfaenol rhaglennu ac yn symud ymlaen oddi
yno. Yn y bennod hon, byddwn yn gweld sut mae Python yn cynrychioli rhifau,
llythrennau, a geiriau. A byddwch yn dysgu sut i berfformio gweithrediadau rhifyddol.

Byddwch hefyd yn dechrau dysgu geirfa rhaglennu, gan gynnwys termau fel
gweithredydd, mynegiad, gwerth, a math.
Mae'r eirfa hon yn bwysig — bydd ei hangen arnoch i ddeall gweddill y llyfr, i
gyfathrebu â rhaglenwyr eraill, ac i ddefnyddio a deall cynorthwywyr rhithwir.

## Gweithredyddion Rhifyddol

Mae **gweithredydd rhifyddol** yn symbol sy'n cynrychioli cyfrifiant
rhifyddol. Er enghraifft, mae'r arwydd adio, `+`, yn perfformio adio.

```python
30 + 12
```

Yr arwydd tynnu, `-`, yw'r gweithredydd sy'n perfformio tynnu.

```python
43 - 1
```

Mae'r seren, `*`, yn perfformio lluosi.

```python
6 * 7
```

A'r blaenslaes, `/`, yn perfformio rhannu:

```python
84 / 2
```

Sylwch mai `42.0` yw canlyniad y rhaniad, nid `42`. Mae hynny oherwydd bod dau fath o
rifau yn Python:

* **cyfanrif**ion, sy'n cynrychioli rhifau heb ran ffracsiynol na degol, a
* rhifau pwynt arnawf (**real**), sy'n cynrychioli cyfanrifau a rhifau â
  phwynt degol.

Os ydych chi'n adio, tynnu, neu luosi dau gyfanrif, cyfanrif yw'r canlyniad. Ond os
ydych chi'n rhannu dau gyfanrif, rhif pwynt arnawf yw'r canlyniad. Mae Python yn
darparu gweithredydd arall, `//`, sy'n perfformio rhaniad cyfanrif. Mae canlyniad
rhaniad cyfanrif bob amser yn gyfanrif.

```python
84 // 2
```

Gelwir rhaniad cyfanrif hefyd yn "rhaniad llawr" am ei fod bob amser yn talgrynnu i
lawr (tuag at y "llawr").

```python
85 // 2
```

Yn olaf, mae'r gweithredydd `**` yn perfformio esbonyddiad; hynny yw, mae'n codi rhif
i bŵer:

```python
7 ** 2
```

Mewn rhai ieithoedd eraill, defnyddir y to bach, `^`, ar gyfer esbonyddiad, ond yn
Python mae'n weithredydd didol o'r enw XOR. Os nad ydych yn gyfarwydd â gweithredyddion
didol, gallai'r canlyniad fod yn annisgwyl:

```python
7 ^ 2
```

Ni fyddaf yn trafod gweithredyddion didol yn y llyfr hwn, ond gallwch ddarllen
amdanynt yn <http://wiki.python.org/moin/BitwiseOperators>.

## Mynegiadau

Gelwir casgliad o weithredyddion a rhifau yn **mynegiad**. Gall mynegiad
gynnwys unrhyw nifer o weithredyddion a rhifau. Er enghraifft, dyma fynegiad sy'n
cynnwys dau weithredydd.

```python
6 + 6 ** 2
```

Sylwch fod esbonyddiad yn digwydd cyn adio. Mae Python yn dilyn trefn y gweithrediadau
y gallech fod wedi'u dysgu mewn gwers fathemateg: mae esbonyddiad yn digwydd cyn
lluosi a rhannu, sy'n digwydd cyn adio a thynnu.

Yn yr enghraifft ganlynol, mae lluosi'n digwydd cyn adio.

```python
12 + 5 * 6
```

Os ydych chi am i'r adio ddigwydd yn gyntaf, gallwch ddefnyddio cromfachau.

```python
(12 + 5) * 6
```

Mae gan bob mynegiad **gwerth**. Er enghraifft, mae gan y mynegiad `6 * 7` y
gwerth `42`.

## Swyddogaethau Rhifyddol

Yn ogystal â'r gweithredyddion rhifyddol, mae Python yn darparu ychydig o
**swyddogaeth**au sy'n gweithio gyda rhifau. Er enghraifft, mae'r swyddogaeth
`round` yn cymryd rhif pwynt arnawf ac yn ei dalgrynnu i'r cyfanrif agosaf.

```python
round(42.4)
```

```python
round(42.6)
```

Mae'r swyddogaeth `abs` yn cyfrifo gwerth absoliwt rhif. Ar gyfer rhif positif, y rhif
ei hun yw'r gwerth absoliwt.

```python
abs(42)
```

Ar gyfer rhif negatif, mae'r gwerth absoliwt yn bositif.

```python
abs(-42)
```

Pan fyddwn yn defnyddio swyddogaeth fel hyn, dywedwn ein bod yn **galw** y
swyddogaeth. Mynegiad sy'n galw swyddogaeth yw **galwad swyddogaeth**.

Wrth alw swyddogaeth, mae'r cromfachau'n ofynnol. Os byddwch yn eu gadael allan,
byddwch yn cael neges wall.

> Mae'r gell ganlynol yn defnyddio `%%expect`, sef "gorchymyn hud" Jupyter sy'n golygu
> ein bod yn disgwyl i'r cod yn y gell hon gynhyrchu gwall.

```python
%%expect SyntaxError

abs 42
```

Gallwch anwybyddu llinell gyntaf y neges hon; nid yw'n cynnwys unrhyw wybodaeth sydd
angen i ni ei deall ar hyn o bryd. Y llinell nesaf yw'r cod sy'n cynnwys y gwall, gyda
to bach (`^`) oddi tano i ddangos ble darganfuwyd y gwall.

Mae'r llinell olaf yn dangos mai **gwall cystrawen** yw hwn, sy'n golygu bod
rhywbeth o'i le ar strwythur y mynegiad. Yn yr enghraifft hon, y broblem yw bod angen
cromfachau ar alwad swyddogaeth.

Gadewch i ni weld beth sy'n digwydd os byddwch yn gadael allan y cromfachau *a'r*
gwerth.

```python
abs
```

Mae enw swyddogaeth ar ei ben ei hun yn fynegiad cyfreithlon sydd â gwerth. Pan gaiff
ei arddangos, mae'r gwerth yn dangos mai swyddogaeth yw `abs`, ac mae'n cynnwys
rhywfaint o wybodaeth ychwanegol y byddaf yn ei esbonio yn ddiweddarach.

## Llinynnau

Yn ogystal â rhifau, gall Python hefyd gynrychioli dilyniannau o lythrennau, a elwir
yn **llinyn**nau am fod y llythrennau wedi'u llinynnu gyda'i gilydd fel
gleiniau ar gadwyn. I ysgrifennu llinyn, gallwn roi dilyniant o lythrennau y tu mewn i
ddyfynodau syth.

```python
'Hello'
```

Mae hefyd yn gyfreithlon defnyddio dyfynodau dwbl.

```python
"world"
```

Mae dyfynodau dwbl yn ei gwneud hi'n hawdd ysgrifennu llinyn sy'n cynnwys collnod, sef
yr un symbol â dyfynnod syth.

```python
"it's a small "
```

Gall llinynnau hefyd gynnwys bylchau, atalnodi, a digidau.

```python
'Well, '
```

Mae'r gweithredydd `+` yn gweithio gyda llinynnau; mae'n cydio dau linyn yn un llinyn
sengl, a elwir yn **cydgatenu**.

```python
'Well, ' + "it's a small " + 'world.'
```

Mae'r gweithredydd `*` hefyd yn gweithio gyda llinynnau; mae'n gwneud sawl copi o
linyn ac yn eu cydgatenu.

```python
'Spam, ' * 4
```

Nid yw'r gweithredyddion rhifyddol eraill yn gweithio gyda llinynnau.

Mae Python yn darparu swyddogaeth o'r enw `len` sy'n cyfrifo hyd llinyn.

```python
len('Spam')
```

Sylwch fod `len` yn cyfrif y llythrennau rhwng y dyfynodau, ond nid y dyfynodau.

Wrth greu llinyn, gwnewch yn siŵr eich bod yn defnyddio dyfynodau syth. Mae'r dyfynnod
ôl, a elwir hefyd yn facryn, yn achosi gwall cystrawen.

```python
%%expect SyntaxError

`Hello`
```

Mae dyfynodau clyfar, a elwir hefyd yn ddyfynodau cyrliog, hefyd yn anghyfreithlon.

```python
%%expect SyntaxError

‘Hello’
```

## Gwerthoedd a Mathau

Hyd yn hyn rydym wedi gweld tri math o werth:

* mae `2` yn gyfanrif,
* mae `42.0` yn rif pwynt arnawf, a
* mae `'Hello'` yn llinyn.

Gelwir math o werth yn **math**. Mae gan bob gwerth fath — neu weithiau
dywedwn ei fod yn "perthyn i" fath.

Mae Python yn darparu swyddogaeth o'r enw `type` sy'n dweud wrthych fath unrhyw
werth. `int` yw math cyfanrif.

```python
type(2)
```

`float` yw math rhif pwynt arnawf.

```python
type(42.0)
```

A `str` yw math llinyn.

```python
type('Hello, World!')
```

Gellir defnyddio'r mathau `int`, `float`, a `str` fel swyddogaethau. Er enghraifft,
gall `int` gymryd rhif pwynt arnawf a'i drosi'n gyfanrif (gan dalgrynnu i lawr bob
amser).

```python
int(42.9)
```

A gall `float` drosi cyfanrif yn werth pwynt arnawf.

```python
float(42)
```

Nawr, dyma rywbeth a allai fod yn ddryslyd. Beth gewch chi os rhowch ddilyniant o
ddigidau mewn dyfynodau?

```python
'126'
```

Mae'n edrych fel rhif, ond mewn gwirionedd mae'n llinyn.

```python
type('126')
```

Os ceisiwch ei ddefnyddio fel rhif, efallai y cewch wall.

```python
%%expect TypeError

'126' / 3
```

Mae'r enghraifft hon yn cynhyrchu `TypeError`, sy'n golygu bod gan y gwerthoedd yn y
mynegiad, a elwir yn **gweithredyn**nau, y math anghywir. Mae'r neges wall yn
dangos nad yw'r gweithredydd `/` yn cefnogi mathau'r gwerthoedd hyn, sef `str` a
`int`.

Os oes gennych linyn sy'n cynnwys digidau, gallwch ddefnyddio `int` i'w drosi'n
gyfanrif.

```python
int('126') / 3
```

Os oes gennych linyn sy'n cynnwys digidau a phwynt degol, gallwch ddefnyddio `float`
i'w drosi'n rif pwynt arnawf.

```python
float('12.6')
```

Wrth ysgrifennu cyfanrif mawr, efallai y cewch eich temtio i ddefnyddio atalnodau
rhwng grwpiau o ddigidau, fel yn `1,000,000`. Mae hwn yn fynegiad cyfreithlon yn
Python, ond nid cyfanrif yw'r canlyniad.

```python
1,000,000
```

Mae Python yn dehongli `1,000,000` fel dilyniant o gyfanrifau wedi'u gwahanu gan
atalnodau. Byddwn yn dysgu mwy am y math hwn o ddilyniant yn ddiweddarach.

Gallwch ddefnyddio tanlinellau i wneud rhifau mawr yn haws eu darllen.

```python
1_000_000
```

## Ieithoedd Ffurfiol a Naturiol

**iaith naturiol**au yw'r ieithoedd y mae pobl yn eu siarad, fel Saesneg,
Sbaeneg, a Ffrangeg. Ni chawsant eu dylunio gan bobl; fe wnaethant esblygu'n naturiol.

Mae **iaith ffurfiol**au yn ieithoedd a ddyluniwyd gan bobl ar gyfer
cymwysiadau penodol. Er enghraifft, mae'r nodiant a ddefnyddir gan fathemategwyr yn
iaith ffurfiol sy'n arbennig o dda am ddynodi perthnasoedd rhwng rhifau a symbolau. Yn
yr un modd, mae ieithoedd rhaglennu yn ieithoedd ffurfiol sydd wedi'u dylunio i fynegi
cyfrifiannau.

Er bod gan ieithoedd ffurfiol a naturiol rai nodweddion yn gyffredin, mae
gwahaniaethau pwysig:

* **Amwysedd**: Mae ieithoedd naturiol yn llawn amwysedd, y mae pobl yn ymdopi ag ef
  drwy ddefnyddio cliwiau cyd-destunol a gwybodaeth arall. Dyluniwyd ieithoedd
  ffurfiol i fod bron neu'n gyfan gwbl ddiamwys, sy'n golygu bod gan unrhyw raglen un
  ystyr yn union, waeth beth fo'r cyd-destun.

* **Gormodedd**: Er mwyn gwneud iawn am amwysedd a lleihau camddealltwriaeth, mae
  ieithoedd naturiol yn defnyddio gormodedd. O ganlyniad, maent yn aml yn eiriog. Mae
  ieithoedd ffurfiol yn llai gormodol ac yn fwy cryno.

* **Llythrennoldeb**: Mae ieithoedd naturiol yn llawn idiomau a throsiadau. Mae
  ieithoedd ffurfiol yn golygu'n union yr hyn y maent yn ei ddweud.

Am ein bod i gyd yn tyfu i fyny yn siarad ieithoedd naturiol, mae weithiau'n anodd
addasu i ieithoedd ffurfiol. Mae ieithoedd ffurfiol yn fwy dwys nag ieithoedd
naturiol, felly mae'n cymryd mwy o amser i'w darllen. Hefyd, mae'r strwythur yn
bwysig, felly nid yw bob amser orau darllen o'r brig i'r gwaelod, o'r chwith i'r
dde. Yn olaf, mae'r manylion yn bwysig. Gall gwallau bach mewn sillafu ac atalnodi, y
gallwch ddianc â nhw mewn ieithoedd naturiol, wneud gwahaniaeth mawr mewn iaith
ffurfiol.

## Dadnamu

Mae rhaglenwyr yn gwneud camgymeriadau. Am resymau mympwyol, gelwir gwallau rhaglennu
yn **nam**au a gelwir y broses o'u holrhain yn **dadnamu**.

Mae rhaglennu, ac yn enwedig dadnamu, weithiau'n codi teimladau cryf. Os ydych yn cael
trafferth gyda nam anodd, efallai y byddwch yn teimlo'n ddig, yn drist, neu'n
chwithig.

Gallai paratoi ar gyfer yr adweithiau hyn eich helpu i ymdopi â nhw. Un dull yw
meddwl am y cyfrifiadur fel cyflogai â chryfderau penodol, fel cyflymder a chywirdeb,
a gwendidau penodol, fel diffyg empathi ac anallu i amgyffred y darlun mawr.

Eich swydd chi yw bod yn rheolwr da: dod o hyd i ffyrdd o fanteisio ar y cryfderau a
lliniaru'r gwendidau. A dod o hyd i ffyrdd o ddefnyddio'ch teimladau i ymgysylltu â'r
broblem, heb adael i'ch adweithiau ymyrryd â'ch gallu i weithio'n effeithiol.

Gall dysgu dadnamu fod yn rhwystredig, ond mae'n sgil gwerthfawr sy'n ddefnyddiol ar
gyfer llawer o weithgareddau y tu hwnt i raglennu. Ar ddiwedd pob pennod mae adran,
fel hon, gyda awgrymiadau ar gyfer dadnamu. Gobeithio y byddan nhw'n helpu!

## Rhestr Termau'r Bennod

**gweithredydd rhifyddol:**
Symbol, fel `+` a `*`, sy'n dynodi gweithrediad rhifyddol fel adio neu luosi.

**cyfanrif:**
Math sy'n cynrychioli rhifau heb ran ffracsiynol na degol.

**pwynt arnawf (real):**
Math sy'n cynrychioli cyfanrifau a rhifau â rhannau degol.

**rhaniad cyfanrif:**
Gweithredydd, `//`, sy'n rhannu dau rif ac yn talgrynnu i lawr i gyfanrif.

**mynegiad:**
Cyfuniad o newidynnau, gwerthoedd, a gweithredyddion.

**gwerth:**
Cyfanrif, rhif pwynt arnawf, neu linyn — neu un o fathau eraill o werthoedd y byddwn
yn eu gweld yn ddiweddarach.

**swyddogaeth:**
Dilyniant o osodiadau sydd ag enw ac sy'n perfformio rhyw weithrediad defnyddiol. Gall
swyddogaethau gymryd dadleuon neu beidio, a gallant gynhyrchu canlyniad neu beidio.

**galwad swyddogaeth:**
Mynegiad — neu ran o fynegiad — sy'n rhedeg swyddogaeth. Mae'n cynnwys enw'r
swyddogaeth wedi'i ddilyn gan restr o ddadleuon mewn cromfachau.

**gwall cystrawen:**
Gwall mewn rhaglen sy'n ei gwneud hi'n amhosibl ei dosrannu — ac felly'n amhosibl ei
rhedeg.

**llinyn:**
Math sy'n cynrychioli dilyniannau o nodau.

**cydgatenu:**
Cydio dau linyn ben-wrth-ben.

**math:**
Categori o werthoedd. Y mathau rydym wedi'u gweld hyd yn hyn yw cyfanrifau (math
`int`), rhifau pwynt arnawf (math `float`), a llinynnau (math `str`).

**gweithredyn:**
Un o'r gwerthoedd y mae gweithredydd yn gweithredu arno.

**iaith naturiol:**
Unrhyw un o'r ieithoedd y mae pobl yn eu siarad sydd wedi esblygu'n naturiol.

**iaith ffurfiol:**
Unrhyw un o'r ieithoedd y mae pobl wedi'u dylunio at ddibenion penodol, fel
cynrychioli syniadau mathemategol neu raglenni cyfrifiadurol. Mae pob iaith raglennu
yn iaith ffurfiol.

**nam:**
Gwall mewn rhaglen.

**dadnamu:**
Y broses o ddod o hyd i wallau a'u cywiro.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Wrth i chi weithio drwy'r llyfr hwn, mae sawl ffordd y gallwch ddefnyddio
cynorthwyydd rhithwir neu sgwrsfot i'ch helpu i ddysgu.

* Os ydych am ddysgu mwy am bwnc yn y bennod, neu os nad yw rhywbeth yn glir, gallwch
  ofyn am esboniad.
* Os ydych yn cael trafferth gydag unrhyw un o'r ymarferion, gallwch ofyn am help.

Ym mhob pennod, byddaf yn awgrymu ymarferion y gallwch eu gwneud gyda chynorthwyydd
rhithwir, ond rwy'n eich annog i roi cynnig ar bethau ar eich pen eich hun a gweld
beth sy'n gweithio i chi.

Dyma rai pynciau y gallech ofyn amdanynt i gynorthwyydd rhithwir:

* Yn gynharach soniais am weithredyddion didol ond ni wnes i esbonio pam mai 5 yw
  gwerth `7 ^ 2`. Ceisiwch ofyn "Beth yw'r gweithredyddion didol yn Python?" neu "Beth
  yw gwerth `7 XOR 2`?"
* Soniais hefyd am y drefn gweithredu. Am fwy o fanylion, gofynnwch "Beth yw'r drefn
  gweithredu yn Python?"
* Gall y swyddogaeth `round`, a ddefnyddiwyd gennym i dalgrynnu rhif pwynt arnawf i'r
  cyfanrif agosaf, gymryd ail ddadl. Ceisiwch ofyn "Beth yw dadleuon y swyddogaeth
  round?" neu "Sut rwy'n talgrynnu pi i dri lle degol?"
* Mae un gweithredydd rhifyddol arall na soniais amdano; ceisiwch ofyn "Beth yw'r
  gweithredydd modwlws yn Python?"

Mae'r rhan fwyaf o gynorthwywyr rhithwir yn gwybod am Python, felly maen nhw'n ateb
cwestiynau fel hyn yn weddol ddibynadwy. Ond cofiwch fod y teclynnau hyn yn gwneud
camgymeriadau. Os cewch chi god gan sgwrsfot, profwch ef!

### Ymarfer

Efallai eich bod yn meddwl tybed beth mae `round` yn ei wneud os yw rhif yn gorffen
mewn `0.5`. Yr ateb yw ei fod weithiau'n talgrynnu i fyny ac weithiau i lawr. Rhowch
gynnig ar yr enghreifftiau hyn a gweld a allwch ddarganfod pa reol y mae'n ei dilyn.

```python
round(42.5)
```

```python
round(43.5)
```

Os ydych yn chwilfrydig, gofynnwch i gynorthwyydd rhithwir, "Os yw rhif yn gorffen
mewn 0.5, a yw Python yn talgrynnu i fyny neu i lawr?"

### Ymarfer

Pan fyddwch yn dysgu am nodwedd newydd, dylech roi cynnig arni a gwneud camgymeriadau'n
fwriadol. Fel hyn, byddwch yn dysgu'r negeseuon gwall, a phan welwch nhw eto, byddwch
yn gwybod beth maen nhw'n ei olygu. Mae'n well gwneud camgymeriadau nawr ac yn
fwriadol na wedyn ac yn ddamweiniol.

1. Gallwch ddefnyddio arwydd minws i wneud rhif negatif fel `-2`. Beth sy'n digwydd os
   rhowch arwydd positif o flaen rhif? Beth am `2++2`?

2. Beth sy'n digwydd os oes gennych ddau werth heb weithredydd rhyngddynt, fel `4 2`?

3. Os galwch swyddogaeth fel `round(42.5)`, beth sy'n digwydd os gadewch allan un neu'r
   ddwy gromfach?

### Ymarfer

Cofiwch fod gan bob mynegiad werth, bod gan bob gwerth fath, a gallwn ddefnyddio'r
swyddogaeth `type` i ddarganfod math unrhyw werth.

Beth yw math gwerth y mynegiadau canlynol? Gwnewch eich dyfaliad gorau ar gyfer pob
un, ac yna defnyddiwch `type` i ddarganfod.

* `765`
* `2.718`
* `'2 pi'`
* `abs(-7)`
* `abs(-7.0)`
* `abs`
* `int`
* `type`

### Ymarfer

Mae'r cwestiynau canlynol yn rhoi cyfle i chi ymarfer ysgrifennu mynegiadau
rhifyddol.

1. Faint o eiliadau sydd mewn 42 munud 42 eiliad?

2. Faint o filltiroedd sydd mewn 10 cilometr? Awgrym: mae 1.61 cilometr mewn milltir.

3. Os rhedwch ras 10 cilometr mewn 42 munud 42 eiliad, beth yw eich cyflymder
   cyfartalog mewn eiliadau y filltir?

4. Beth yw eich cyflymder cyfartalog mewn munudau ac eiliadau y filltir?

5. Beth yw eich cyflymder cyfartalog mewn milltiroedd yr awr?

Os ydych eisoes yn gwybod am newidynnau, gallwch eu defnyddio ar gyfer yr ymarfer
hwn. Os nad ydych, gallwch wneud yr ymarfer heb eu defnyddio — ac yna byddwn yn eu
gweld yn y bennod nesaf.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```


<a id="pennod-2"></a>

# 2. Newidynnau a Gosodiadau

Yn y bennod flaenorol, defnyddiom weithredyddion i ysgrifennu mynegiadau sy'n
perfformio cyfrifiannau rhifyddol.

Yn y bennod hon, byddwch yn dysgu am newidynnau a gosodiadau, y gosodiad `import`,
a'r swyddogaeth `print`. A byddaf yn cyflwyno rhagor o'r eirfa a ddefnyddiwn i siarad
am raglenni, gan gynnwys "dadl" a "modiwl".

## Newidynnau

Mae **newidyn** yn enw sy'n cyfeirio at werth. I greu newidyn, gallwn
ysgrifennu **gosodiad neilltuad** fel hyn.

```python
n = 17
```

Mae gan osodiad neilltuad dri rhan: enw'r newidyn ar y chwith, y gweithredydd
hafal, `=`, a mynegiad ar y dde. Yn yr enghraifft hon, cyfanrif yw'r mynegiad. Yn
yr enghraifft ganlynol, rhif pwynt arnawf yw'r mynegiad.

```python
pi = 3.141592653589793
```

Ac yn yr enghraifft ganlynol, llinyn yw'r mynegiad.

```python
message = 'And now for something completely different'
```

Pan fyddwch yn rhedeg gosodiad neilltuad, nid oes allbwn. Mae Python yn creu'r
newidyn ac yn rhoi gwerth iddo, ond nid oes gan y gosodiad neilltuad unrhyw effaith
weladwy. Fodd bynnag, ar ôl creu newidyn, gallwch ei ddefnyddio fel mynegiad. Felly
gallwn ddangos gwerth `message` fel hyn:

```python
message
```

Gallwch hefyd ddefnyddio newidyn fel rhan o fynegiad gyda gweithredyddion rhifyddol.

```python
n + 25
```

```python
2 * pi
```

A gallwch ddefnyddio newidyn wrth alw swyddogaeth.

```python
round(pi)
```

```python
len(message)
```

## Diagramau Cyflwr

Ffordd gyffredin o gynrychioli newidynnau ar bapur yw ysgrifennu'r enw gyda saeth
yn pwyntio at ei werth.

```python
import math

from diagram import make_binding, Frame

binding = make_binding("message", 'And now for something completely different')
binding2 = make_binding("n", 17)
binding3 = make_binding("pi", 3.141592653589793)

frame = Frame([binding2, binding3, binding])
```

```python
from diagram import diagram, adjust


width, height, x, y = [3.62, 1.01, 0.6, 0.76]
ax = diagram(width, height)
bbox = frame.draw(ax, x, y, dy=-0.25)
# adjust(x, y, bbox)
```

Gelwir y math hwn o ffigur yn **diagram cyflwr** am ei fod yn dangos pa
gyflwr y mae pob un o'r newidynnau ynddo (meddyliwch amdano fel cyflwr meddwl y
newidyn). Byddwn yn defnyddio diagramau cyflwr drwy'r llyfr i gynrychioli model o
sut mae Python yn storio newidynnau a'u gwerthoedd.

## Enwau Newidynnau

Gall enwau newidynnau fod mor hir ag y mynnwch. Gallant gynnwys llythrennau a
rhifau, ond ni allant ddechrau gyda rhif. Mae'n gyfreithlon defnyddio priflythrennau,
ond mae'n gonfensiynol defnyddio dim ond llythrennau bach ar gyfer enwau newidynnau.

Yr unig atalnodi a all ymddangos mewn enw newidyn yw'r cymeriad tanlinell, `_`. Fe'i
defnyddir yn aml mewn enwau gyda sawl gair, fel `your_name` neu
`airspeed_of_unladen_swallow`.

Os rhowch enw anghyfreithlon i newidyn, cewch wall cystrawen. Mae'r enw `million!`
yn anghyfreithlon am ei fod yn cynnwys atalnodi.

```python
%%expect SyntaxError

million! = 1000000
```

Mae `76trombones` yn anghyfreithlon am ei fod yn dechrau gyda rhif.

```python
%%expect SyntaxError

76trombones = 'big parade'
```

Mae `class` hefyd yn anghyfreithlon, ond efallai nad yw'n amlwg pam.

```python
%%expect SyntaxError

class = 'Self-Defence Against Fresh Fruit'
```

Mae'n ymddangos bod `class` yn **allweddair**, sef gair arbennig a
ddefnyddir i nodi strwythur rhaglen. Ni ellir defnyddio allweddeiriau fel enwau
newidynnau.

Dyma restr gyflawn o allweddeiriau Python:

```
False      await      else       import     pass
None       break      except     in         raise
True       class      finally    is         return
and        continue   for        lambda     try
as         def        from       nonlocal   while
assert     del        global     not        with
async      elif       if         or         yield
```

```python
from keyword import kwlist

len(kwlist)
```

Does dim angen i chi gofio'r rhestr hon ar y cof. Yn y rhan fwyaf o amgylcheddau
datblygu, dangosir allweddeiriau mewn lliw gwahanol; os ceisiwch ddefnyddio un fel
enw newidyn, byddwch yn gwybod.

## Y Gosodiad Import

Er mwyn defnyddio rhai nodweddion Python, mae'n rhaid i chi eu **mewnforio**. Er
enghraifft, mae'r gosodiad canlynol yn mewnforio'r modiwl `math`.

```python
import math
```

Mae **modiwl** yn gasgliad o newidynnau a swyddogaethau. Mae'r modiwl math
yn darparu newidyn o'r enw `pi` sy'n cynnwys gwerth y cysonyn mathemategol a
ddynodir $\pi$. Gallwn ddangos ei werth fel hyn.

```python
math.pi
```

I ddefnyddio newidyn mewn modiwl, mae'n rhaid i chi ddefnyddio'r **gweithredydd dot**
(`.`) rhwng enw'r modiwl ac enw'r newidyn.

Mae'r modiwl math hefyd yn cynnwys swyddogaethau. Er enghraifft, mae `sqrt` yn
cyfrifo ail isradd.

```python
math.sqrt(25)
```

Ac mae `pow` yn codi un rhif i bŵer ail rif.

```python
math.pow(5, 2)
```

Erbyn hyn rydym wedi gweld dwy ffordd o godi rhif i bŵer: gallwn ddefnyddio'r
swyddogaeth `math.pow` neu'r gweithredydd esbonyddiad, `**`. Mae'r ddau'n iawn, ond
defnyddir y gweithredydd yn amlach na'r swyddogaeth.

## Mynegiadau a Gosodiadau

Hyd yn hyn, rydym wedi gweld rhai mathau o fynegiadau. Gall mynegiad fod yn werth
sengl, fel cyfanrif, rhif pwynt arnawf, neu linyn. Gall hefyd fod yn gasgliad o
werthoedd a gweithredyddion. A gall gynnwys enwau newidynnau a galwadau swyddogaeth. Dyma fynegiad sy'n cynnwys sawl un o'r elfennau hyn.

```python
19 + n + round(math.pi) * 2
```

Rydym hefyd wedi gweld rhai mathau o osodiadau. Mae **gosodiad** yn uned o
god sydd ag effaith, ond dim gwerth. Er enghraifft, mae gosodiad neilltuad yn creu
newidyn ac yn rhoi gwerth iddo, ond nid oes gan y gosodiad ei hun werth.

```python
n = 17
```

Yn yr un modd, mae gan osodiad mewnforio effaith — mae'n mewnforio modiwl fel y
gallwn ddefnyddio'r newidynnau a'r swyddogaethau y mae'n eu cynnwys — ond nid oes
ganddo unrhyw effaith weladwy.

```python
import math
```

Gelwir cyfrifo gwerth mynegiad yn **gwerthuso**. Gelwir rhedeg gosodiad yn
**cyflawniad**.

## Y Swyddogaeth print

Pan fyddwch yn gwerthuso mynegiad, dangosir y canlyniad.

```python
n + 1
```

Ond os byddwch yn gwerthuso mwy nag un mynegiad, dim ond gwerth yr olaf a
ddangosir.

```python
n + 2
n + 3
```

I ddangos mwy nag un gwerth, gallwch ddefnyddio'r swyddogaeth `print`.

```python
print(n+2)
print(n+3)
```

Mae hefyd yn gweithio gyda rhifau pwynt arnawf a llinynnau.

```python
print('The value of pi is approximately')
print(math.pi)
```

Gallwch hefyd ddefnyddio dilyniant o fynegiadau wedi'u gwahanu gan atalnodau.

```python
print('The value of pi is approximately', math.pi)
```

Sylwch fod y swyddogaeth `print` yn rhoi bwlch rhwng y gwerthoedd.

## Dadleuon

Pan fyddwch yn galw swyddogaeth, gelwir y mynegiad mewn cromfachau yn
**dadl**. Fel arfer byddwn yn esbonio pam, ond yn yr achos hwn nid oes gan
ystyr technegol y term bron ddim i'w wneud ag ystyr cyffredin y gair, felly ni wnaf
hyd yn oed geisio.

Mae rhai o'r swyddogaethau rydym wedi'u gweld hyd yn hyn yn cymryd dim ond un ddadl,
fel `int`.

```python
int('101')
```

Mae rhai'n cymryd dwy, fel `math.pow`.

```python
math.pow(5, 2)
```

Gall rhai gymryd dadleuon ychwanegol sy'n ddewisol. Er enghraifft, gall `int`
gymryd ail ddadl sy'n nodi sail y rhif.

```python
int('101', 2)
```

Mae'r dilyniant o ddigidau `101` yn sail 2 yn cynrychioli'r rhif 5 yn sail 10.

Mae `round` hefyd yn cymryd ail ddadl ddewisol, sef nifer y lleoedd degol i
dalgrynnu iddynt.

```python
round(math.pi, 3)
```

Gall rhai swyddogaethau gymryd unrhyw nifer o ddadleuon, fel `print`.

```python
print('Any', 'number', 'of', 'arguments')
```

Os galwch swyddogaeth a darparu gormod o ddadleuon, mae hynny'n `TypeError`.

```python
%%expect TypeError

float('123.0', 2)
```

Os darparwch rhy ychydig o ddadleuon, mae hynny hefyd yn `TypeError`.

```python
%%expect TypeError

math.pow(2)
```

Ac os darparwch ddadl gyda math na all y swyddogaeth ei thrin, mae hynny'n
`TypeError`, hefyd.

```python
%%expect TypeError

math.sqrt('123')
```

Gall y math hwn o wirio fod yn flinderus pan fyddwch yn dechrau, ond mae'n eich
helpu i ganfod a chywiro gwallau.

## Sylwadau

Wrth i raglenni fynd yn fwy ac yn fwy cymhleth, maent yn mynd yn anoddach eu
darllen. Mae ieithoedd ffurfiol yn ddwys, ac mae'n aml yn anodd edrych ar ddarn o
god a chanfod beth mae'n ei wneud a pham.

Am y rheswm hwn, mae'n syniad da ychwanegu nodiadau at eich rhaglenni i esbonio mewn
iaith naturiol beth mae'r rhaglen yn ei wneud. Gelwir y nodiadau hyn yn
**sylwad**au, ac maent yn dechrau gyda'r symbol `#`.

```python
# nifer yr eiliadau mewn 42:42
seconds = 42 * 60 + 42
```

Yn yr achos hwn, mae'r sylwad yn ymddangos ar linell ar ei phen ei hun. Gallwch
hefyd roi sylwadau ar ddiwedd llinell:

```python
miles = 10 / 1.61     # 10 cilomedr mewn milltiroedd
```

Anwybyddir popeth o'r `#` i ddiwedd y llinell — nid oes ganddo unrhyw effaith ar
gyflawniad y rhaglen.

Mae sylwadau fwyaf defnyddiol pan fyddant yn dogfennu nodweddion nad ydynt yn
amlwg yn y cod. Mae'n rhesymol tybio y gall y darllenydd ddarganfod *beth* mae'r
cod yn ei wneud; mae'n fwy defnyddiol esbonio *pam*.

Mae'r sylwad hwn yn ddiangen gyda'r cod ac yn ddiwerth:

```python
v = 8     # neilltuo 8 i v
```

Mae'r sylwad hwn yn cynnwys gwybodaeth ddefnyddiol nad yw yn y cod:

```python
v = 8     # cyflymder mewn milltiroedd yr awr
```

Gall enwau newidynnau da leihau'r angen am sylwadau, ond gall enwau hir wneud
mynegiadau cymhleth yn anodd eu darllen, felly mae cyfaddawd.

## Dadnamu

Gall tri math o wallau ddigwydd mewn rhaglen: gwallau cystrawen, gwallau rhedeg, a
gwallau semantig. Mae'n ddefnyddiol gwahaniaethu rhyngddynt er mwyn eu holrhain yn
gyflymach.

* **Gwall cystrawen**: Mae "cystrawen" yn cyfeirio at strwythur rhaglen a'r
  rheolau ynghylch y strwythur hwnnw. Os oes gwall cystrawen yn unrhyw le yn eich
  rhaglen, nid yw Python yn rhedeg y rhaglen. Mae'n dangos neges wall ar unwaith.

* **Gwall rhedeg**: Os nad oes gwallau cystrawen yn eich rhaglen, gall ddechrau
  rhedeg. Ond os aiff rhywbeth o'i le, mae Python yn dangos neges wall ac yn
  stopio. Gelwir y math hwn o wall yn **gwall rhedeg**. Fe'i gelwir hefyd
  yn **eithriad**, am ei fod yn dangos bod rhywbeth eithriadol wedi
  digwydd.

* **Gwall semantig**: Y trydydd math o wall yw "semantig", sy'n golygu'n ymwneud
  ag ystyr. Os oes **gwall semantig** yn eich rhaglen, mae'n rhedeg heb
  gynhyrchu negeseuon gwall, ond nid yw'n gwneud yr hyn a fwriadwyd gennych. Gall
  fod yn anodd adnabod gwallau semantig am ei bod yn ofynnol i chi weithio'n ôl
  drwy edrych ar allbwn y rhaglen a cheisio darganfod beth mae'n ei wneud.

Fel rydym wedi gweld, mae enw newidyn anghyfreithlon yn wall cystrawen.

```python
%%expect SyntaxError

million! = 1000000
```

Os defnyddiwch weithredydd gyda math nad yw'n ei gefnogi, mae hynny'n wall rhedeg.

```python
%%expect TypeError

'126' / 3
```

Yn olaf, dyma enghraifft o wall semantig. Tybiwch ein bod am gyfrifo cyfartaledd `1`
a `3`, ond ein bod yn anghofio am drefn y gweithrediadau ac yn ysgrifennu hyn:

```python
1 + 3 / 2
```

Pan gaiff y mynegiad hwn ei werthuso, nid yw'n cynhyrchu neges wall, felly nid oes
gwall cystrawen na gwall rhedeg. Ond nid cyfartaledd `1` a `3` yw'r canlyniad,
felly nid yw'r rhaglen yn gywir. Mae hwn yn wall semantig am fod y rhaglen yn
rhedeg ond nid yw'n gwneud yr hyn a fwriadwyd.

## Rhestr Termau'r Bennod

**newidyn:**
Enw sy'n cyfeirio at werth.

**gosodiad neilltuad:**
Gosodiad sy'n neilltuo gwerth i newidyn.

**diagram cyflwr:**
Cynrychiolaeth graffigol o set o newidynnau a'r gwerthoedd y maent yn cyfeirio
atynt.

**allweddair:**
Gair arbennig a ddefnyddir i nodi strwythur rhaglen.

**gosodiad mewnforio:**
Gosodiad sy'n darllen ffeil modiwl fel y gallwn ddefnyddio'r newidynnau a'r
swyddogaethau y mae'n eu cynnwys.

**modiwl:**
Ffeil sy'n cynnwys cod Python, gan gynnwys diffiniadau swyddogaeth ac weithiau
osodiadau eraill.

**gweithredydd dot:**
Y gweithredydd, `.`, a ddefnyddir i gyrchu swyddogaeth mewn modiwl arall drwy nodi
enw'r modiwl wedi'i ddilyn gan ddot ac enw'r swyddogaeth.

**gwerthuso:**
Perfformio'r gweithrediadau mewn mynegiad er mwyn cyfrifo gwerth.

**gosodiad:**
Un neu fwy o linellau cod sy'n cynrychioli gorchymyn neu weithred.

**cyflawniad:**
Rhedeg gosodiad a gwneud yr hyn y mae'n ei ddweud.

**dadl:**
Gwerth a ddarperir i swyddogaeth pan gaiff ei galw.

**sylwad:**
Testun wedi'i gynnwys mewn rhaglen sy'n rhoi gwybodaeth am y rhaglen ond nad oes
ganddo effaith ar ei chyflawniad.

**gwall rhedeg:**
Gwall sy'n achosi i raglen ddangos neges wall a therfynu.

**eithriad:**
Gwall a ganfyddir tra bo'r rhaglen yn rhedeg.

**gwall semantig:**
Gwall sy'n achosi i raglen wneud y peth anghywir, ond heb ddangos neges wall.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Unwaith eto, rwy'n eich annog i ddefnyddio cynorthwyydd rhithwir i ddysgu mwy am
unrhyw un o bynciau'r bennod hon.

Os ydych yn chwilfrydig am unrhyw un o'r allweddeiriau a restrais, gallech ofyn
"Pam mae class yn allweddair?" neu "Pam na all enwau newidynnau fod yn
allweddeiriau?"

Efallai eich bod wedi sylwi nad yw `int`, `float`, a `str` yn allweddeiriau Python.
Maent yn newidynnau sy'n cynrychioli mathau, a gellir eu defnyddio fel
swyddogaethau. Felly mae'n *gyfreithlon* cael newidyn neu swyddogaeth gydag un o'r
enwau hynny, ond fe'i hanghymeradwyir yn gryf. Gofynnwch i gynorthwyydd "Pam mae'n
ddrwg defnyddio int, float, a str fel enwau newidynnau?"

Gofynnwch hefyd, "Beth yw'r swyddogaethau cynhenid yn Python?" Os ydych yn
chwilfrydig am unrhyw un ohonynt, gofynnwch am ragor o wybodaeth.

Yn y bennod hon fe wnaethom fewnforio'r modiwl `math` a defnyddio rhai o'r
newidynnau a'r swyddogaethau y mae'n eu darparu. Gofynnwch i gynorthwyydd, "Pa
newidynnau a swyddogaethau sydd yn y modiwl math?" a "Heblaw math, pa fodiwlau a
ystyrir yn graidd Python?"

### Ymarfer

Gan ailadrodd fy nghyngor o'r bennod flaenorol, bob tro y dysgwch nodwedd newydd,
dylech wneud camgymeriadau'n fwriadol i weld beth sy'n mynd o'i le.

* Rydym wedi gweld bod `n = 17` yn gyfreithlon. Beth am `17 = n`?

* Beth am `x = y = 1`?

* Mewn rhai ieithoedd mae pob gosodiad yn gorffen gydag hanner colon (`;`). Beth
  sy'n digwydd os rhowch hanner colon ar ddiwedd gosodiad Python?

* Beth os rhowch atalnod llawn ar ddiwedd gosodiad?

* Beth sy'n digwydd os sillafwch enw modiwl yn anghywir a cheisio mewnforio
  `maath`?

### Ymarfer

Ymarferwch ddefnyddio dehonglydd Python fel cyfrifiannell:

**Rhan 1.** Cyfaint sffêr gyda radiws $r$ yw $\frac{4}{3} \pi r^3$. Beth yw cyfaint
sffêr gyda radiws 5? Dechreuwch gyda newidyn o'r enw `radius` ac yna neilltuwch y
canlyniad i newidyn o'r enw `volume`. Dangoswch y canlyniad. Ychwanegwch sylwadau i
nodi bod `radius` mewn centimetrau a `volume` mewn centimetrau ciwbig.

```python
# Ateb yma
```

**Rhan 2.** Mae rheol o drigonometreg yn dweud, ar gyfer unrhyw werth o $x$, fod
$(\cos x)^2 + (\sin x)^2 = 1$. Gadewch i ni weld a yw'n wir ar gyfer gwerth penodol
o $x$ fel 42.

Crëwch newidyn o'r enw `x` gyda'r gwerth hwn. Yna defnyddiwch `math.cos` a
`math.sin` i gyfrifo sin a cosin $x$, a swm eu sgwariau.

Dylai'r canlyniad fod yn agos at 1. Efallai na fydd yn union 1 am nad yw
rhifyddeg pwynt arnawf yn union — dim ond yn fras gywir y mae.

```python
# Ateb yma
```

**Rhan 3.** Yn ogystal â `pi`, y newidyn arall a ddiffinnir yn y modiwl `math` yw
`e`, sy'n cynrychioli sail y logarithm naturiol, a ysgrifennir mewn nodiant
mathemategol fel $e$. Os nad ydych yn gyfarwydd â'r gwerth hwn, gofynnwch i
gynorthwyydd rhithwir "Beth yw `math.e`?" Nawr gadewch i ni gyfrifo $e^2$ dair
ffordd:

* Defnyddiwch `math.e` a'r gweithredydd esbonyddiad (`**`).

* Defnyddiwch `math.pow` i godi `math.e` i'r pŵer `2`.

* Defnyddiwch `math.exp`, sy'n cymryd gwerth, $x$, fel dadl, ac yn cyfrifo $e^x$.

Efallai y sylwch fod y canlyniad olaf ychydig yn wahanol i'r ddau arall. Gweler a
allwch ddarganfod pa un sy'n gywir.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```


<a id="pennod-3"></a>

# 3. Swyddogaethau

Yn y bennod flaenorol fe wnaethom ddefnyddio sawl swyddogaeth a ddarperir gan
Python, fel `int` a `float`, a rhai a ddarperir gan y modiwl `math`, fel `sqrt` a
`pow`.

Yn y bennod hon, byddwch yn dysgu sut i greu eich swyddogaethau eich hun a'u
rhedeg. A byddwn yn gweld sut gall un swyddogaeth alw un arall. Fel enghreifftiau,
byddwn yn dangos geiriau caneuon gan Monty Python. Mae'r enghreifftiau ffôl hyn yn
dangos nodwedd bwysig — mae'r gallu i ysgrifennu eich swyddogaethau eich hun yn
sylfaen rhaglennu.

Mae'r bennod hon hefyd yn cyflwyno gosodiad newydd, y ddolen `for`, a ddefnyddir i
ailadrodd cyfrifiant.

## Diffinio swyddogaethau newydd

Mae **diffiniad swyddogaeth** yn nodi enw swyddogaeth newydd a'r dilyniant
o osodiadau sy'n rhedeg pan gaiff y swyddogaeth ei galw. Dyma enghraifft:

```python
def print_lyrics():
    print("I'm a lumberjack, and I'm okay.")
    print("I sleep all night and I work all day.")
```

Mae `def` yn allweddair sy'n nodi mai diffiniad swyddogaeth yw hwn. Enw'r
swyddogaeth yw `print_lyrics`. Mae unrhyw beth sy'n enw newidyn cyfreithlon hefyd
yn enw swyddogaeth cyfreithlon.

Mae'r cromfachau gwag ar ôl yr enw yn nodi nad yw'r swyddogaeth hon yn cymryd
unrhyw ddadleuon.

Gelwir llinell gyntaf y diffiniad swyddogaeth yn **pennawd** — gelwir
gweddill y diffiniad yn **corff**. Mae'n rhaid i'r pennawd orffen gyda
cholon ac mae'n rhaid i'r corff fod wedi'i fewnoli. Yn ôl confensiwn, pedwar bwlch
yw mewnoliad bob amser. Corff y swyddogaeth hon yw dau osodiad `print`; yn
gyffredinol, gall corff swyddogaeth gynnwys unrhyw nifer o osodiadau o unrhyw fath.

Mae diffinio swyddogaeth yn creu **gwrthrych swyddogaeth**, y gallwn ei
ddangos fel hyn.

```python
print_lyrics
```

Mae'r allbwn yn dangos mai swyddogaeth heb ddadleuon yw `print_lyrics`. `__main__`
yw enw'r modiwl sy'n cynnwys `print_lyrics`.

Nawr ein bod wedi diffinio swyddogaeth, gallwn ei galw yn yr un ffordd ag y
galwn swyddogaethau cynhenid.

```python
print_lyrics()
```

Pan fydd y swyddogaeth yn rhedeg, mae'n cyflawni'r gosodiadau yn y corff, sy'n
dangos dwy linell gyntaf "The Lumberjack Song".

## Paramedrau

Mae rhai o'r swyddogaethau rydym wedi'u gweld yn gofyn am ddadleuon; er enghraifft,
pan alwch `abs` rydych yn pasio rhif fel dadl. Mae rhai swyddogaethau'n cymryd mwy
nag un ddadl; er enghraifft, mae `math.pow` yn cymryd dwy, y sail a'r esbonydd.

Dyma ddiffiniad ar gyfer swyddogaeth sy'n cymryd dadl.

```python
def print_twice(string):
    print(string)
    print(string)
```

Mae'r enw newidyn mewn cromfachau yn **paramedr**. Pan gaiff y swyddogaeth
ei galw, caiff gwerth y ddadl ei neilltuo i'r paramedr. Er enghraifft, gallwn alw
`print_twice` fel hyn.

```python
print_twice('Dennis Moore, ')
```

Mae gan redeg y swyddogaeth hon yr un effaith â neilltuo'r ddadl i'r paramedr ac
yna cyflawni corff y swyddogaeth, fel hyn.

```python
string = 'Dennis Moore, '
print(string)
print(string)
```

Gallwch hefyd ddefnyddio newidyn fel dadl.

```python
line = 'Dennis Moore, '
print_twice(line)
```

Yn yr enghraifft hon, caiff gwerth `line` ei neilltuo i'r paramedr `string`.

## Galw swyddogaethau

Unwaith y byddwch wedi diffinio swyddogaeth, gallwch ei defnyddio y tu mewn i
swyddogaeth arall. I ddangos hyn, byddwn yn ysgrifennu swyddogaethau sy'n argraffu
geiriau "The Spam Song"
(<https://www.songfacts.com/lyrics/monty-python/the-spam-song>).

> Spam, Spam, Spam, Spam,
> Spam, Spam, Spam, Spam,
> Spam, Spam,
> (Lovely Spam, Wonderful Spam!)
> Spam, Spam,

Byddwn yn dechrau gyda'r swyddogaeth ganlynol, sy'n cymryd dau baramedr.

```python
def repeat(word, n):
    print(word * n)
```

Gallwn ddefnyddio'r swyddogaeth hon i argraffu llinell gyntaf y gân, fel hyn.

```python
spam = 'Spam, '
repeat(spam, 4)
```

I ddangos y ddwy linell gyntaf, gallwn ddiffinio swyddogaeth newydd sy'n defnyddio
`repeat`.

```python
def first_two_lines():
    repeat(spam, 4)
    repeat(spam, 4)
```

Ac yna ei galw fel hyn.

```python
first_two_lines()
```

I ddangos y tair llinell olaf, gallwn ddiffinio swyddogaeth arall, sydd hefyd yn
defnyddio `repeat`.

```python
def last_three_lines():
    repeat(spam, 2)
    print('(Lovely Spam, Wonderful Spam!)')
    repeat(spam, 2)
```

```python
last_three_lines()
```

Yn olaf, gallwn ddod â'r cyfan at ei gilydd gydag un swyddogaeth sy'n argraffu'r
pennill cyfan.

```python
def print_verse():
    first_two_lines()
    last_three_lines()
```

```python
print_verse()
```

Pan redwn `print_verse`, mae'n galw `first_two_lines`, sy'n galw `repeat`, sy'n
galw `print`. Mae hynny'n lot o swyddogaethau.

Wrth gwrs, gallem fod wedi gwneud yr un peth gyda llai o swyddogaethau, ond pwynt
yr enghraifft hon yw dangos sut gall swyddogaethau weithio gyda'i gilydd.

## Ailadrodd

Os ydym am ddangos mwy nag un pennill, gallwn ddefnyddio gosodiad `for`. Dyma
enghraifft syml.

```python
for i in range(2):
    print(i)
```

Pennawd yw'r llinell gyntaf sy'n gorffen gyda cholon. Y corff yw'r ail linell,
sydd rhaid iddi fod wedi'i mewnoli.

Mae'r pennawd yn dechrau gyda'r allweddair `for`, newidyn newydd o'r enw `i`, ac
allweddair arall, `in`. Mae'n defnyddio'r swyddogaeth `range` i greu dilyniant o
ddau werth, sef `0` ac `1`. Yn Python, pan fyddwn yn dechrau cyfrif, rydym fel
arfer yn dechrau o `0`.

Pan fydd y gosodiad `for` yn rhedeg, mae'n neilltuo'r gwerth cyntaf o `range` i
`i` ac yna'n rhedeg y swyddogaeth `print` yn y corff, sy'n dangos `0`.

Pan gyrhaeddir diwedd y corff, mae'n dolennu'n ôl i'r pennawd, a dyna pam y gelwir
y gosodiad hwn yn **dolen**. Yr ail dro drwy'r ddolen, mae'n neilltuo'r
gwerth nesaf o `range` i `i`, ac yn ei ddangos. Yna, am mai dyna'r gwerth olaf o
`range`, mae'r ddolen yn dod i ben.

Dyma sut gallwn ddefnyddio dolen `for` i argraffu dau bennill o'r gân.

```python
for i in range(2):
    print("Verse", i)
    print_verse()
    print()
```

Gallwch roi dolen `for` y tu mewn i swyddogaeth. Er enghraifft, mae
`print_n_verses` yn cymryd paramedr o'r enw `n`, sy'n rhaid iddo fod yn gyfanrif,
ac yn dangos y nifer penodol o benillion.

```python
def print_n_verses(n):
    for i in range(n):
        print_verse()
        print()
```

Yn yr enghraifft hon, nid ydym yn defnyddio `i` yng nghorff y ddolen, ond mae'n
rhaid cael enw newidyn yn y pennawd beth bynnag.

## Mae Newidynnau a Pharamedrau'n Lleol

Pan fyddwch yn creu newidyn y tu mewn i swyddogaeth, mae'n **newidyn lleol**,
sy'n golygu ei fod ond yn bodoli y tu mewn i'r swyddogaeth. Er enghraifft, mae'r
swyddogaeth ganlynol yn cymryd dwy ddadl, yn eu cydgatenu, ac yn argraffu'r
canlyniad ddwywaith.

```python
def cat_twice(part1, part2):
    cat = part1 + part2
    print_twice(cat)
```

Dyma enghraifft sy'n ei defnyddio:

```python
line1 = 'Always look on the '
line2 = 'bright side of life.'
cat_twice(line1, line2)
```

Pan redith `cat_twice`, mae'n creu newidyn lleol o'r enw `cat`, sy'n cael ei
ddinistrio pan ddaw'r swyddogaeth i ben. Os ceisiwn ei ddangos, cawn `NameError`:

```python
%%expect NameError

print(cat)
```

Y tu allan i'r swyddogaeth, nid yw `cat` wedi'i ddiffinio.

Mae paramedrau hefyd yn lleol. Er enghraifft, y tu allan i `cat_twice`, nid oes
y fath beth â `part1` na `part2`.

## Diagramau Pentwr

I gadw golwg ar ba newidynnau y gellir eu defnyddio lle, mae weithiau'n ddefnyddiol
tynnu **diagram pentwr**. Fel diagramau cyflwr, mae diagramau pentwr yn
dangos gwerth pob newidyn, ond maent hefyd yn dangos pa swyddogaeth y mae pob
newidyn yn perthyn iddi.

Cynrychiolir pob swyddogaeth gan **ffram**. Mae ffram yn flwch gydag enw
swyddogaeth y tu allan a pharamedrau a newidynnau lleol y swyddogaeth y tu mewn.

Dyma'r diagram pentwr ar gyfer yr enghraifft flaenorol.

```python
from diagram import make_frame, Stack

d1 = dict(line1=line1, line2=line2)
frame1 = make_frame(d1, name='__main__', dy=-0.3, loc='left')

d2 = dict(part1=line1, part2=line2, cat=line1+line2)
frame2 = make_frame(d2, name='cat_twice', dy=-0.3, 
                    offsetx=0.03, loc='left')

d3 = dict(string=line1+line2)
frame3 = make_frame(d3, name='print_twice', 
                    offsetx=0.04, offsety=-0.3, loc='left')

d4 = {"?": line1+line2}
frame4 = make_frame(d4, name='print', 
                    offsetx=-0.22, offsety=0, loc='left')

stack = Stack([frame1, frame2, frame3, frame4], dy=-0.8)
```

```python
from diagram import diagram, adjust


width, height, x, y = [3.77, 2.9, 1.1, 2.65]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
# adjust(x, y, bbox)

import matplotlib.pyplot as plt
plt.savefig('chap03_stack_diagram.png', dpi=300)
```

Trefnir y fframiau mewn pentwr sy'n dangos pa swyddogaeth alwodd pa un, ac yn y
blaen. Gan ddarllen o'r gwaelod, galwyd `print` gan `print_twice`, a alwyd gan
`cat_twice`, a alwyd gan `__main__` — sef enw arbennig ar gyfer y ffram ucha'.
Pan fyddwch yn creu newidyn y tu allan i unrhyw swyddogaeth, mae'n perthyn i
`__main__`.

Yn ffram `print`, mae'r marc cwestiwn yn dangos nad ydym yn gwybod enw'r
paramedr. Os ydych yn chwilfrydig, gofynnwch i gynorthwyydd rhithwir, "Beth yw
paramedrau swyddogaeth print Python?"

## Hanes Galwadau

Pan fydd gwall rhedeg yn digwydd mewn swyddogaeth, mae Python yn dangos enw'r
swyddogaeth oedd yn rhedeg, enw'r swyddogaeth a'i galwodd, ac yn y blaen, i fyny'r
pentwr. I ddangos enghraifft, byddaf yn diffinio fersiwn o `print_twice` sy'n
cynnwys gwall — mae'n ceisio argraffu `cat`, sy'n newidyn lleol mewn swyddogaeth
arall.

```python
def print_twice(string):
    print(cat)            # NameError
    print(cat)
```

Nawr dyma beth sy'n digwydd pan redwn `cat_twice`.

```python
# This cell tells Jupyter to provide detailed debugging information
# when a runtime error occurs, including a traceback.

%xmode Verbose
```

```python
%%expect NameError

cat_twice(line1, line2)
```

Mae'r neges wall yn cynnwys **hanes galwadau**, sy'n dangos y swyddogaeth
oedd yn rhedeg pan ddigwyddodd y gwall, y swyddogaeth a'i galwodd, ac yn y blaen.
Yn yr enghraifft hon, mae'n dangos bod `cat_twice` wedi galw `print_twice`, ac i'r
gwall ddigwydd yn `print_twice`.

Mae trefn y swyddogaethau yn yr hanes galwadau yr un fath â threfn y fframiau yn y
diagram pentwr. Mae'r swyddogaeth oedd yn rhedeg ar y gwaelod.

## Pam Swyddogaethau?

Efallai nad yw'n glir eto pam mae'n werth y drafferth i rannu rhaglen yn
swyddogaethau. Mae sawl rheswm:

* Mae creu swyddogaeth newydd yn rhoi cyfle i chi enwi grŵp o osodiadau, sy'n
  gwneud eich rhaglen yn haws ei darllen a'i dadnamu.

* Gall swyddogaethau wneud rhaglen yn llai drwy ddileu cod ailadroddus. Yn
  ddiweddarach, os gwnewch newid, dim ond mewn un lle y mae'n rhaid i chi ei
  wneud.

* Mae rhannu rhaglen hir yn swyddogaethau yn caniatáu i chi ddadnamu'r rhannau un
  ar y tro ac yna eu cydosod yn gyfanwaith sy'n gweithio.

* Mae swyddogaethau wedi'u dylunio'n dda yn aml yn ddefnyddiol ar gyfer llawer o
  raglenni. Unwaith y byddwch wedi ysgrifennu ac wedi dadnamu un, gallwch ei
  hailddefnyddio.

## Dadnamu

Gall dadnamu fod yn rhwystredig, ond mae hefyd yn heriol, yn ddiddorol, ac weithiau
hyd yn oed yn hwyl. Ac mae'n un o'r sgiliau pwysicaf y gallwch eu dysgu.

Mewn rhai ffyrdd mae dadnamu fel gwaith ditectif. Rhoddir cliwiau i chi ac mae'n
rhaid i chi ddidynnu'r digwyddiadau a arweiniodd at y canlyniadau rydych yn eu
gweld.

Mae dadnamu hefyd fel gwyddoniaeth arbrofol. Unwaith y bydd gennych syniad am beth
sy'n mynd o'i le, rydych yn addasu eich rhaglen ac yn ceisio eto. Os oedd eich
damcaniaeth yn gywir, gallwch ragfynegi canlyniad yr addasiad, ac rydych yn camu'n
agosach at raglen sy'n gweithio. Os oedd eich damcaniaeth yn anghywir, mae'n rhaid
i chi feddwl am un newydd.

I rai pobl, mae rhaglennu a dadnamu yr un peth; hynny yw, mae rhaglennu'n broses o
ddadnamu rhaglen yn raddol nes ei bod yn gwneud yr hyn rydych ei eisiau. Y syniad
yw y dylech ddechrau gyda rhaglen sy'n gweithio a gwneud newidiadau bach, gan eu
dadnamu wrth fynd.

Os byddwch yn treulio llawer o amser yn dadnamu, mae hynny'n aml yn arwydd eich
bod yn ysgrifennu gormod o god cyn i chi ddechrau profi. Os cymerwch gamau llai,
efallai y gwelwch y gallwch symud yn gyflymach.

## Rhestr Termau'r Bennod

**diffiniad swyddogaeth:**
Gosodiad sy'n creu swyddogaeth.

**pennawd:**
Llinell gyntaf diffiniad swyddogaeth.

**corff:**
Dilyniant y gosodiadau y tu mewn i ddiffiniad swyddogaeth.

**gwrthrych swyddogaeth:**
Gwerth a grëwyd gan ddiffiniad swyddogaeth. Mae enw'r swyddogaeth yn newidyn sy'n
cyfeirio at wrthrych swyddogaeth.

**paramedr:**
Enw a ddefnyddir y tu mewn i swyddogaeth i gyfeirio at y gwerth a basiwyd fel dadl.

**dolen:**
Gosodiad sy'n rhedeg un gosodiad neu fwy, yn aml dro ar ôl tro.

**newidyn lleol:**
Newidyn a ddiffinnir y tu mewn i swyddogaeth, ac y gellir ond ei gyrchu y tu mewn
i'r swyddogaeth honno.

**diagram pentwr:**
Cynrychiolaeth graffigol o bentwr o swyddogaethau, eu newidynnau, a'r gwerthoedd y
maent yn cyfeirio atynt.

**ffram:**
Blwch mewn diagram pentwr sy'n cynrychioli galwad swyddogaeth. Mae'n cynnwys
newidynnau lleol a pharamedrau'r swyddogaeth.

**hanes galwadau:**
Rhestr o'r swyddogaethau sy'n cyflawni, a argraffir pan ddigwydd eithriad.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Mae'r gosodiadau mewn swyddogaeth neu ddolen `for` wedi'u mewnoli â phedwar
bwlch, yn ôl confensiwn. Ond nid yw pawb yn cytuno â'r confensiwn hwnnw. Os ydych
yn chwilfrydig am hanes y ddadl fawr hon, gofynnwch i gynorthwyydd rhithwir i
"dweud wrthyf am fylchau a thabiau yn Python".

Mae cynorthwywyr rhithwir yn eithaf da am ysgrifennu swyddogaethau bach.

1. Gofynnwch i'ch hoff gynorthwyydd rhithwir "Ysgrifennwch swyddogaeth o'r enw
   repeat sy'n cymryd llinyn a chyfanrif ac yn argraffu'r llinyn y nifer penodol
   o weithiau."

2. Os yw'r canlyniad yn defnyddio dolen `for`, gallech ofyn, "Allwch chi ei wneud
   heb ddolen for?"

3. Dewiswch unrhyw swyddogaeth arall yn y bennod hon a gofynnwch i gynorthwyydd
   rhithwir ei hysgrifennu. Yr her yw disgrifio'r swyddogaeth yn ddigon manwl
   gywir i gael yr hyn rydych ei eisiau. Defnyddiwch yr eirfa rydych wedi'i dysgu
   hyd yn hyn yn y llyfr hwn.

Mae cynorthwywyr rhithwir hefyd yn eithaf da am ddadnamu swyddogaethau.

1. Gofynnwch i gynorthwyydd rhithwir beth sydd o'i le gyda'r fersiwn hon o
   `print_twice`.

   ```
   def print_twice(string):
       print(cat)
       print(cat)
   ```

Ac os byddwch yn mynd yn sownd ar unrhyw un o'r ymarferion isod, ystyriwch ofyn i
gynorthwyydd rhithwir am help.

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `print_right` sy'n cymryd llinyn o'r enw `text`
fel paramedr ac yn argraffu'r llinyn gyda digon o fylchau blaenorol fel bod
llythyren olaf y llinyn yn y 40fed golofn o'r arddangosfa.

```python
# Ateb yma
```

Awgrym: Defnyddiwch y swyddogaeth `len`, gweithredydd cydgatenu llinynnau (`+`) a
gweithredydd ailadrodd llinynnau (`*`).

Dyma enghraifft sy'n dangos sut y dylai weithio.

```
                                   Monty
                                Python's
                           Flying Circus
```

```python
print_right("Monty")
print_right("Python's")
print_right("Flying Circus")
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `triangle` sy'n cymryd llinyn a chyfanrif ac yn
tynnu pyramid gyda'r uchder penodol, wedi'i wneud o gopïau o'r llinyn. Dyma
enghraifft o byramid gyda `5` lefel, gan ddefnyddio'r llinyn `'L'`.

```
L
LL
LLL
LLLL
LLLLL
```

```python
# Ateb yma
```

```python
triangle('L', 5)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `rectangle` sy'n cymryd llinyn a dau gyfanrif ac
yn tynnu petryal gyda'r lled a'r uchder penodol, wedi'i wneud o gopïau o'r llinyn.
Dyma enghraifft o betryal gyda lled `5` ac uchder `4`, wedi'i wneud o'r llinyn
`'H'`.

```
HHHHH
HHHHH
HHHHH
HHHHH
```

```python
# Ateb yma
```

```python
rectangle('H', 5, 4)
```

### Ymarfer

Mae'r gân "99 Bottles of Beer" yn dechrau gyda'r pennill hwn:

> 99 bottles of beer on the wall
> 99 bottles of beer
> Take one down, pass it around
> 98 bottles of beer on the wall

Yna mae'r ail bennill yr un fath, ac eithrio ei fod yn dechrau gyda 98 o boteli
ac yn gorffen gyda 97. Mae'r gân yn parhau — am amser hir iawn — nes bod 0 potel
o gwrw.

Ysgrifennwch swyddogaeth o'r enw `bottle_verse` sy'n cymryd rhif fel paramedr ac
yn dangos y pennill sy'n dechrau gyda'r nifer penodol o boteli.

Awgrym: Ystyriwch ddechrau gyda swyddogaeth a all argraffu llinell gyntaf, ail
linell, neu linell olaf y pennill, ac yna ei defnyddio i ysgrifennu
`bottle_verse`.

```python
# Ateb yma
```

```python
# Ateb yma
```

Defnyddiwch yr alwad swyddogaeth hon i ddangos y pennill cyntaf.

```python
bottle_verse(99)
```

Os ydych am argraffu'r gân gyfan, gallwch ddefnyddio'r ddolen `for` hon, sy'n
cyfrif i lawr o `99` i `1`. Does dim rhaid i chi ddeall yr enghraifft hon yn
llwyr — byddwn yn dysgu mwy am ddolenni `for` a'r swyddogaeth `range` yn
ddiweddarach.

```python
for n in range(99, 0, -1):
    bottle_verse(n)
    print()
```


<a id="pennod-4"></a>

# 4. Swyddogaethau a Rhyngwynebau

Mae'r bennod hon yn cyflwyno modiwl o'r enw `jupyturtle`, sy'n caniatáu i chi greu
lluniadau syml drwy roi cyfarwyddiadau i grwban dychmygol. Byddwn yn defnyddio'r
modiwl hwn i ysgrifennu swyddogaethau sy'n tynnu sgwariau, polygonau, a chylchoedd
— ac i ddangos **dylunio rhyngwyneb**, sef ffordd o ddylunio swyddogaethau
sy'n gweithio gyda'i gilydd.

<a id="section_turtle_module"></a>

## Y Modiwl jupyturtle

I ddefnyddio'r modiwl `jupyturtle`, gallwn ei fewnforio fel hyn.

```python
import jupyturtle
```

Nawr gallwn ddefnyddio'r swyddogaethau a ddiffinnir yn y modiwl, fel `make_turtle`
a `forward`.

```python
jupyturtle.make_turtle()
jupyturtle.forward(100)
```

Mae `make_turtle` yn creu **cynfas**, sef gofod ar y sgrin lle gallwn
dynnu, a chrwban, a gynrychiolir gan gragen gron a phen trionglog. Mae'r cylch yn
dangos lleoliad y crwban ac mae'r triongl yn nodi'r cyfeiriad y mae'n wynebu.

Mae `forward` yn symud y crwban bellter penodol yn y cyfeiriad y mae'n wynebu,
gan dynnu segment llinell ar hyd y ffordd. Mae'r pellter mewn unedau mympwyol —
mae'r maint gwirioneddol yn dibynnu ar sgrin eich cyfrifiadur.

Byddwn yn defnyddio swyddogaethau a ddiffinnir yn y modiwl `jupyturtle` sawl
gwaith, felly byddai'n braf pe na bai'n rhaid i ni ysgrifennu enw'r modiwl bob tro.
Mae hynny'n bosibl os mewnforiwn y modiwl fel hyn.

```python
from jupyturtle import make_turtle, forward
```

Mae'r fersiwn hon o'r gosodiad mewnforio yn mewnforio `make_turtle` a `forward` o'r
modiwl `jupyturtle` fel y gallwn eu galw fel hyn.

```python
make_turtle()
forward(100)
```

Mae `jupyturtle` yn darparu dwy swyddogaeth arall y byddwn yn eu defnyddio, o'r
enw `left` a `right`. Byddwn yn eu mewnforio fel hyn.

```python
from jupyturtle import left, right
```

Mae `left` yn achosi i'r crwban droi i'r chwith. Mae'n cymryd un ddadl, sef ongl y
tro mewn graddau. Er enghraifft, gallwn wneud tro 90 gradd i'r chwith fel hyn.

```python
make_turtle()
forward(50)
left(90)
forward(50)
```

Mae'r rhaglen hon yn symud y crwban i'r dwyrain ac yna i'r gogledd, gan adael dau
segment llinell ar ei hôl. Cyn i chi fynd ymlaen, gweler a allwch addasu'r
rhaglen flaenorol i wneud sgwâr.

## Gwneud Sgwâr

Dyma un ffordd o wneud sgwâr.

```python
make_turtle()

forward(50)
left(90)

forward(50)
left(90)

forward(50)
left(90)

forward(50)
left(90)
```

Gan fod y rhaglen hon yn ailadrodd yr un pâr o linellau bedair gwaith, gallwn wneud
yr un peth yn fwy cryno gyda dolen `for`.

```python
make_turtle()
for i in range(4):
    forward(50)
    left(90)
```

## Amgáu a Chyffredinoli

Gadewch i ni gymryd y cod tynnu-sgwâr o'r adran flaenorol a'i roi mewn swyddogaeth
o'r enw `square`.

```python
def square():
    for i in range(4):
        forward(50)
        left(90)
```

Nawr gallwn alw'r swyddogaeth fel hyn.

```python
make_turtle()
square()
```

Gelwir lapio darn o god mewn swyddogaeth yn **amgaead**. Un o fanteision
amgáu yw ei fod yn clymu enw wrth y cod, sy'n gweithredu fel math o ddogfennaeth.
Mantais arall yw, os ailddefnyddiwch y cod, ei bod yn fwy cryno galw swyddogaeth
ddwywaith nag yw copïo a gludo'r corff!

Yn y fersiwn gyfredol, maint y sgwâr yw `50` bob amser. Os ydym am dynnu sgwariau
â gwahanol feintiau, gallwn gymryd hyd yr ochrau fel paramedr.

```python
def square(length):
    for i in range(4):
        forward(length)
        left(90)
```

Nawr gallwn dynnu sgwariau â gwahanol feintiau.

```python
make_turtle()
square(30)
square(60)
```

Gelwir ychwanegu paramedr at swyddogaeth yn **cyffredinoli** am ei fod yn
gwneud y swyddogaeth yn fwy cyffredinol: gyda'r fersiwn flaenorol, mae'r sgwâr
bob amser yr un maint; gyda'r fersiwn hon gall fod unrhyw faint.

Os ychwanegwn baramedr arall, gallwn ei gwneud hyd yn oed yn fwy cyffredinol. Mae'r
swyddogaeth ganlynol yn tynnu polygonau rheolaidd gyda nifer penodol o ochrau.

```python
def polygon(n, length):
    angle = 360 / n
    for i in range(n):
        forward(length)
        left(angle)
```

Mewn polygon rheolaidd gyda `n` ochr, yr ongl rhwng ochrau cyfagos yw `360 / n`
gradd.

Mae'r enghraifft ganlynol yn tynnu polygon `7`-ochr gyda hyd ochr `30`.

```python
make_turtle()
polygon(7, 30)
```

Pan fo gan swyddogaeth fwy na rhyw ychydig o ddadleuon rhifiadol, mae'n hawdd
anghofio beth ydynt, neu ym mha drefn y dylent fod. Gall fod yn syniad da cynnwys
enwau'r paramedrau yn y rhestr ddadleuon.

```python
make_turtle()
polygon(n=7, length=30)
```

Gelwir y rhain weithiau'n "ddadleuon wedi'u henwi" am eu bod yn cynnwys enwau'r
paramedrau. Ond yn Python fe'u gelwir yn amlach yn **dadl allweddair**
(peidiwch â'u drysu ag allweddeiriau Python fel `for` a `def`).

Mae'r defnydd hwn o'r gweithredydd neilltuo, `=`, yn atgoffa sut mae dadleuon a
pharamedrau'n gweithio — pan alwch swyddogaeth, caiff y dadleuon eu neilltuo i'r
paramedrau.

## Brasamcanu Cylch

Nawr tybiwch ein bod am dynnu cylch. Gallwn wneud hynny, yn fras, drwy dynnu
polygon gyda nifer fawr o ochrau, fel bod pob ochr yn ddigon bach fel ei bod yn
anodd ei gweld. Dyma swyddogaeth sy'n defnyddio `polygon` i dynnu polygon `30`-ochr
sy'n brasamcanu cylch.

```python
import math

def circle(radius):
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
```

Mae `circle` yn cymryd radiws y cylch fel paramedr. Mae'n cyfrifo `circumference`,
sef cylchedd cylch gyda'r radiws penodol. `n` yw nifer yr ochrau, felly
`circumference / n` yw hyd pob ochr.

Gallai'r swyddogaeth hon gymryd amser hir i redeg. Gallwn ei chyflymu drwy alw
`make_turtle` gyda dadl allweddair o'r enw `delay` sy'n gosod yr amser, mewn
eiliadau, y mae'r crwban yn aros ar ôl pob cam. Y gwerth rhagosodedig yw `0.2`
eiliad — os gosodwn ef i `0.02` mae'n rhedeg tua 10 gwaith yn gyflymach.

```python
make_turtle(delay=0.02)
circle(30)
```

Cyfyngiad y datrysiad hwn yw bod `n` yn gysonyn, sy'n golygu, ar gyfer cylchoedd
mawr iawn, fod yr ochrau'n rhy hir, ac ar gyfer cylchoedd bach, ein bod yn gwastraffu
amser yn tynnu ochrau byr iawn. Un dewis yw cyffredinoli'r swyddogaeth drwy gymryd
`n` fel paramedr. Ond gadewch i ni gadw pethau'n syml am y tro.

## Ailstrwythuro

Nawr gadewch i ni ysgrifennu fersiwn fwy cyffredinol o `circle`, o'r enw `arc`, sy'n
cymryd ail baramedr, `angle`, ac yn tynnu arc o gylch sy'n rhychwantu'r ongl
benodol. Er enghraifft, os yw `angle` yn `360` gradd, mae'n tynnu cylch cyflawn.
Os yw `angle` yn `180` gradd, mae'n tynnu hanner cylch.

I ysgrifennu `circle`, roeddem yn gallu ailddefnyddio `polygon`, am fod polygon
ag iddo lawer o ochrau yn frasamcan da o gylch. Ond ni allwn ddefnyddio `polygon`
i ysgrifennu `arc`.

Yn lle hynny, byddwn yn creu'r fersiwn fwy cyffredinol o `polygon`, o'r enw
`polyline`.

```python
def polyline(n, length, angle):
    for i in range(n):
        forward(length)
        left(angle)
```

Mae `polyline` yn cymryd fel paramedrau nifer y segmentau llinell i'w tynnu, `n`,
hyd y segmentau, `length`, a'r ongl rhyngddynt, `angle`.

Nawr gallwn ailysgrifennu `polygon` i ddefnyddio `polyline`.

```python
def polygon(n, length):
    angle = 360.0 / n
    polyline(n, length, angle)
```

A gallwn ddefnyddio `polyline` i ysgrifennu `arc`.

```python
def arc(radius, angle):
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)
```

Mae `arc` yn debyg i `circle`, ac eithrio ei bod yn cyfrifo `arc_length`, sy'n
ffracsiwn o gylchedd cylch.

Yn olaf, gallwn ailysgrifennu `circle` i ddefnyddio `arc`.

```python
def circle(radius):
    arc(radius,  360)
```

I wirio bod y swyddogaethau hyn yn gweithio fel y disgwylir, byddwn yn eu
defnyddio i dynnu rhywbeth tebyg i falwen. Gyda `delay=0`, mae'r crwban yn rhedeg
mor gyflym â phosibl.

```python
make_turtle(delay=0)
polygon(n=20, length=9)
arc(radius=70, angle=70)
circle(radius=10)
```

Yn yr enghraifft hon, fe wnaethom ddechrau gyda chod oedd yn gweithio a'i
ad-drefnu gyda gwahanol swyddogaethau. Gelwir newidiadau fel hyn, sy'n gwella'r
cod heb newid ei ymddygiad, yn **ailstrwythuro**.

Pe baem wedi cynllunio ymlaen llaw, efallai y byddem wedi ysgrifennu `polyline`
yn gyntaf a osgoi ailstrwythuro, ond yn aml nid ydych yn gwybod digon ar ddechrau
prosiect i ddylunio'r holl swyddogaethau. Unwaith y byddwch yn dechrau codio,
rydych yn deall y broblem yn well. Weithiau mae ailstrwythuro'n arwydd eich bod
wedi dysgu rhywbeth.

## Diagram Pentwr

Pan alwn `circle`, mae'n galw `arc`, sy'n galw `polyline`. Gallwn ddefnyddio
diagram pentwr i ddangos y dilyniant hwn o alwadau swyddogaeth a'r paramedrau ar
gyfer pob un.

```python
from diagram import make_binding, make_frame, Frame, Stack

frame1 = make_frame(dict(radius=30), name='circle', loc='left')

frame2 = make_frame(dict(radius=30, angle=360), name='arc', loc='left', dx=1.1)

frame3 = make_frame(dict(n=60, length=3.04, angle=5.8), 
                    name='polyline', loc='left', dx=1.1, offsetx=-0.27)

stack = Stack([frame1, frame2, frame3], dy=-0.4)
```

```python
from diagram import diagram, adjust

width, height, x, y = [3.58, 1.31, 0.98, 1.06]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
#adjust(x, y, bbox)
```

Sylwch fod gwerth `angle` yn `polyline` yn wahanol i werth `angle` yn `arc`. Mae
paramedrau'n lleol, sy'n golygu y gallwch ddefnyddio'r un enw paramedr mewn
gwahanol swyddogaethau; mae'n newidyn gwahanol ym mhob swyddogaeth, a gall
gyfeirio at wahanol werth.

## Cynllun Datblygu

Mae **cynllun datblygu** yn broses ar gyfer ysgrifennu rhaglenni. Y broses
a ddefnyddiom yn y bennod hon yw "amgáu a chyffredinoli". Camau'r broses hon yw:

1. Dechreuwch drwy ysgrifennu rhaglen fach heb ddiffiniadau swyddogaeth.

2. Unwaith y byddwch wedi cael y rhaglen i weithio, nodwch ddarn cydlynol ohoni,
   amgaewch y darn mewn swyddogaeth a rhowch enw iddi.

3. Cyffredinolwch y swyddogaeth drwy ychwanegu paramedrau priodol.

4. Ailadroddwch Gamau 1 i 3 nes bod gennych set o swyddogaethau sy'n gweithio.

5. Chwiliwch am gyfleoedd i wella'r rhaglen drwy ailstrwythuro. Er enghraifft, os
   oes gennych god tebyg mewn sawl lle, ystyriwch ei ffactora'n swyddogaeth
   briodol o gyffredinol.

Mae gan y broses hon rai anfanteision — fe welwn ddewisiadau amgen yn ddiweddarach
— ond gall fod yn ddefnyddiol os nad ydych yn gwybod ymlaen llaw sut i rannu'r
rhaglen yn swyddogaethau. Mae'r dull hwn yn caniatáu i chi ddylunio wrth fynd
ymlaen.

Mae gan ddyluniad swyddogaeth ddwy ran:

* Y **rhyngwyneb** yw sut y defnyddir y swyddogaeth, gan gynnwys ei henw,
  y paramedrau y mae'n eu cymryd a'r hyn y mae i fod i'w wneud.

* Y **sylweddoliad** yw sut mae'r swyddogaeth yn gwneud yr hyn y mae i
  fod i'w wneud.

Er enghraifft, dyma fersiwn gyntaf `circle` a ysgrifennom, sy'n defnyddio
`polygon`.

```python
def circle(radius):
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
```

A dyma'r fersiwn ailstrwythuredig sy'n defnyddio `arc`.

```python
def circle(radius):
    arc(radius,  360)
```

Mae gan y ddwy swyddogaeth hyn yr un rhyngwyneb — maent yn cymryd yr un
paramedrau ac yn gwneud yr un peth — ond mae ganddynt wahanol sylweddoliadau.

<a id="section_docstring"></a>

## Llinynnau Dogfennu

Mae **llinyn dogfennu** yn llinyn ar ddechrau swyddogaeth sy'n esbonio'r
rhyngwyneb ("doc" yn fyr am "dogfennaeth"). Dyma enghraifft:

```python
def polyline(n, length, angle):
    """Draws line segments with the given length and angle between them.
    
    n: integer number of line segments
    length: length of the line segments
    angle: angle between segments (in degrees)
    """    
    for i in range(n):
        forward(length)
        left(angle)
```

Yn ôl confensiwn, llinynnau dogfennu yw llinynnau tridyfynodol, a elwir hefyd yn
**llinyn aml-linell** am fod y tridyfynodau'n caniatáu i'r llinyn
rychwantu mwy nag un llinell.

Dylai llinyn dogfennu:

* Esbonio'n gryno beth mae'r swyddogaeth yn ei wneud, heb fynd i mewn i fanylion
  sut mae'n gweithio,

* Esbonio pa effaith sydd gan bob paramedr ar ymddygiad y swyddogaeth, a

* Nodi pa fath y dylai pob paramedr fod, os nad yw'n amlwg.

Mae ysgrifennu'r math hwn o ddogfennaeth yn rhan bwysig o ddylunio rhyngwyneb.
Dylai rhyngwyneb wedi'i ddylunio'n dda fod yn syml i'w esbonio; os cewch chi
drafferth esbonio un o'ch swyddogaethau, efallai y gellid gwella'r rhyngwyneb.

## Dadnamu

Mae rhyngwyneb fel contract rhwng swyddogaeth a galwr. Mae'r galwr yn cytuno i
ddarparu dadleuon penodol ac mae'r swyddogaeth yn cytuno i wneud gwaith penodol.

Er enghraifft, mae `polyline` yn gofyn am dair dadl: mae'n rhaid i `n` fod yn
gyfanrif; dylai `length` fod yn rif positif; ac mae'n rhaid i `angle` fod yn rif,
a ddeallir i fod mewn graddau.

Gelwir y gofynion hyn yn **rhag-amod**au am eu bod i fod yn wir cyn i'r
swyddogaeth ddechrau cyflawni. I'r gwrthwyneb, gelwir amodau ar ddiwedd y
swyddogaeth yn **ôl-amod**au. Mae ôl-amodau'n cynnwys effaith fwriadedig
y swyddogaeth (fel tynnu segmentau llinell) ac unrhyw sgil-effeithiau (fel symud
y crwban neu wneud newidiadau eraill).

Cyfrifoldeb y galwr yw'r rhag-amodau. Os bydd y galwr yn torri rhag-amod ac nad
yw'r swyddogaeth yn gweithio'n gywir, mae'r nam yn y galwr, nid yn y swyddogaeth.

Os bodlonir y rhag-amodau a heb fodloni'r ôl-amodau, mae'r nam yn y swyddogaeth.
Os yw eich rhag-amodau a'ch ôl-amodau'n glir, gallant helpu gyda dadnamu.

## Rhestr Termau'r Bennod

**dylunio rhyngwyneb:**
Proses ar gyfer dylunio rhyngwyneb swyddogaeth, sy'n cynnwys y paramedrau y dylai
eu cymryd.

**cynfas:**
Ffenestr a ddefnyddir i ddangos elfennau graffigol gan gynnwys llinellau,
cylchoedd, petryalau, a siapiau eraill.

**amgaead:**
Y broses o drawsnewid dilyniant o osodiadau yn ddiffiniad swyddogaeth.

**cyffredinoli:**
Y broses o ddisodli rhywbeth sy'n ddiangen o benodol (fel rhif) â rhywbeth sy'n
briodol o gyffredinol (fel newidyn neu baramedr).

**dadl allweddair:**
Dadl sy'n cynnwys enw'r paramedr.

**ailstrwythuro:**
Y broses o addasu rhaglen sy'n gweithio er mwyn gwella rhyngwynebau swyddogaeth
ac agweddau eraill ar y cod.

**cynllun datblygu:**
Proses ar gyfer ysgrifennu rhaglenni.

**llinyn dogfennu:**
Llinyn sy'n ymddangos ar ddechrau diffiniad swyddogaeth i ddogfennu rhyngwyneb y
swyddogaeth.

**llinyn aml-linell:**
Llinyn wedi'i amgáu mewn tridyfynodau a all rychwantu mwy nag un llinell o
raglen.

**rhag-amod:**
Gofyniad y dylai'r galwr ei fodloni cyn i swyddogaeth ddechrau.

**ôl-amod:**
Gofyniad y dylai'r swyddogaeth ei fodloni cyn iddi ddod i ben.

## Ymarferion

Ar gyfer yr ymarferion isod, mae ychydig mwy o swyddogaethau crwban y gallech
fod am eu defnyddio.

* Mae `penup` yn codi pin dychmygol y crwban fel nad yw'n gadael ôl wrth symud.

* Mae `pendown` yn rhoi'r pin yn ôl i lawr.

Mae'r swyddogaeth ganlynol yn defnyddio `penup` a `pendown` i symud y crwban heb
adael ôl.

```python
from jupyturtle import penup, pendown

def jump(length):
    """Move forward length units without leaving a trail.
    
    Postcondition: Leaves the pen down.
    """
    penup()
    forward(length)
    pendown()
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `rectangle` sy'n tynnu petryal gyda hydoedd
ochr penodol. Er enghraifft, dyma betryal sy'n `80` uned o led a `40` uned o
daldra.

```python
# Ateb yma
```

Gallwch ddefnyddio'r cod canlynol i brofi eich swyddogaeth.

```python
make_turtle()
rectangle(80, 40)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `rhombus` sy'n tynnu rhombws gyda hyd ochr
penodol ac ongl fewnol benodol. Er enghraifft, dyma rombws gyda hyd ochr `50`
ac ongl fewnol o `60` gradd.

```python
# Ateb yma
```

Gallwch ddefnyddio'r cod canlynol i brofi eich swyddogaeth.

```python
make_turtle()
rhombus(50, 60)
```

### Ymarfer

Nawr ysgrifennwch swyddogaeth fwy cyffredinol o'r enw `parallelogram` sy'n tynnu
pedrochr ag ochrau cyfochrog. Yna ailysgrifennwch `rectangle` a `rhombus` i
ddefnyddio `parallelogram`.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r cod canlynol i brofi eich swyddogaethau.

```python
make_turtle(width=400)
jump(-120)

rectangle(80, 40)
jump(100)
rhombus(50, 60)
jump(80)
parallelogram(80, 50, 60)
```

### Ymarfer

Ysgrifennwch set briodol o gyffredinol o swyddogaethau a all dynnu siapiau fel
hyn.

![](https://github.com/AllenDowney/ThinkPython/raw/v3/jupyturtle_pie.png)

Awgrym: Ysgrifennwch swyddogaeth o'r enw `triangle` sy'n tynnu un segment
trionglog, ac yna swyddogaeth o'r enw `draw_pie` sy'n defnyddio `triangle`.

```python
# Ateb yma
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r cod canlynol i brofi eich swyddogaethau.

```python
turtle = make_turtle(delay=0)
jump(-80)

size = 40
draw_pie(5, size)
jump(2*size)
draw_pie(6, size)
jump(2*size)
draw_pie(7, size)
```

```python
# Ateb yma
```

### Ymarfer

Ysgrifennwch set briodol o gyffredinol o swyddogaethau a all dynnu blodau fel
hyn.

![](https://github.com/AllenDowney/ThinkPython/raw/v3/jupyturtle_flower.png)

Awgrym: Defnyddiwch `arc` i ysgrifennu swyddogaeth o'r enw `petal` sy'n tynnu un
petal blodyn.

```python
# Ateb yma
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r cod canlynol i brofi eich swyddogaethau.

Am fod yr ateb yn tynnu llawer o segmentau llinell bach, mae'n tueddu i arafu
wrth redeg. I osgoi hynny, gallwch ychwanegu'r ddadl allweddair `auto_render=False`
i osgoi tynnu ar ôl pob cam, ac yna galw'r swyddogaeth `render` ar y diwedd i
ddangos y canlyniad.

Tra byddwch yn dadnamu, efallai yr hoffech dynnu `auto_render=False` allan.

```python
from jupyturtle import render

turtle = make_turtle(auto_render=False)

jump(-60)
n = 7
radius = 60
angle = 60
flower(n, radius, angle)

jump(120)
n = 9
radius = 40
angle = 85
flower(n, radius, angle)

render()
```

```python
# Ateb yma
```

### Gofyn i gynorthwyydd rhithwir

Mae sawl modiwl fel `jupyturtle` yn Python, ac mae'r un a ddefnyddiwyd gennym yn
y bennod hon wedi'i deilwra ar gyfer y llyfr hwn. Felly os gofynnwch i
gynorthwyydd rhithwir am help, ni fydd yn gwybod pa fodiwl i'w ddefnyddio. Ond os
rhowch ychydig o enghreifftiau iddo i weithio gyda nhw, mae'n debygol y gall ei
ddarganfod. Er enghraifft, rhowch gynnig ar yr anogiad hwn a gweler a all
ysgrifennu swyddogaeth sy'n tynnu sbiral:

```
The following program uses a turtle graphics module to draw a circle:

from jupyturtle import make_turtle, forward, left
import math

def polygon(n, length):
    angle = 360 / n
    for i in range(n):
        forward(length)
        left(angle)
        
def circle(radius):
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
    
make_turtle(delay=0)
circle(30)

Write a function that draws a spiral.
```

Cofiwch y gallai'r canlyniad ddefnyddio nodweddion nad ydym wedi'u gweld eto, ac
y gallai gynnwys gwallau. Copïwch y cod o'r cynorthwyydd rhithwir a gweler a
allwch ei gael i weithio. Os na chawsoch yr hyn roeddech ei eisiau, ceisiwch
addasu'r anogiad.

```python
# Ateb yma
```

```python
# Ateb yma
```


<a id="pennod-5"></a>

# 5. Amodau a Dychweliad

Prif bwnc y bennod hon yw'r gosodiad `if`, sy'n cyflawni gwahanol god yn dibynnu
ar gyflwr y rhaglen. A chyda'r gosodiad `if` byddwn yn gallu archwilio un o'r
syniadau mwyaf pwerus mewn cyfrifiadureg, **dychweliad**.

Ond byddwn yn dechrau gyda thair nodwedd newydd: y gweithredydd modwlws,
mynegiadau Boole, a gweithredyddion rhesymegol.

## Rhaniad Cyfanrif a Modwlws

Cofiwch fod y gweithredydd rhaniad cyfanrif, `//`, yn rhannu dau rif ac yn
talgrynnu i lawr i gyfanrif. Er enghraifft, tybiwch fod amser rhedeg ffilm yn
105 munud. Efallai yr hoffech wybod hyd hynny mewn oriau. Mae rhaniad
confensiynol yn dychwelyd rhif pwynt arnawf:

```python
minutes = 105
minutes / 60
```

Ond nid ydym fel arfer yn ysgrifennu oriau gyda phwyntiau degol. Mae rhaniad
cyfanrif yn dychwelyd nifer cyfan yr oriau, gan dalgrynnu i lawr:

```python
minutes = 105
hours = minutes // 60
hours
```

I gael y gweddill, gallech dynnu un awr mewn munudau:

```python
remainder = minutes - hours * 60
remainder
```

Neu gallech ddefnyddio'r **gweithredydd modwlws**, `%`, sy'n rhannu dau
rif ac yn dychwelyd y gweddill.

```python
remainder = minutes % 60
remainder
```

Mae'r gweithredydd modwlws yn fwy defnyddiol nag y gallai ymddangos. Er
enghraifft, gall wirio a yw un rhif yn rhanadwy ag un arall — os yw `x % y` yn
sero, mae `x` yn rhanadwy â `y`.

Hefyd, gall dynnu'r digid neu'r digidau mwyaf i'r dde o rif. Er enghraifft, mae
`x % 10` yn cynhyrchu digid mwyaf i'r dde `x` (yn sail 10). Yn yr un modd, mae
`x % 100` yn cynhyrchu'r ddau ddigid olaf.

```python
x = 123
x % 10
```

```python
x % 100
```

Yn olaf, gall y gweithredydd modwlws wneud "rhifyddeg cloc". Er enghraifft, os
yw digwyddiad yn dechrau am 11 y bore ac yn para tair awr, gallwn ddefnyddio'r
gweithredydd modwlws i ddarganfod pryd mae'n gorffen.

```python
start = 11
duration = 3
end = (start + duration) % 12
end
```

Byddai'r digwyddiad yn gorffen am 2 y prynhawn.

## Mynegiadau Boole

Mae **mynegiad Boole** yn fynegiad sy'n wir neu'n anwir. Er enghraifft,
mae'r mynegiadau canlynol yn defnyddio'r gweithredydd hafal, `==`, sy'n cymharu
dau werth ac yn cynhyrchu `True` os ydynt yn hafal a `False` fel arall:

```python
5 == 5
```

```python
5 == 7
```

Camgymeriad cyffredin yw defnyddio un arwydd hafal (`=`) yn lle dau arwydd hafal
(`==`). Cofiwch fod `=` yn neilltuo gwerth i newidyn ac mae `==` yn cymharu dau
werth.

```python
x = 5
y = 7
```

```python
x == y
```

Mae `True` a `False` yn werthoedd arbennig sy'n perthyn i'r math `bool`; nid
ydynt yn llinynnau:

```python
type(True)
```

```python
type(False)
```

Mae'r gweithredydd `==` yn un o'r **gweithredydd perthynol**ion; dyma'r
lleill:

```python
x != y               # x is not equal to y
```

```python
x > y                # x is greater than y
```

```python
x < y               # x is less than to y
```

```python
x >= y               # x is greater than or equal to y
```

```python
x <= y               # x is less than or equal to y
```

## Gweithredyddion Rhesymegol

I gyfuno gwerthoedd Boole yn fynegiadau, gallwn ddefnyddio
**gweithredydd rhesymegol**ion. Y rhai mwyaf cyffredin yw `and`, `or`, a
`not`. Mae ystyr y gweithredyddion hyn yn debyg i'w hystyr yn Saesneg. Er
enghraifft, gwerth y mynegiad canlynol yw `True` dim ond os yw `x` yn fwy na `0`
*a* llai na `10`.

```python
x > 0 and x < 10
```

Mae'r mynegiad canlynol yn `True` os yw *un neu'r ddau* o'r amodau'n wir, hynny
yw, os yw'r rhif yn rhanadwy â 2 *neu* 3:

```python
x % 2 == 0 or x % 3 == 0
```

Yn olaf, mae'r gweithredydd `not` yn negyddu mynegiad Boole, felly mae'r
mynegiad canlynol yn `True` os yw `x > y` yn `False`.

```python
not x > y
```

A siarad yn fanwl gywir, dylai weithredynnau gweithredydd rhesymegol fod yn
fynegiadau Boole, ond nid yw Python yn llym iawn. Caiff unrhyw rif nad yw'n sero
ei ddehongli fel `True`:

```python
42 and True
```

Gall yr hyblygrwydd hwn fod yn ddefnyddiol, ond mae rhai manion sy'n gallu bod
yn ddryslyd. Efallai yr hoffech ei osgoi.

## Gosodiadau if

Er mwyn ysgrifennu rhaglenni defnyddiol, rydym bron bob amser angen y gallu i
wirio amodau a newid ymddygiad y rhaglen yn unol â hynny. Mae
**gosodiad amodol**au yn rhoi'r gallu hwn i ni. Y ffurf symlaf yw'r
gosodiad `if`:

```python
if x > 0:
    print('x is positive')
```

Mae `if` yn allweddair Python. Mae gan osodiadau `if` yr un strwythur â
diffiniadau swyddogaeth: pennawd wedi'i ddilyn gan osodiad neu ddilyniant o
osodiadau wedi'u mewnoli a elwir yn **bloc**.

Gelwir y mynegiad Boole ar ôl `if` yn **amod**. Os yw'n wir, mae'r
gosodiadau yn y bloc mewnoledig yn rhedeg. Os nad yw, nid ydynt.

Nid oes cyfyngiad ar nifer y gosodiadau a all ymddangos yn y bloc, ond mae'n
rhaid cael o leiaf un. O bryd i'w gilydd, mae'n ddefnyddiol cael bloc nad yw'n
gwneud dim — fel arfer fel lle gwag ar gyfer cod nad ydych wedi'i ysgrifennu
eto. Yn yr achos hwnnw, gallwch ddefnyddio'r gosodiad `pass`, nad yw'n gwneud
dim.

```python
if x < 0:
    pass          # TODO: need to handle negative values!
```

Mae'r gair `TODO` mewn sylwad yn atgoffâd confensiynol fod rhywbeth sydd angen
i chi ei wneud yn ddiweddarach.

## Y Cymal else

Gall gosodiad `if` gael ail ran, a elwir yn gymal `else`. Mae'r gystrawen yn
edrych fel hyn:

```python
if x % 2 == 0:
    print('x is even')
else:
    print('x is odd')
```

Os yw'r amod yn wir, mae'r gosodiad mewnoledig cyntaf yn rhedeg; fel arall,
mae'r ail osodiad mewnoledig yn rhedeg.

Yn yr enghraifft hon, os yw `x` yn eilrif, mae'r gweddill pan rennir `x` â `2`
yn `0`, felly mae'r amod yn wir ac mae'r rhaglen yn dangos `x is even`. Os yw
`x` yn odrif, y gweddill yw `1`, felly mae'r amod yn anwir, ac mae'r rhaglen yn
dangos `x is odd`.

Gan fod yn rhaid i'r amod fod yn wir neu'n anwir, bydd union un o'r dewisiadau
amgen yn rhedeg. Gelwir y dewisiadau amgen yn **cangen**nau.

## Amodolion Cadwynol

Weithiau mae mwy na dau bosibilrwydd ac mae angen mwy na dwy gangen arnom.
Un ffordd o fynegi cyfrifiant fel hynny yw **amodol cadwynol**, sy'n
cynnwys cymal `elif`.

```python
if x < y:
    print('x is less than y')
elif x > y:
    print('x is greater than y')
else:
    print('x and y are equal')
```

Mae `elif` yn fyrfodd o "else if". Nid oes cyfyngiad ar nifer y cymalau `elif`.
Os oes cymal `else`, mae'n rhaid iddo fod ar y diwedd, ond nid oes rhaid cael
un.

Gwirir pob amod yn ei drefn. Os yw'r cyntaf yn anwir, gwirir yr un nesaf, ac yn
y blaen. Os yw un ohonynt yn wir, mae'r gangen gyfatebol yn rhedeg ac mae'r
gosodiad `if` yn dod i ben. Hyd yn oed os yw mwy nag un amod yn wir, dim ond y
gangen wir gyntaf sy'n rhedeg.

## Amodolion Nythol

Gall un amodol hefyd gael ei nythu o fewn un arall. Gallem fod wedi ysgrifennu'r
enghraifft yn yr adran flaenorol fel hyn:

```python
if x == y:
    print('x and y are equal')
else:
    if x < y:
        print('x is less than y')
    else:
        print('x is greater than y')
```

Mae gan y gosodiad `if` allanol ddwy gangen. Mae'r gangen gyntaf yn cynnwys
gosodiad syml. Mae'r ail gangen yn cynnwys gosodiad `if` arall, sydd â dwy
gangen ei hun. Mae'r ddwy gangen hynny'n osodiadau syml, er y gallent fod wedi
bod yn osodiadau amodol hefyd.

Er bod mewnoliad y gosodiadau'n gwneud y strwythur yn amlwg, gall
**amodol nythol**ion fod yn anodd eu darllen. Awgrymaf eich bod yn eu
hosgoi pan allwch.

Mae gweithredyddion rhesymegol yn aml yn rhoi ffordd o symleiddio gosodiadau
amodol nythol. Dyma enghraifft gydag amodol nythol.

```python
if 0 < x:
    if x < 10:
        print('x is a positive single-digit number.')
```

Dim ond os awn heibio i'r ddau amodol y mae'r gosodiad `print` yn rhedeg, felly
cawn yr un effaith gyda'r gweithredydd `and`.

```python
if 0 < x and x < 10:
    print('x is a positive single-digit number.')
```

Ar gyfer y math hwn o amod, mae Python yn darparu dewis mwy cryno:

```python
if 0 < x < 10:
    print('x is a positive single-digit number.')
```

## Dychweliad

Mae'n gyfreithlon i swyddogaeth alw ei hun. Efallai nad yw'n amlwg pam mae
hynny'n beth da, ond mae'n troi allan i fod yn un o'r pethau mwyaf hudolus y
gall rhaglen ei wneud. Dyma enghraifft.

```python
def countdown(n):
    if n <= 0:
        print('Blastoff!')
    else:
        print(n)
        countdown(n-1)
```

Os yw `n` yn 0 neu'n negatif, mae `countdown` yn allbynnu'r gair, "Blastoff!"
Fel arall, mae'n allbynnu `n` ac yna'n galw ei hun, gan basio `n-1` fel dadl.

Dyma beth sy'n digwydd pan alwn y swyddogaeth hon gyda'r ddadl `3`.

```python
countdown(3)
```

Mae cyflawniad `countdown` yn dechrau gyda `n=3`, ac am fod `n` yn fwy na `0`,
mae'n dangos `3`, ac yna'n galw ei hun...

> Mae cyflawniad `countdown` yn dechrau gyda `n=2`, ac am fod `n` yn fwy na `0`,
> mae'n dangos `2`, ac yna'n galw ei hun...
>
> > Mae cyflawniad `countdown` yn dechrau gyda `n=1`, ac am fod `n` yn fwy na
> > `0`, mae'n dangos `1`, ac yna'n galw ei hun...
> >
> > > Mae cyflawniad `countdown` yn dechrau gyda `n=0`, ac am nad yw `n` yn fwy
> > > na `0`, mae'n dangos "Blastoff!" ac yn dychwelyd.
> >
> > Mae'r `countdown` a gafodd `n=1` yn dychwelyd.
>
> Mae'r `countdown` a gafodd `n=2` yn dychwelyd.

Mae'r `countdown` a gafodd `n=3` yn dychwelyd.

Mae swyddogaeth sy'n galw ei hun yn **dychweliadol**. Fel enghraifft
arall, gallwn ysgrifennu swyddogaeth sy'n argraffu llinyn `n` o weithiau.

```python
def print_n_times(string, n):
    if n > 0:
        print(string)
        print_n_times(string, n-1)
```

Os yw `n` yn bositif, mae `print_n_times` yn dangos gwerth `string` ac yna'n
galw ei hun, gan basio `string` ac `n-1` fel dadleuon.

Os yw `n` yn `0` neu'n negatif, mae'r amod yn anwir ac nid yw `print_n_times`
yn gwneud dim.

Dyma sut mae'n gweithio.

```python
print_n_times('Spam ', 4)
```

Ar gyfer enghreifftiau syml fel hyn, mae'n debyg ei bod hi'n haws defnyddio
dolen `for`. Ond fe welwn enghreifftiau yn ddiweddarach sy'n anodd eu
hysgrifennu gyda dolen `for` ac yn hawdd eu hysgrifennu gyda dychweliad, felly
mae'n dda dechrau'n gynnar.

## Diagramau Pentwr ar gyfer Swyddogaethau Dychweliadol

Dyma ddiagram pentwr sy'n dangos y fframiau a grëwyd pan alwom `countdown` gyda
`n = 3`.

```python
from diagram import make_frame, Stack

frames = []
for n in [3,2,1,0]:
    d = dict(n=n)
    frame = make_frame(d, name='countdown', dy=-0.3, loc='left')
    frames.append(frame)

stack = Stack(frames, dy=-0.5)
```

```python
from diagram import diagram, adjust


width, height, x, y = [1.74, 2.04, 1.05, 1.77]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
# adjust(x, y, bbox)
```

Mae gan y pedair ffram `countdown` wahanol werthoedd ar gyfer y paramedr `n`.
Gelwir gwaelod y pentwr, lle mae `n=0`, yn **achos sylfaenol**. Nid yw'n
gwneud galwad ddychweliadol, felly nid oes rhagor o fframiau.

```python
from diagram import make_frame, Stack
from diagram import diagram, adjust

frames = []
for n in [2,1,0]:
    d = dict(string='Hello', n=n)
    frame = make_frame(d, name='print_n_times', dx=1.3, loc='left')
    frames.append(frame)

stack = Stack(frames, dy=-0.5)

width, height, x, y = [3.53, 1.54, 1.54, 1.27]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
# adjust(x, y, bbox)
```

## Dychweliad Anfeidrol

Os na fydd dychweliad byth yn cyrraedd achos sylfaenol, mae'n parhau i wneud
galwadau dychweliadol am byth, ac nid yw'r rhaglen byth yn terfynu. Gelwir hyn
yn **dychweliad anfeidrol**, ac yn gyffredinol nid yw'n syniad da. Dyma
swyddogaeth leiaf gyda dychweliad anfeidrol.

```python
def recurse():
    recurse()
```

Bob tro y gelwir `recurse`, mae'n galw ei hun, sy'n creu ffram arall. Yn Python,
mae cyfyngiad ar nifer y fframiau a all fod ar y pentwr ar yr un pryd. Os bydd
rhaglen yn mynd y tu hwnt i'r cyfyngiad, mae'n achosi gwall rhedeg.

```python
%xmode Context
```

```python
%%expect RecursionError

recurse()
```

Mae'r hanes galwadau'n dangos bod bron 3000 o fframiau ar y pentwr pan
ddigwyddodd y gwall.

Os dowch ar draws dychweliad anfeidrol ar ddamwain, adolygwch eich swyddogaeth
i gadarnhau bod achos sylfaenol nad yw'n gwneud galwad ddychweliadol. Ac os
oes achos sylfaenol, gwiriwch a ydych yn sicr o'i gyrraedd.

## Mewnbwn Bysellfwrdd

Nid yw'r rhaglenni rydym wedi'u hysgrifennu hyd yn hyn yn derbyn unrhyw fewnbwn
gan y defnyddiwr. Maent yn gwneud yr un peth bob tro.

Mae Python yn darparu swyddogaeth gynhenid o'r enw `input` sy'n stopio'r
rhaglen ac yn aros i'r defnyddiwr deipio rhywbeth. Pan fydd y defnyddiwr yn
pwyso *Return* neu *Enter*, mae'r rhaglen yn ailddechrau ac mae `input` yn
dychwelyd yr hyn a deipiodd y defnyddiwr fel llinyn.

```python
# Ateb yma
```

```python
text = input()
```

Cyn cael mewnbwn gan y defnyddiwr, efallai yr hoffech ddangos anogiad yn
dweud wrth y defnyddiwr beth i'w deipio. Gall `input` gymryd anogiad fel dadl:

```python
# Ateb yma
```

```python
name = input('What...is your name?\n')
name
```

Mae'r dilyniant `\n` ar ddiwedd yr anogiad yn cynrychioli **llinell newydd**,
sef nod arbennig sy'n achosi toriad llinell — fel hyn mae mewnbwn y defnyddiwr
yn ymddangos o dan yr anogiad.

Os ydych yn disgwyl i'r defnyddiwr deipio cyfanrif, gallwch ddefnyddio'r
swyddogaeth `int` i drosi'r gwerth a ddychwelwyd yn `int`.

```python
# Ateb yma
```

```python
prompt = 'What...is the airspeed velocity of an unladen swallow?\n'
speed = input(prompt)
speed
```

Ond os ydynt yn teipio rhywbeth nad yw'n gyfanrif, cewch wall rhedeg.

```python
%xmode Minimal
```

```python
%%expect ValueError

int(speed)
```

Fe welwn sut i drin y math hwn o wall yn ddiweddarach.

## Dadnamu

Pan ddigwydd gwall cystrawen neu wall rhedeg, mae'r neges wall yn cynnwys
llawer o wybodaeth, ond gall fod yn llethol. Fel arfer y rhannau mwyaf
defnyddiol yw:

* Pa fath o wall ydoedd, a

* Ble digwyddodd.

Mae gwallau cystrawen fel arfer yn hawdd eu canfod, ond mae ambell gocyn
hitio. Gall gwallau sy'n ymwneud â bylchau a thabiau fod yn anodd am eu bod yn
anweledig ac rydym yn gyfarwydd ag anwybyddu nhw.

```python
%%expect IndentationError
x = 5
 y = 6
```

Yn yr enghraifft hon, y broblem yw bod yr ail linell wedi'i mewnoli ag un
bwlch. Ond mae'r neges wall yn pwyntio at `y`, sy'n gamarweiniol. Mae negeseuon
gwall yn dangos ble canfuwyd y broblem, ond gallai'r gwall gwirioneddol fod yn
gynharach yn y cod.

Mae'r un peth yn wir am wallau rhedeg. Er enghraifft, tybiwch eich bod yn
ceisio trosi cymhareb yn ddecibel, fel hyn:

```python
%xmode Context
```

```python
%%expect ValueError
import math
numerator = 9
denominator = 10
ratio = numerator // denominator
decibels = 10 * math.log10(ratio)
```

Mae'r neges wall yn dangos llinell 5, ond nid oes dim byd o'i le ar y llinell
honno. Mae'r broblem yn llinell 4, sy'n defnyddio rhaniad cyfanrif yn lle
rhaniad pwynt arnawf — o ganlyniad, `0` yw gwerth `ratio`. Pan alwn
`math.log10`, cawn `ValueError` gyda'r neges `math domain error`, am nad yw
`0` yn y "parth" o ddadleuon dilys ar gyfer `math.log10`, am fod logarithm `0`
yn annelwig.

Yn gyffredinol, dylech gymryd amser i ddarllen negeseuon gwall yn ofalus, ond
peidiwch â thybio bod popeth a ddywedir yn gywir.

## Rhestr Termau'r Bennod

**dychweliad:**
Y broses o alw'r swyddogaeth sy'n cyflawni ar hyn o bryd.

**gweithredydd modwlws:**
Gweithredydd, `%`, sy'n gweithio ar gyfanrifau ac yn dychwelyd y gweddill pan
rennir un rhif ag un arall.

**mynegiad Boole:**
Mynegiad y mae ei werth naill ai'n `True` neu'n `False`.

**gweithredydd perthynol:**
Un o'r gweithredyddion sy'n cymharu ei weithredynnau: `==`, `!=`, `>`, `<`,
`>=`, a `<=`.

**gweithredydd rhesymegol:**
Un o'r gweithredyddion sy'n cyfuno mynegiadau Boole, gan gynnwys `and`, `or`,
a `not`.

**gosodiad amodol:**
Gosodiad sy'n rheoli llif cyflawniad yn dibynnu ar ryw amod.

**amod:**
Y mynegiad Boole mewn gosodiad amodol sy'n pennu pa gangen sy'n rhedeg.

**bloc:**
Un neu fwy o osodiadau wedi'u mewnoli i ddangos eu bod yn rhan o osodiad arall.

**cangen:**
Un o'r dilyniannau amgen o osodiadau mewn gosodiad amodol.

**amodol cadwynol:**
Gosodiad amodol gyda chyfres o ganghennau amgen.

**amodol nythol:**
Gosodiad amodol sy'n ymddangos yn un o ganghennau gosodiad amodol arall.

**dychweliadol:**
Mae swyddogaeth sy'n galw ei hun yn ddychweliadol.

**achos sylfaenol:**
Cangen amodol mewn swyddogaeth ddychweliadol nad yw'n gwneud galwad
ddychweliadol.

**dychweliad anfeidrol:**
Dychweliad nad oes ganddo achos sylfaenol, neu nad yw byth yn ei gyrraedd. Yn
y pen draw, mae dychweliad anfeidrol yn achosi gwall rhedeg.

**llinell newydd:**
Nod sy'n creu toriad llinell rhwng dwy ran o linyn.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

* Gofynnwch i gynorthwyydd rhithwir, "Beth yw rhai defnyddiau o'r gweithredydd
  modwlws?"

* Mae Python yn darparu gweithredyddion i gyfrifo'r gweithrediadau rhesymegol
  `and`, `or`, a `not`, ond nid oes ganddo weithredydd sy'n cyfrifo'r
  gweithrediad "neu" cyfyngol, a ysgrifennir fel arfer `xor`. Gofynnwch i
  gynorthwyydd "Beth yw'r gweithrediad rhesymegol xor a sut rwy'n ei gyfrifo
  yn Python?"

Yn y bennod hon, gwelsom ddwy ffordd o ysgrifennu gosodiad `if` gyda thair
cangen, gan ddefnyddio amodol cadwynol neu amodol nythol. Gallwch ddefnyddio
cynorthwyydd rhithwir i drosi o un i'r llall. Er enghraifft, gofynnwch i
gynorthwyydd, "Trosi'r gosodiad hwn yn amodol cadwynol."

```python
x = 5
y = 7
```

```python
if x == y:
    print('x and y are equal')
else:
    if x < y:
        print('x is less than y')
    else:
        print('x is greater than y')
```

Gofynnwch i gynorthwyydd, "Ailysgrifennu'r gosodiad hwn gydag un amodol."

```python
if 0 < x:
    if x < 10:
        print('x is a positive single-digit number.')
```

Gweler a all cynorthwyydd symleiddio'r cymhlethdod diangen hwn.

```python
if not x <= 0 and not x >= 10:
    print('x is a positive single-digit number.')
```

Dyma ymgais ar swyddogaeth ddychweliadol sy'n cyfrif i lawr yn ddau.

```python
def countdown_by_two(n):
    if n == 0:
        print('Blastoff!')
    else:
        print(n)
        countdown_by_two(n-2)
```

Mae'n ymddangos ei bod yn gweithio.

```python
countdown_by_two(6)
```

Ond mae ganddi wall. Gofynnwch i gynorthwyydd rhithwir beth sydd o'i le a sut
i'w drwsio. Gludwch y datrysiad y mae'n ei ddarparu yn ôl yma a'i brofi.

### Ymarfer

Mae'r modiwl `time` yn darparu swyddogaeth, a elwir hefyd yn `time`, sy'n
dychwelyd nifer yr eiliadau ers "epoch Unix", sef Ionawr 1, 1970, 00:00:00 UTC
(Amser Cydgysylltiedig Cyffredinol).

```python
from time import time

now = time()
now
```

Defnyddiwch raniad cyfanrif a'r gweithredydd modwlws i gyfrifo nifer y
diwrnodau ers Ionawr 1, 1970 ac amser cyfredol y dydd mewn oriau, munudau, ac
eiliadau.

Gallwch ddarllen mwy am y modiwl `time` yn
<https://docs.python.org/3/library/time.html>.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

### Ymarfer

Os rhoddir tri ffon i chi, efallai y byddwch yn gallu, neu efallai na fyddwch
yn gallu, eu trefnu'n driongl. Er enghraifft, os yw un o'r ffyn yn 12 modfedd
o hyd a'r ddwy arall yn fodfedd o hyd yr un, ni fyddwch yn gallu cael y ffyn
byr i gyfarfod yn y canol. Ar gyfer unrhyw dair hyd, mae prawf i weld a yw'n
bosibl ffurfio triongl:

> Os yw unrhyw un o'r tair hyd yn fwy na swm y ddwy arall, yna ni allwch
> ffurfio triongl. Fel arall, gallwch. (Os yw swm dwy hyd yn hafal i'r drydedd,
> maent yn ffurfio'r hyn a elwir yn driongl "ddirywiedig".)

Ysgrifennwch swyddogaeth o'r enw `is_triangle` sy'n cymryd tri chyfanrif fel
dadleuon, ac sy'n argraffu "Yes" neu "No", yn dibynnu a allwch neu na allwch
ffurfio triongl o ffyn â'r hydoedd penodol. Awgrym: Defnyddiwch amodol
cadwynol.

```python
# Ateb yma
```

Profwch eich swyddogaeth gyda'r achosion canlynol.

```python
is_triangle(4, 5, 6)   # should be Yes
```

```python
is_triangle(1, 2, 3)   # should be Yes
```

```python
is_triangle(6, 2, 3)   # should be No
```

```python
is_triangle(1, 1, 12)   # should be No
```

### Ymarfer

Beth yw allbwn y rhaglen ganlynol? Tynnwch ddiagram pentwr sy'n dangos cyflwr
y rhaglen pan fydd yn argraffu'r canlyniad.

```python
def recurse(n, s):
    if n == 0:
        print(s)
    else:
        recurse(n-1, n+s)

recurse(3, 0)
```

```python
# Ateb yma
```

```python
# Ateb yma
```

### Ymarfer

Mae'r ymarferion canlynol yn defnyddio'r modiwl `jupyturtle`, a ddisgrifiwyd ym
Mhennod 4.

Darllenwch y swyddogaeth ganlynol a gweler a allwch ddarganfod beth mae'n ei
wneud. Yna rhedwch hi a gweler a oeddech yn gywir. Addaswch werthoedd `length`,
`angle` a `factor` a gweler pa effaith sydd ganddynt ar y canlyniad. Os nad
ydych yn siŵr eich bod yn deall sut mae'n gweithio, ceisiwch ofyn i gynorthwyydd
rhithwir.

```python
from jupyturtle import forward, left, right, back

def draw(length):
    angle = 50
    factor = 0.6
    
    if length > 5:
        forward(length)
        left(angle)
        draw(factor * length)
        right(2 * angle)
        draw(factor * length)
        left(angle)
        back(length)
```

```python
# Ateb yma
```

### Ymarfer

Gofynnwch i gynorthwyydd rhithwir "Beth yw cromlin Koch?"

I dynnu cromlin Koch gyda hyd `x`, y cyfan sy'n rhaid i chi ei wneud yw

1. Tynnu cromlin Koch gyda hyd `x/3`.

2. Troi i'r chwith 60 gradd.

3. Tynnu cromlin Koch gyda hyd `x/3`.

4. Troi i'r dde 120 gradd.

5. Tynnu cromlin Koch gyda hyd `x/3`.

6. Troi i'r chwith 60 gradd.

7. Tynnu cromlin Koch gyda hyd `x/3`.

Yr eithriad yw os yw `x` yn llai na `5` — yn yr achos hwnnw, gallwch jest dynnu
llinell syth gyda hyd `x`.

Ysgrifennwch swyddogaeth o'r enw `koch` sy'n cymryd `x` fel dadl ac yn tynnu
cromlin Koch gyda'r hyd penodol.

```python
# Ateb yma
```

Dylai'r canlyniad edrych fel hyn:

```python
make_turtle(delay=0)
koch(120)
```

Unwaith y bydd gennych `koch` yn gweithio, gallwch ddefnyddio'r ddolen hon i
dynnu tair cromlin Koch ar ffurf pluen eira.

```python
make_turtle(delay=0, height=300)
for i in range(3):
    koch(120)
    right(120)
```

### Ymarfer

Mae cynorthwywyr rhithwir yn gwybod am y swyddogaethau yn y modiwl
`jupyturtle`, ond mae yna lawer o fersiynau o'r swyddogaethau hyn, gydag
gwahanol enwau, felly efallai na fydd cynorthwyydd rhithwir yn gwybod am ba un
rydych yn sôn.

I ddatrys y broblem hon, gallwch ddarparu gwybodaeth ychwanegol cyn i chi ofyn
cwestiwn. Er enghraifft, gallech ddechrau anogiad gyda "Dyma raglen sy'n
defnyddio'r modiwl `jupyturtle`," ac yna gludo un o'r enghreifftiau o'r bennod
hon. Ar ôl hynny, dylai'r cynorthwyydd rhithwir allu cynhyrchu cod sy'n
defnyddio'r modiwl hwn.

Fel enghraifft, gofynnwch i gynorthwyydd rhithwir am raglen sy'n tynnu triongl
Sierpiński. Dylai'r cod a gewch fod yn fan cychwyn da, ond efallai y bydd yn
rhaid i chi wneud ychydig o ddadnamu. Os nad yw'r ymgais gyntaf yn gweithio,
gallwch ddweud wrth y cynorthwyydd rhithwir beth ddigwyddodd a gofyn am help —
neu gallwch ei ddadnamu eich hun.

```python
# Ateb yma
```

Dyma sut y gallai'r canlyniad edrych, er y gallai'r fersiwn a gewch fod yn
wahanol.

```python
make_turtle(delay=0, height=200)

draw_sierpinski(100, 3)
```


<a id="pennod-6"></a>

# 6. Gwerthoedd Dychwelyd

Mewn penodau blaenorol, rydym wedi defnyddio swyddogaethau cynhenid — fel `abs`
a `round` — a swyddogaethau yn y modiwl math — fel `sqrt` a `pow`. Pan alwch un
o'r swyddogaethau hyn, mae'n dychwelyd gwerth y gallwch ei neilltuo i newidyn
neu ei ddefnyddio fel rhan o fynegiad.

Mae'r swyddogaethau rydym wedi'u hysgrifennu hyd yn hyn yn wahanol. Mae rhai'n
defnyddio'r swyddogaeth `print` i ddangos gwerthoedd, ac mae rhai'n defnyddio
swyddogaethau crwban i dynnu ffigurau. Ond nid ydynt yn dychwelyd gwerthoedd
rydym yn eu neilltuo i newidynnau neu'n eu defnyddio mewn mynegiadau.

Yn y bennod hon, byddwn yn gweld sut i ysgrifennu swyddogaethau sy'n dychwelyd
gwerthoedd.

## Mae Gan Rai Swyddogaethau Werthoedd Dychwelyd

Pan alwch swyddogaeth fel `math.sqrt`, gelwir y canlyniad yn **gwerth dychwelyd**.
Os yw'r alwad swyddogaeth yn ymddangos ar ddiwedd cell, mae Jupyter yn dangos y
gwerth dychwelyd ar unwaith.

```python
import math

math.sqrt(42 / math.pi)
```

Os neilltuwch y gwerth dychwelyd i newidyn, ni chaiff ei ddangos.

```python
radius = math.sqrt(42 / math.pi)
```

Ond gallwch ei ddangos yn ddiweddarach.

```python
radius
```

Neu gallwch ddefnyddio'r gwerth dychwelyd fel rhan o fynegiad.

```python
radius + math.sqrt(42 / math.pi)
```

Dyma enghraifft o swyddogaeth sy'n dychwelyd gwerth.

```python
def circle_area(radius):
    area = math.pi * radius**2
    return area
```

Mae `circle_area` yn cymryd `radius` fel paramedr ac yn cyfrifo arwynebedd
cylch gyda'r radiws hwnnw.

Mae'r llinell olaf yn osodiad `return` sy'n dychwelyd gwerth `area`.

Os galwn y swyddogaeth fel hyn, mae Jupyter yn dangos y gwerth dychwelyd.

```python
circle_area(radius)
```

Gallwn neilltuo'r gwerth dychwelyd i newidyn.

```python
a = circle_area(radius)
```

Neu ei ddefnyddio fel rhan o fynegiad.

```python
circle_area(radius) + 2 * circle_area(radius / 2)
```

Yn ddiweddarach gallwn ddangos gwerth y newidyn y neilltuwyd y canlyniad iddo.

```python
a
```

Ond ni allwn gyrchu `area`.

```python
%%expect NameError

area
```

Mae `area` yn newidyn lleol mewn swyddogaeth, felly ni allwn ei gyrchu o'r tu
allan i'r swyddogaeth.

## A Mae Gan Rai None

Os nad oes gan swyddogaeth osodiad `return`, mae'n dychwelyd `None`, sy'n
werth arbennig fel `True` a `False`. Er enghraifft, dyma'r swyddogaeth `repeat`
o Bennod 3.

```python
def repeat(word, n):
    print(word * n)
```

Os galwn hi fel hyn, mae'n dangos llinell gyntaf cân Monty Python "Finland".

```python
repeat('Finland, ', 3)
```

Mae'r swyddogaeth hon yn defnyddio'r swyddogaeth `print` i ddangos llinyn, ond
nid yw'n defnyddio gosodiad `return` i ddychwelyd gwerth. Os neilltuwn y
canlyniad i newidyn, mae'n dangos y llinyn beth bynnag.

```python
result = repeat('Finland, ', 3)
```

Ac os dangoswn werth y newidyn, cawn ddim byd.

```python
result
```

Mae gan `result` werth mewn gwirionedd, ond nid yw Jupyter yn ei ddangos. Fodd
bynnag, gallwn ei ddangos fel hyn.

```python
print(result)
```

`None` yw'r gwerth dychwelyd o `repeat`.

Nawr dyma swyddogaeth debyg i `repeat` ac eithrio bod ganddi werth dychwelyd.

```python
def repeat_string(word, n):
    return word * n
```

Sylwch y gallwn ddefnyddio mynegiad mewn gosodiad `return`, nid dim ond
newidyn.

Gyda'r fersiwn hon, gallwn neilltuo'r canlyniad i newidyn. Pan fydd y
swyddogaeth yn rhedeg, nid yw'n dangos dim byd.

```python
line = repeat_string('Spam, ', 4)
```

Ond yn ddiweddarach gallwn ddangos y gwerth a neilltuwyd i `line`.

```python
line
```

Gelwir swyddogaeth fel hon yn **swyddogaeth bur** am nad yw'n dangos
dim byd nac yn cael unrhyw effaith arall — heblaw dychwelyd gwerth.

## Gwerthoedd Dychwelyd ac Amodolion

Pe na bai Python yn darparu `abs`, gallem ei hysgrifennu fel hyn.

```python
def absolute_value(x):
    if x < 0:
        return -x
    else:
        return x
```

Os yw `x` yn negatif, mae'r gosodiad `return` cyntaf yn dychwelyd `-x` ac mae'r
swyddogaeth yn dod i ben ar unwaith. Fel arall, mae'r ail osodiad `return` yn
dychwelyd `x` ac mae'r swyddogaeth yn dod i ben. Felly mae'r swyddogaeth hon yn
gywir.

Fodd bynnag, os rhowch osodiadau `return` mewn amodol, mae'n rhaid i chi wneud
yn siŵr bod pob llwybr posibl drwy'r rhaglen yn taro gosodiad `return`. Er
enghraifft, dyma fersiwn anghywir o `absolute_value`.

```python
def absolute_value_wrong(x):
    if x < 0:
        return -x
    if x > 0:
        return x
```

Dyma beth sy'n digwydd os galwn y swyddogaeth hon gyda `0` fel dadl.

```python
absolute_value_wrong(0)
```

Cawn ddim byd! Dyma'r broblem: pan fo `x` yn `0`, nid yw'r un o'r amodau'n
wir, ac mae'r swyddogaeth yn dod i ben heb daro gosodiad `return`, sy'n golygu
mai `None` yw'r gwerth dychwelyd, felly nid yw Jupyter yn dangos dim byd.

Fel enghraifft arall, dyma fersiwn o `absolute_value` gyda gosodiad `return`
ychwanegol ar y diwedd.

```python
def absolute_value_extra_return(x):
    if x < 0:
        return -x
    else:
        return x
    
    return 'This is dead code'
```

Os yw `x` yn negatif, mae'r gosodiad `return` cyntaf yn rhedeg ac mae'r
swyddogaeth yn dod i ben. Fel arall mae'r ail osodiad `return` yn rhedeg ac mae'r
swyddogaeth yn dod i ben. Naill ffordd, nid ydym byth yn cyrraedd y trydydd
gosodiad `return` — felly ni all byth redeg.

Gelwir cod na all byth redeg yn **cod marw**. Yn gyffredinol, nid yw
cod marw'n gwneud unrhyw niwed, ond mae'n aml yn dangos camddealltwriaeth, a
gallai fod yn ddryslyd i rywun sy'n ceisio deall y rhaglen.

## Datblygiad Graddol

Wrth i chi ysgrifennu swyddogaethau mwy, efallai y gwelwch eich hun yn treulio
mwy o amser yn dadnamu. I ymdopi â rhaglenni cynyddol gymhleth, efallai yr
hoffech roi cynnig ar **datblygiad graddol**, sef ffordd o ychwanegu a
phrofi dim ond ychydig o god ar y tro.

Fel enghraifft, tybiwch eich bod am ddarganfod y pellter rhwng dau bwynt a
gynrychiolir gan y cyfesurynnau $(x_1, y_1)$ a $(x_2, y_2)$. Yn ôl theorem
Pythagoras, y pellter yw:

$$\mathrm{pellter} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

Y cam cyntaf yw ystyried sut y dylai swyddogaeth `distance` edrych yn Python —
hynny yw, beth yw'r mewnbynnau (paramedrau) a beth yw'r allbwn (gwerth
dychwelyd)?

Ar gyfer y swyddogaeth hon, y mewnbynnau yw cyfesurynnau'r pwyntiau. Y gwerth
dychwelyd yw'r pellter. Ar unwaith gallwch ysgrifennu amlinelliad o'r
swyddogaeth:

```python
def distance(x1, y1, x2, y2):
    return 0.0
```

Nid yw'r fersiwn hon yn cyfrifo pellteroedd eto — mae bob amser yn dychwelyd
sero. Ond mae'n swyddogaeth gyflawn gyda gwerth dychwelyd, sy'n golygu y
gallwch ei phrofi cyn ei gwneud yn fwy cymhleth.

I brofi'r swyddogaeth newydd, byddwn yn ei galw gyda dadleuon enghreifftiol:

```python
distance(1, 2, 4, 6)
```

Dewisais y gwerthoedd hyn fel bod y pellter llorweddol yn `3` a'r pellter
fertigol yn `4`. Felly, `5` yw'r canlyniad, hypotenws triongl ongl sgwâr
`3-4-5`. Wrth brofi swyddogaeth, mae'n ddefnyddiol gwybod yr ateb cywir.

Ar hyn o bryd rydym wedi cadarnhau bod y swyddogaeth yn rhedeg ac yn dychwelyd
gwerth, a gallwn ddechrau ychwanegu cod at y corff. Cam nesaf da yw darganfod y
gwahaniaethau `x2 - x1` ac `y2 - y1`. Dyma fersiwn sy'n storio'r gwerthoedd
hynny mewn newidynnau dros dro ac yn eu dangos.

```python
def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    print('dx is', dx)
    print('dy is', dy)
    return 0.0
```

Os yw'r swyddogaeth yn gweithio, dylai ddangos `dx is 3` a `dy is 4`. Os felly,
rydym yn gwybod bod y swyddogaeth yn cael y dadleuon cywir ac yn perfformio'r
cyfrifiant cyntaf yn gywir. Os nad yw, dim ond ychydig o linellau sydd angen eu
gwirio.

```python
distance(1, 2, 4, 6)
```

Da hyd yn hyn. Nesaf byddwn yn cyfrifo swm sgwariau `dx` a `dy`:

```python
def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    print('dsquared is: ', dsquared)
    return 0.0
```

Unwaith eto, gallwn redeg y swyddogaeth a gwirio'r allbwn, a ddylai fod yn
`25`.

```python
distance(1, 2, 4, 6)
```

Yn olaf, gallwn ddefnyddio `math.sqrt` i gyfrifo'r pellter:

```python
def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    result = math.sqrt(dsquared)
    print("result is", result)
```

A'i brofi.

```python
distance(1, 2, 4, 6)
```

Mae'r canlyniad yn gywir, ond mae'r fersiwn hon o'r swyddogaeth yn dangos y
canlyniad yn hytrach na'i ddychwelyd, felly `None` yw'r gwerth dychwelyd.

Gallwn drwsio hynny drwy ddisodli'r swyddogaeth `print` â gosodiad `return`.

```python
def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    result = math.sqrt(dsquared)
    return result
```

Mae'r fersiwn hon o `distance` yn swyddogaeth bur. Os galwn hi fel hyn, dim
ond y canlyniad a ddangosir.

```python
distance(1, 2, 4, 6)
```

Ac os neilltuwn y canlyniad i newidyn, ni ddangosir dim byd.

```python
d = distance(1, 2, 4, 6)
```

Mae'r gosodiadau `print` a ysgrifennom yn ddefnyddiol ar gyfer dadnamu, ond
unwaith y bydd y swyddogaeth yn gweithio, gallwn eu dileu. Gelwir cod fel
hynny'n **sgaffaldiau** am ei fod yn ddefnyddiol ar gyfer adeiladu'r
rhaglen ond nid yw'n rhan o'r cynnyrch terfynol.

Mae'r enghraifft hon yn dangos datblygiad graddol. Prif agweddau'r broses hon
yw:

1. Dechreuwch gyda rhaglen sy'n gweithio, gwnewch newidiadau bach, a phrofwch
   ar ôl pob newid.

2. Defnyddiwch newidynnau i ddal gwerthoedd rhyngol fel y gallwch eu dangos
   a'u gwirio.

3. Unwaith y bydd y rhaglen yn gweithio, dilëwch y sgaffaldiau.

Ar unrhyw adeg, os oes gwall, dylai fod gennych syniad da ble mae. Gall
datblygiad graddol arbed llawer o amser dadnamu i chi.

## Swyddogaethau Boole

Gall swyddogaethau ddychwelyd y gwerthoedd Boole `True` a `False`, sy'n aml yn
gyfleus ar gyfer amgáu prawf cymhleth mewn swyddogaeth. Er enghraifft, mae
`is_divisible` yn gwirio a yw `x` yn rhanadwy â `y` heb weddill.

```python
def is_divisible(x, y):
    if x % y == 0:
        return True
    else:
        return False
```

Dyma sut rydym yn ei defnyddio.

```python
is_divisible(6, 4)
```

```python
is_divisible(6, 3)
```

Y tu mewn i'r swyddogaeth, mae canlyniad y gweithredydd `==` yn Boole, felly
gallwn ysgrifennu'r swyddogaeth yn fwy cryno drwy ei ddychwelyd yn
uniongyrchol.

```python
def is_divisible(x, y):
    return x % y == 0
```

Defnyddir swyddogaethau Boole yn aml mewn gosodiadau amodol.

```python
if is_divisible(6, 2):
    print('divisible')
```

Gallai fod yn demtasiwn ysgrifennu rhywbeth fel hyn:

```python
if is_divisible(6, 2) == True:
    print('divisible')
```

Ond mae'r cymhariaeth yn ddiangen.

## Dychweliad gyda Gwerthoedd Dychwelyd

Nawr ein bod yn gallu ysgrifennu swyddogaethau â gwerthoedd dychwelyd, gallwn
ysgrifennu swyddogaethau dychweliadol gyda gwerthoedd dychwelyd, a chyda'r
gallu hwnnw, rydym wedi croesi trothwy pwysig — mae'r is-set o Python sydd
gennym bellach yn **Turing-gyflawn**, sy'n golygu y gallwn berfformio
unrhyw gyfrifiant y gellir ei ddisgrifio gan algorithm.

I ddangos dychweliad gyda gwerthoedd dychwelyd, byddwn yn gwerthuso ychydig o
swyddogaethau mathemategol a ddiffinnir yn ddychweliadol. Mae diffiniad
dychweliadol yn debyg i ddiffiniad cylchol, yn yr ystyr bod y diffiniad yn
cyfeirio at y peth sy'n cael ei ddiffinio. Nid yw diffiniad gwirioneddol
gylchol yn ddefnyddiol iawn:

> gwrthrychus: Ansoddair a ddefnyddir i ddisgrifio rhywbeth sy'n wrthrychus.

Pe baech yn gweld y diffiniad hwnnw mewn geiriadur, efallai y byddech yn
flinderus. Ar y llaw arall, os edrychwch ar ddiffiniad y swyddogaeth ffactorial,
a ddynodir â'r symbol $!$, efallai y cewch rywbeth fel hyn:

$$\begin{aligned}
0! &= 1 \\
n! &= n~(n-1)!
\end{aligned}$$

Mae'r diffiniad hwn yn dweud mai $1$ yw ffactorial $0$, ac mai $n$ wedi'i
luosi â ffactorial $n-1$ yw ffactorial unrhyw werth arall, $n$.

Os gallwch ysgrifennu diffiniad dychweliadol o rywbeth, gallwch ysgrifennu
rhaglen Python i'w werthuso. Gan ddilyn proses datblygiad graddol, byddwn yn
dechrau gyda swyddogaeth sy'n cymryd `n` fel paramedr ac sy'n dychwelyd `0`
bob amser.

```python
def factorial(n):
    return 0
```

Nawr gadewch i ni ychwanegu rhan gyntaf y diffiniad — os yw'r ddadl yn digwydd
bod yn `0`, y cyfan sydd angen i ni ei wneud yw dychwelyd `1`:

```python
def factorial(n):
    if n == 0:
        return 1
    else:
        return 0
```

Nawr gadewch i ni lenwi'r ail ran — os nad yw `n` yn `0`, mae'n rhaid i ni
wneud galwad ddychweliadol i ddarganfod ffactorial `n-1` ac yna lluosi'r
canlyniad â `n`:

```python
def factorial(n):
    if n == 0:
        return 1
    else:
        recurse = factorial(n-1)
        return n * recurse
```

Mae llif cyflawniad y rhaglen hon yn debyg i lif `countdown` ym Mhennod 5. Os
galwn `factorial` gyda'r gwerth `3`:

Gan nad yw `3` yn `0`, cymerwn yr ail gangen a chyfrifo ffactorial `n-1`...

> Gan nad yw `2` yn `0`, cymerwn yr ail gangen a chyfrifo ffactorial `n-1`...
>
> > Gan nad yw `1` yn `0`, cymerwn yr ail gangen a chyfrifo ffactorial `n-1`...
> >
> > > Gan fod `0` yn hafal i `0`, cymerwn y gangen gyntaf a dychwelyd `1` heb
> > > wneud rhagor o alwadau dychweliadol.
> >
> > Lluosir y gwerth dychwelyd, `1`, â `n`, sef `1`, a dychwelir y canlyniad.
>
> Lluosir y gwerth dychwelyd, `1`, â `n`, sef `2`, a dychwelir y canlyniad.

Lluosir y gwerth dychwelyd `2` â `n`, sef `3`, ac mae'r canlyniad, `6`, yn
dod yn werth dychwelyd yr alwad swyddogaeth a ddechreuodd y broses gyfan.

Mae'r ffigur canlynol yn dangos y diagram pentwr ar gyfer y dilyniant hwn o
alwadau swyddogaeth.

```python
from diagram import Frame, Stack, make_binding

main = Frame([], name='__main__', loc='left')
frames = [main]

ns = 3, 2, 1
recurses = 2, 1, 1
results = 6, 2, 1

for n, recurse, result in zip(ns, recurses, results):
    binding1 = make_binding('n', n)
    binding2 = make_binding('recurse', recurse)
    frame = Frame([binding1, binding2], 
                  name='factorial', value=result,
                  loc='left', dx=1.2)
    frames.append(frame)
    
binding1 = make_binding('n', 0)
frame = Frame([binding1], name='factorial', value=1, 
              shim=1.2, loc='left', dx=1.4)
frames.append(frame)

stack = Stack(frames, dy=-0.45)
```

```python
from diagram import diagram, adjust

width, height, x, y = [2.74, 2.26, 0.73, 2.05]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
# adjust(x, y, bbox)
```

Dangosir y gwerthoedd dychwelyd yn cael eu pasio'n ôl i fyny'r pentwr. Ym mhob
ffram, y gwerth dychwelyd yw lluoswm `n` a `recurse`.

Yn y ffram olaf, nid yw'r newidyn lleol `recurse` yn bodoli am nad yw'r gangen
sy'n ei greu yn rhedeg.

## Naid o Ffydd

Dilyn llif cyflawniad yw un ffordd o ddarllen rhaglenni, ond gall ddod yn
llethol yn gyflym. Dewis arall yw'r hyn a alwaf y "naid o ffydd". Pan ddewch
at alwad swyddogaeth, yn hytrach na dilyn llif cyflawniad, rydych yn *tybio*
bod y swyddogaeth yn gweithio'n gywir ac yn dychwelyd y canlyniad cywir.

Mewn gwirionedd, rydych eisoes yn ymarfer y naid o ffydd hon wrth ddefnyddio
swyddogaethau cynhenid. Pan alwch `abs` neu `math.sqrt`, nid ydych yn archwilio
cyrff y swyddogaethau hynny — rydych jest yn tybio eu bod yn gweithio.

Mae'r un peth yn wir pan alwch un o'ch swyddogaethau eich hun. Er enghraifft,
yn gynharach ysgrifennom swyddogaeth o'r enw `is_divisible` sy'n penderfynu a
yw un rhif yn rhanadwy ag un arall. Unwaith y byddwn yn argyhoeddi ein hunain
bod y swyddogaeth hon yn gywir, gallwn ei defnyddio heb edrych ar y corff eto.

Mae'r un peth yn wir am raglenni dychweliadol. Pan ddewch at yr alwad
ddychweliadol, yn hytrach na dilyn llif cyflawniad, dylech dybio bod yr alwad
ddychweliadol yn gweithio ac yna gofyn i chi'ch hun, "Gan dybio y gallaf
gyfrifo ffactorial $n-1$, a allaf gyfrifo ffactorial $n$?" Mae diffiniad
dychweliadol ffactorial yn awgrymu y gallwch, drwy luosi â $n$.

Wrth gwrs, mae braidd yn rhyfedd tybio bod y swyddogaeth yn gweithio'n gywir
pan nad ydych wedi gorffen ei hysgrifennu, ond dyna pam y'i gelwir yn naid o
ffydd!

<a id="section_fibonacci"></a>

## Fibonacci

Ar ôl `factorial`, enghraifft fwyaf cyffredin swyddogaeth ddychweliadol yw
`fibonacci`, sydd â'r diffiniad canlynol:

$$\begin{aligned}
\mathrm{fibonacci}(0) &= 0 \\
\mathrm{fibonacci}(1) &= 1 \\
\mathrm{fibonacci}(n) &= \mathrm{fibonacci}(n-1) + \mathrm{fibonacci}(n-2)
\end{aligned}$$

Wedi'i gyfieithu i Python, mae'n edrych fel hyn:

```python
def fibonacci(n):
    if n == 0:
        return 0
    elif  n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
```

Os ceisiwch ddilyn llif cyflawniad yma, hyd yn oed ar gyfer gwerthoedd bach o
$n$, mae eich pen yn ffrwydro. Ond yn ôl y naid o ffydd, os tybiwch fod y ddwy
alwad ddychweliadol yn gweithio'n gywir, gallwch fod yn hyderus bod y gosodiad
`return` olaf yn gywir.

Fel sylw ymylol, mae'r ffordd hon o gyfrifo rhifau Fibonacci yn aneffeithlon
iawn. Ym Mhennod 10 byddaf yn esbonio pam ac yn awgrymu ffordd o'i wella.

## Gwirio Mathau

Beth sy'n digwydd os galwn `factorial` a rhoi `1.5` iddi fel dadl?

```python
%%expect RecursionError

factorial(1.5)
```

Mae'n edrych fel dychweliad anfeidrol. Sut all hynny fod? Mae gan y
swyddogaeth achosion sylfaenol pan fo `n == 1` neu `n == 0`. Ond os nad yw `n`
yn gyfanrif, gallwn *fethu* â chyrraedd yr achos sylfaenol a dychwelyd am byth.

Yn yr enghraifft hon, gwerth cychwynnol `n` yw `1.5`. Yn yr alwad ddychweliadol
gyntaf, gwerth `n` yw `0.5`. Yn y nesaf, mae'n `-0.5`. O'r fan honno, mae'n
mynd yn llai (yn fwy negatif), ond ni fydd byth yn `0`.

I osgoi dychweliad anfeidrol gallwn ddefnyddio'r swyddogaeth gynhenid
`isinstance` i wirio math y ddadl. Dyma sut rydym yn gwirio a yw gwerth yn
gyfanrif.

```python
isinstance(3, int)
```

```python
isinstance(1.5, int)
```

Nawr dyma fersiwn o `factorial` gyda gwirio gwallau.

```python
def factorial(n):
    if not isinstance(n, int):
        print('factorial is only defined for integers.')
        return None
    elif n < 0:
        print('factorial is not defined for negative numbers.')
        return None
    elif n == 0:
        return 1
    else:
        return n * factorial(n-1)
```

Yn gyntaf mae'n gwirio a yw `n` yn gyfanrif. Os nad yw, mae'n dangos neges wall ac yn dychwelyd `None`.

```python
factorial('crunchy frog')
```

Yna mae'n gwirio a yw `n` yn negatif. Os felly, mae'n dangos neges wall ac yn
dychwelyd `None`.

```python
factorial(-2)
```

Os awn heibio i'r ddau wiriad, rydym yn gwybod bod `n` yn gyfanrif
anghnegyddol, felly gallwn fod yn hyderus y bydd y dychweliad yn terfynu.
Gelwir gwirio paramedrau swyddogaeth i wneud yn siŵr bod ganddynt y mathau a'r
gwerthoedd cywir yn **dilysu mewnbwn**.

<a id="section_debugging_factorial"></a>

## Dadnamu

Mae rhannu rhaglen fawr yn swyddogaethau llai yn creu mannau gwirio naturiol
ar gyfer dadnamu. Os nad yw swyddogaeth yn gweithio, mae tri phosibilrwydd i'w
hystyried:

* Mae rhywbeth o'i le ar y dadleuon y mae'r swyddogaeth yn eu cael — hynny
  yw, mae rhag-amod wedi'i dorri.

* Mae rhywbeth o'i le ar y swyddogaeth — hynny yw, mae ôl-amod wedi'i dorri.

* Mae'r galwr yn gwneud rhywbeth o'i le gyda'r gwerth dychwelyd.

I ddiystyru'r posibilrwydd cyntaf, gallwch ychwanegu gosodiad `print` ar
ddechrau'r swyddogaeth sy'n dangos gwerthoedd y paramedrau (ac efallai eu
mathau). Neu gallwch ysgrifennu cod sy'n gwirio'r rhag-amodau'n benodol.

Os yw'r paramedrau'n edrych yn iawn, gallwch ychwanegu gosodiad `print` cyn
pob gosodiad `return` a dangos y gwerth dychwelyd. Os yn bosibl, galwch y
swyddogaeth gyda dadleuon sy'n ei gwneud yn hawdd gwirio'r canlyniad.

Os yw'r swyddogaeth i'w gweld yn gweithio, edrychwch ar yr alwad swyddogaeth i
wneud yn siŵr bod y gwerth dychwelyd yn cael ei ddefnyddio'n gywir — neu ei
ddefnyddio o gwbl!

Gall ychwanegu gosodiadau `print` ar ddechrau a diwedd swyddogaeth helpu i
wneud llif cyflawniad yn fwy gweladwy. Er enghraifft, dyma fersiwn o
`factorial` gyda gosodiadau print:

```python
def factorial(n):
    space = ' ' * (4 * n)
    print(space, 'factorial', n)
    if n == 0:
        print(space, 'returning 1')
        return 1
    else:
        recurse = factorial(n-1)
        result = n * recurse
        print(space, 'returning', result)
        return result
```

Mae `space` yn llinyn o nodau bwlch sy'n rheoli mewnoliad yr allbwn. Dyma
ganlyniad `factorial(3)`:

```python
factorial(3)
```

Os ydych wedi drysu ynghylch llif cyflawniad, gall y math hwn o allbwn fod yn
ddefnyddiol. Mae'n cymryd peth amser i ddatblygu sgaffaldiau effeithiol, ond
gall ychydig o sgaffaldiau arbed llawer o ddadnamu.

## Rhestr Termau'r Bennod

**gwerth dychwelyd:**
Canlyniad swyddogaeth. Os defnyddir galwad swyddogaeth fel mynegiad, y gwerth
dychwelyd yw gwerth y mynegiad.

**swyddogaeth bur:**
Swyddogaeth nad yw'n dangos dim byd nac yn cael unrhyw effaith arall, heblaw
dychwelyd gwerth dychwelyd.

**cod marw:**
Rhan o raglen na all byth redeg, yn aml am ei bod yn ymddangos ar ôl gosodiad
`return`.

**datblygiad graddol:**
Cynllun datblygu rhaglenni a fwriedir i osgoi dadnamu drwy ychwanegu a phrofi
dim ond ychydig o god ar y tro.

**sgaffaldiau:**
Cod a ddefnyddir yn ystod datblygiad rhaglen ond nad yw'n rhan o'r fersiwn
derfynol.

**Turing-gyflawn:**
Mae iaith, neu is-set o iaith, yn Turing-gyflawn os gall berfformio unrhyw
gyfrifiant y gellir ei ddisgrifio gan algorithm.

**dilysu mewnbwn:**
Gwirio paramedrau swyddogaeth i wneud yn siŵr bod ganddynt y mathau a'r
gwerthoedd cywir.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn y bennod hon, gwelsom swyddogaeth anghywir a all ddod i ben heb ddychwelyd
gwerth.

```python
def absolute_value_wrong(x):
    if x < 0:
        return -x
    if x > 0:
        return x
```

A fersiwn o'r un swyddogaeth sydd â chod marw ar y diwedd.

```python
def absolute_value_extra_return(x):
    if x < 0:
        return -x
    else:
        return x
    
    return 'This is dead code.'
```

A gwelsom yr enghraifft ganlynol, sy'n gywir ond nad yw'n idiomatig.

```python
def is_divisible(x, y):
    if x % y == 0:
        return True
    else:
        return False
```

Gofynnwch i gynorthwyydd rhithwir beth sydd o'i le gyda phob un o'r
swyddogaethau hyn a gweler a all nodi'r gwallau neu wella'r arddull.

Yna gofynnwch "Ysgrifennwch swyddogaeth sy'n cymryd cyfesurynnau dau bwynt ac
yn cyfrifo'r pellter rhyngddynt." Gweler a yw'r canlyniad yn debyg i'r fersiwn
o `distance` a ysgrifennom yn y bennod hon.

### Ymarfer

Defnyddiwch ddatblygiad graddol i ysgrifennu swyddogaeth o'r enw `hypot` sy'n
dychwelyd hyd hypotenws triongl ongl sgwâr o gael hydoedd y ddwy goes arall
fel dadleuon.

Sylwch: Mae swyddogaeth yn y modiwl math o'r enw `hypot` sy'n gwneud yr un
peth, ond ni ddylech ei defnyddio ar gyfer yr ymarfer hwn!

Hyd yn oed os gallwch ysgrifennu'r swyddogaeth yn gywir y tro cyntaf,
dechreuwch gyda swyddogaeth sy'n dychwelyd `0` bob amser ac ymarferwch wneud
newidiadau bach, gan brofi wrth fynd. Pan fyddwch wedi gorffen, dylai'r
swyddogaeth ond ddychwelyd gwerth — ni ddylai ddangos unrhyw beth.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

### Ymarfer

Ysgrifennwch swyddogaeth Boole, `is_between(x, y, z)`, sy'n dychwelyd `True`
os yw $x < y < z$ neu os yw $z < y < x$, a `False` fel arall.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich swyddogaeth.

```python
is_between(1, 2, 3)  # should be True
```

```python
is_between(3, 2, 1)  # should be True
```

```python
is_between(1, 3, 2)  # should be False
```

```python
is_between(2, 3, 1)  # should be False
```

### Ymarfer

Diffinnir swyddogaeth Ackermann, $A(m, n)$, fel:

$$\begin{aligned}
A(m, n) = \begin{cases} 
              n+1 & \mbox{if } m = 0 \\ 
        A(m-1, 1) & \mbox{if } m > 0 \mbox{ and } n = 0 \\ 
A(m-1, A(m, n-1)) & \mbox{if } m > 0 \mbox{ and } n > 0.
\end{cases} 
\end{aligned}$$

Ysgrifennwch swyddogaeth o'r enw `ackermann` sy'n gwerthuso swyddogaeth
Ackermann. Beth sy'n digwydd os galwch `ackermann(5, 5)`?

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich swyddogaeth.

```python
ackermann(3, 2)  # should be 29
```

```python
ackermann(3, 3)  # should be 61
```

```python
ackermann(3, 4)  # should be 125
```

Os galwch y swyddogaeth hon gyda gwerthoedd mwy na 4, cewch `RecursionError`.

```python
%%expect RecursionError

ackermann(5, 5)
```

I weld pam, ychwanegwch osodiad print ar ddechrau'r swyddogaeth i ddangos
gwerthoedd y paramedrau, ac yna rhedwch yr enghreifftiau eto.

### Ymarfer

Mae rhif, $a$, yn bŵer o $b$ os yw'n rhanadwy â $b$ ac mae $a/b$ yn bŵer o
$b$. Ysgrifennwch swyddogaeth o'r enw `is_power` sy'n cymryd paramedrau `a` a
`b` ac yn dychwelyd `True` os yw `a` yn bŵer o `b`. Sylwch: bydd yn rhaid i
chi feddwl am yr achos sylfaenol.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich swyddogaeth.

```python
is_power(65536, 2)   # should be True
```

```python
is_power(27, 3)  # should be True
```

```python
is_power(24, 2)  # should be False
```

```python
is_power(1, 17)   # should be True
```

### Ymarfer

Rhanwr cyffredin mwyaf (GCD) $a$ a $b$ yw'r rhif mwyaf sy'n rhannu'r ddau heb
weddill.

Un ffordd o ddarganfod GCD dau rif yw seiliedig ar yr arsylwad, os yw $r$ yn
weddill pan rennir $a$ â $b$, bod $gcd(a, b) = gcd(b, r)$. Fel achos
sylfaenol, gallwn ddefnyddio $gcd(a, 0) = a$.

Ysgrifennwch swyddogaeth o'r enw `gcd` sy'n cymryd paramedrau `a` a `b` ac
sy'n dychwelyd eu rhanwr cyffredin mwyaf.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich swyddogaeth.

```python
gcd(12, 8)    # should be 4
```

```python
gcd(13, 17)   # should be 1
```


<a id="pennod-7"></a>

# 7. Iteriad a Chwilio

Yn 1939 cyhoeddodd Ernest Vincent Wright nofel 50,000 gair o'r enw *Gadsby* nad
yw'n cynnwys y llythyren "e". Gan mai "e" yw'r llythyren fwyaf cyffredin yn
Saesneg, mae ysgrifennu hyd yn oed ychydig eiriau heb ei defnyddio'n anodd. I
gael syniad o ba mor anodd, yn y bennod hon byddwn yn cyfrifo'r ffracsiwn o
eiriau Saesneg sydd ag o leiaf un "e".

I wneud hynny, byddwn yn defnyddio gosodiadau `for` i ddolennu drwy'r
llythrennau mewn llinyn a'r geiriau mewn ffeil, a byddwn yn diweddaru
newidynnau mewn dolen i gyfrif nifer y geiriau sy'n cynnwys "e". Byddwn yn
defnyddio'r gweithredydd `in` i wirio a yw llythyren yn ymddangos mewn gair, a
byddwch yn dysgu patrwm rhaglennu o'r enw "chwiliad llinol".

Fel ymarfer, byddwch yn defnyddio'r arfau hyn i ddatrys pos geiriau o'r enw
"Spelling Bee".

## Dolenni a Llinynnau

Ym Mhennod 3 gwelsom ddolen `for` sy'n defnyddio'r swyddogaeth `range` i
ddangos dilyniant o rifau.

```python
for i in range(3):
    print(i, end=' ')
```

Mae'r fersiwn hon yn defnyddio'r ddadl allweddair `end` fel bod y swyddogaeth
`print` yn rhoi bwlch ar ôl pob rhif yn hytrach na llinell newydd.

Gallwn hefyd ddefnyddio dolen `for` i ddangos y llythrennau mewn llinyn.

```python
for letter in 'Gadsby':
    print(letter, end=' ')
```

Sylwch i mi newid enw'r newidyn o `i` i `letter`, sy'n rhoi mwy o wybodaeth
am y gwerth y mae'n cyfeirio ato. Gelwir y newidyn a ddiffinnir mewn dolen
`for` yn **newidyn dolen**.

Nawr ein bod yn gallu dolennu drwy'r llythrennau mewn gair, gallwn wirio a
yw'n cynnwys y llythyren "e".

```python
for letter in "Gadsby":
    if letter == 'E' or letter == 'e':
        print('This word has an "e"')
```

Cyn i ni fynd ymlaen, gadewch i ni amgáu'r ddolen honno mewn swyddogaeth.

```python
def has_e():
    for letter in "Gadsby":
        if letter == 'E' or letter == 'e':
            print('This word has an "e"')
```

A gadewch i ni ei gwneud yn swyddogaeth bur sy'n dychwelyd `True` os yw'r gair
yn cynnwys "e" a `False` fel arall.

```python
def has_e():
    for letter in "Gadsby":
        if letter == 'E' or letter == 'e':
            return True
    return False
```

Gallwn ei chyffredinoli i gymryd y gair fel paramedr.

```python
def has_e(word):
    for letter in word:
        if letter == 'E' or letter == 'e':
            return True
    return False
```

Nawr gallwn ei phrofi fel hyn:

```python
has_e('Gadsby')
```

```python
has_e('Emma')
```

## Darllen y Rhestr Eiriau

I weld sawl gair sy'n cynnwys "e", bydd angen rhestr eiriau arnom. Yr un y
byddwn yn ei defnyddio yw rhestr o tua 114,000 o eiriau croesair swyddogol;
hynny yw, geiriau a ystyrir yn ddilys mewn posau croesair a gemau geiriau
eraill.

Mae'r gell ganlynol yn lawrlwytho'r rhestr eiriau, sy'n fersiwn addasedig o
restr a gasglwyd ac a gyfrannwyd i'r parth cyhoeddus gan Grady Ward fel rhan o
brosiect geiriadur Moby (gweler
<http://wikipedia.org/wiki/Moby_Project>).

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

Mae'r rhestr eiriau mewn ffeil o'r enw `words.txt`, a lawrlwythir yn y
llyfr nodiadau ar gyfer y bennod hon. I'w darllen, byddwn yn defnyddio'r
swyddogaeth gynhenid `open`, sy'n cymryd enw'r ffeil fel paramedr ac yn
dychwelyd **gwrthrych ffeil** y gallwn ei ddefnyddio i ddarllen y
ffeil.

```python
file_object = open('words.txt')
```

Mae'r gwrthrych ffeil yn darparu swyddogaeth o'r enw `readline`, sy'n darllen
nodau o'r ffeil nes iddi gyrraedd llinell newydd ac yn dychwelyd y canlyniad
fel llinyn:

```python
file_object.readline()
```

Sylwch fod y gystrawen ar gyfer galw `readline` yn wahanol i swyddogaethau
rydym wedi'u gweld hyd yn hyn. Mae hynny am ei bod yn **dull**, sef
swyddogaeth sy'n gysylltiedig â gwrthrych. Yn yr achos hwn mae `readline`
ynghlwm wrth y gwrthrych ffeil, felly rydym yn ei galw gan ddefnyddio enw'r
gwrthrych, y gweithredydd dot, ac enw'r dull.

Y gair cyntaf yn y rhestr yw "aa", math o lafa. Mae'r dilyniant `\n` yn
cynrychioli'r nod llinell newydd sy'n gwahanu'r gair hwn oddi wrth y nesaf.

Mae'r gwrthrych ffeil yn cadw golwg ar ble mae yn y ffeil, felly os galwch
`readline` eto, cewch y gair nesaf:

```python
line = file_object.readline()
line
```

I dynnu'r llinell newydd o ddiwedd y gair, gallwn ddefnyddio `strip`, sy'n
ddull sy'n gysylltiedig â llinynnau, felly gallwn ei alw fel hyn.

```python
word = line.strip()
word
```

Mae `strip` yn tynnu nodau gwag — gan gynnwys bylchau, tabiau, a llinellau
newydd — o ddechrau a diwedd y llinyn.

Gallwch hefyd ddefnyddio gwrthrych ffeil fel rhan o ddolen `for`. Mae'r
rhaglen hon yn darllen `words.txt` ac yn argraffu pob gair, un bob llinell:

```python
for line in open('words.txt'):
    word = line.strip()
    print(word)
```

Nawr ein bod yn gallu darllen y rhestr eiriau, y cam nesaf yw eu cyfrif. I
wneud hynny, bydd angen y gallu i ddiweddaru newidynnau.

## Diweddaru Newidynnau

Fel y gwnaethoch efallai ddarganfod, mae'n gyfreithlon gwneud mwy nag un
neilltuad i'r un newidyn. Mae neilltuad newydd yn gwneud i newidyn presennol
gyfeirio at werth newydd (a pheidio â chyfeirio at yr hen werth).

Er enghraifft, dyma neilltuad cychwynnol sy'n creu newidyn.

```python
x = 5
x
```

A dyma neilltuad sy'n newid gwerth newidyn.

```python
x = 7
x
```

Mae'r ffigur canlynol yn dangos sut mae'r neilltuadau hyn yn edrych mewn
diagram cyflwr.

```python
from diagram import make_rebind, draw_bindings

bindings = make_rebind('x', [5, 7])
```

```python
from diagram import diagram, adjust

width, height, x, y = [0.54, 0.61, 0.07, 0.45]
ax = diagram(width, height)
bbox = draw_bindings(bindings, ax, x, y)
# adjust(x, y, bbox)
```

Mae'r saeth ddotiog yn dangos nad yw `x` yn cyfeirio at `5` mwyach. Mae'r
saeth solet yn dangos ei bod bellach yn cyfeirio at `7`.

Math cyffredin o neilltuad yw **diweddariad**, lle mae gwerth newydd
y newidyn yn dibynnu ar yr hen un.

```python
x = 7
```

```python
x = x + 1
x
```

Mae'r gosodiad hwn yn golygu "cymerwch werth cyfredol `x`, ychwanegwch un, a
neilltuwch y canlyniad yn ôl i `x`."

Os ceisiwch ddiweddaru newidyn nad yw'n bodoli, cewch wall, am fod Python yn
gwerthuso'r mynegiad ar y dde cyn iddo neilltuo gwerth i'r newidyn ar y
chwith.

```python
%%expect NameError

z = z + 1
```

Cyn y gallwch ddiweddaru newidyn, mae'n rhaid i chi ei **cychwyn**,
fel arfer gyda neilltuad syml:

```python
z = 0
z = z + 1
z
```

Gelwir cynyddu gwerth newidyn yn **cynyddu**; gelwir lleihau'r gwerth
yn **lleihau**. Am fod y gweithrediadau hyn mor gyffredin, mae Python
yn darparu **gweithredydd neilltuo estynedig**ion sy'n diweddaru
newidyn yn fwy cryno. Er enghraifft, mae'r gweithredydd `+=` yn cynyddu
newidyn gan y swm penodol.

```python
z += 2
z
```

Mae gweithredyddion neilltuo estynedig ar gyfer y gweithredyddion rhifyddol
eraill, gan gynnwys `-=` a `*=`.

## Dolennu a Chyfrif

Mae'r rhaglen ganlynol yn cyfrif nifer y geiriau yn y rhestr eiriau.

```python
total = 0

for line in open('words.txt'):
    word = line.strip()
    total += 1
```

Mae'n dechrau drwy gychwyn `total` i `0`. Bob tro drwy'r ddolen, mae'n cynyddu
`total` gan `1`. Felly pan fydd y ddolen yn dod i ben, mae `total` yn cyfeirio
at gyfanswm nifer y geiriau.

```python
total
```

Gelwir newidyn fel hwn, a ddefnyddir i gyfrif nifer y troeon y mae rhywbeth yn
digwydd, yn **cyfrif**.

Gallwn ychwanegu ail gyfrif at y rhaglen i gadw golwg ar nifer y geiriau sy'n
cynnwys "e".

```python
total = 0
count = 0

for line in open('words.txt'):
    word = line.strip()
    total = total + 1
    if has_e(word):
        count += 1
```

Gadewch i ni weld faint o eiriau sy'n cynnwys "e".

```python
count
```

Fel canran o `total`, mae tua dwy ran o dair o'r geiriau'n defnyddio'r
llythyren "e".

```python
count / total * 100
```

Felly gallwch ddeall pam ei bod yn anodd llunio llyfr heb ddefnyddio
unrhyw eiriau o'r fath.

## Y Gweithredydd in

Mae'r fersiwn o `has_e` a ysgrifennom yn y bennod hon yn fwy cymhleth nag
sydd angen. Mae Python yn darparu gweithredydd, `in`, sy'n gwirio a yw nod yn
ymddangos mewn llinyn.

```python
word = 'Gadsby'
'e' in word
```

Felly gallwn ailysgrifennu `has_e` fel hyn.

```python
def has_e(word):
    if 'E' in word or 'e' in word:
        return True
    else:
        return False
```

Ac am fod gan amod y gosodiad `if` werth Boole, gallwn ddileu'r gosodiad `if`
a dychwelyd y Boole yn uniongyrchol.

```python
def has_e(word):
    return 'E' in word or 'e' in word
```

Gallwn symleiddio'r swyddogaeth hon hyd yn oed yn fwy gan ddefnyddio'r dull
`lower`, sy'n trosi'r llythrennau mewn llinyn yn llythrennau bach. Dyma
enghraifft.

```python
word.lower()
```

Mae `lower` yn gwneud llinyn newydd — nid yw'n addasu'r llinyn presennol —
felly nid yw gwerth `word` yn newid.

```python
word
```

Dyma sut gallwn ddefnyddio `lower` yn `has_e`.

```python
def has_e(word):
    return 'e' in word.lower()
```

```python
has_e('Gadsby')
```

```python
has_e('Emma')
```

## Chwilio

Ar sail y fersiwn symlach hon o `has_e`, gadewch i ni ysgrifennu swyddogaeth
fwy cyffredinol o'r enw `uses_any` sy'n cymryd ail baramedr sy'n llinyn o
lythrennau. Mae'n dychwelyd `True` os yw'r gair yn defnyddio unrhyw un o'r
llythrennau a `False` fel arall.

```python
def uses_any(word, letters):
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Dyma enghraifft lle mae'r canlyniad yn `True`.

```python
uses_any('banana', 'aeiou')
```

Ac un arall lle mae'n `False`.

```python
uses_any('apple', 'xyz')
```

Mae `uses_any` yn trosi `word` a `letters` yn llythrennau bach, felly mae'n
gweithio gydag unrhyw gyfuniad o briflythrennau a llythrennau bach.

```python
uses_any('Banana', 'AEIOU')
```

Mae strwythur `uses_any` yn debyg i `has_e`. Mae'n dolennu drwy'r llythrennau
yn `word` ac yn eu gwirio fesul un. Os yw'n darganfod un sy'n ymddangos yn
`letters`, mae'n dychwelyd `True` ar unwaith. Os yw'n mynd yr holl ffordd
drwy'r ddolen heb ddarganfod yr un, mae'n dychwelyd `False`.

Gelwir y patrwm hwn yn **chwiliad llinol**. Yn yr ymarferion ar
ddiwedd y bennod hon, byddwch yn ysgrifennu rhagor o swyddogaethau sy'n
defnyddio'r patrwm hwn.

## Doctest

Ym Mhennod 4 ([Llinynnau Dogfennu](#section_docstring)) defnyddiom linyn dogfennu i ddogfennu
swyddogaeth — hynny yw, i esbonio beth mae'n ei wneud. Mae hefyd yn bosibl
defnyddio llinyn dogfennu i *brofi* swyddogaeth. Dyma fersiwn o `uses_any`
gyda llinyn dogfennu sy'n cynnwys profion.

```python
def uses_any(word, letters):
    """Checks if a word uses any of a list of letters.
    
    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Mae pob prawf yn dechrau gyda `>>>`, a ddefnyddir fel anogiad mewn rhai
amgylcheddau Python i nodi ble gall y defnyddiwr deipio cod. Mewn doctest,
caiff yr anogiad ei ddilyn gan fynegiad, fel arfer galwad swyddogaeth. Mae'r
llinell ganlynol yn dangos y gwerth y dylai fod gan y mynegiad os yw'r
swyddogaeth yn gweithio'n gywir.

Yn yr enghraifft gyntaf, mae `'banana'` yn defnyddio `'a'`, felly dylai'r
canlyniad fod yn `True`. Yn yr ail enghraifft, nid yw `'apple'` yn defnyddio
unrhyw un o `'xyz'`, felly dylai'r canlyniad fod yn `False`.

I redeg y profion hyn, mae'n rhaid i ni fewnforio'r modiwl `doctest` a rhedeg
swyddogaeth o'r enw `run_docstring_examples`. I wneud y swyddogaeth hon yn
haws ei defnyddio, ysgrifennais y swyddogaeth ganlynol, sy'n cymryd gwrthrych swyddogaeth fel dadl.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)
```

Nid ydym wedi dysgu am `globals` ac `__name__` eto — gallwch eu hanwybyddu.
Nawr gallwn brofi `uses_any` fel hyn.

```python
run_doctests(uses_any)
```

Mae `run_doctests` yn darganfod y mynegiadau yn y llinyn dogfennu ac yn eu
gwerthuso. Os yw'r canlyniad yn werth disgwyliedig, mae'r prawf yn
**llwyddo**. Fel arall mae'n **methu**.

Os yw pob prawf yn llwyddo, nid yw `run_doctests` yn dangos unrhyw allbwn —
yn yr achos hwnnw, dim newyddion yw newyddion da. I weld beth sy'n digwydd
pan fydd prawf yn methu, dyma fersiwn anghywir o `uses_any`.

```python
def uses_any_incorrect(word, letters):
    """Checks if a word uses any of a list of letters.
    
    >>> uses_any_incorrect('banana', 'aeiou')
    True
    >>> uses_any_incorrect('apple', 'xyz')
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
        else:
            return False     # INCORRECT!
```

A dyma beth sy'n digwydd pan brofwn hi.

```python
run_doctests(uses_any_incorrect)
```

Mae'r allbwn yn cynnwys yr enghraifft a fethodd, y gwerth yr oedd disgwyl i'r
swyddogaeth ei gynhyrchu, a'r gwerth a gynhyrchodd y swyddogaeth mewn
gwirionedd.

Os nad ydych yn siŵr pam methodd y prawf hwn, cewch gyfle i'w ddadnamu fel
ymarfer.

## Rhestr Termau'r Bennod

**newidyn dolen:**
Newidyn a ddiffinnir ym mhennawd dolen `for`.

**gwrthrych ffeil:**
Gwrthrych sy'n cynrychioli ffeil agored ac yn cadw golwg ar ba rannau o'r
ffeil sydd wedi'u darllen neu eu hysgrifennu.

**dull:**
Swyddogaeth sy'n gysylltiedig â gwrthrych ac a elwir gan ddefnyddio'r
gweithredydd dot.

**diweddariad:**
Gosodiad neilltuad sy'n rhoi gwerth newydd i newidyn sydd eisoes yn bodoli, yn
hytrach na chreu newidyn newydd.

**cychwyn:**
Creu newidyn newydd a rhoi gwerth iddo.

**cynyddu:**
Cynyddu gwerth newidyn.

**lleihau:**
Lleihau gwerth newidyn.

**cyfrif:**
Newidyn a ddefnyddir i gyfrif rhywbeth, fel arfer wedi'i gychwyn i sero ac yna
wedi'i gynyddu.

**chwiliad llinol:**
Patrwm cyfrifiadurol sy'n chwilio drwy ddilyniant o elfennau ac yn stopio pan
ddarganfyddir yr hyn y mae'n chwilio amdano.

**llwyddo:**
Os yw prawf yn rhedeg a'r canlyniad fel y disgwylir, mae'r prawf yn llwyddo.

**methu:**
Os yw prawf yn rhedeg a'r canlyniad heb fod fel y disgwylir, mae'r prawf yn
methu.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn `uses_any`, efallai eich bod wedi sylwi bod y gosodiad `return` cyntaf y
tu mewn i'r ddolen a'r ail y tu allan.

```python
def uses_any(word, letters):
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Pan fydd pobl yn ysgrifennu swyddogaethau fel hyn am y tro cyntaf, camgymeriad
cyffredin yw rhoi'r ddau osodiad `return` y tu mewn i'r ddolen, fel hyn.

```python
def uses_any_incorrect(word, letters):
    for letter in word.lower():
        if letter in letters.lower():
            return True
        else:
            return False     # INCORRECT!
```

Gofynnwch i gynorthwyydd rhithwir beth sydd o'i le gyda'r fersiwn hon.

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `uses_none` sy'n cymryd gair a llinyn o
lythrennau gwaharddedig, ac yn dychwelyd `True` os nad yw'r gair yn defnyddio
unrhyw un o'r llythrennau gwaharddedig.

Dyma amlinelliad o'r swyddogaeth sy'n cynnwys dau doctest. Llenwch y
swyddogaeth fel ei bod yn pasio'r profion hyn, ac ychwanegwch o leiaf un
doctest arall.

```python
def uses_none(word, forbidden):
    """Checks whether a word avoid forbidden letters.
    
    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    """
    return None
```

```python
# Ateb yma
```

```python
run_doctests(uses_none)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `uses_only` sy'n cymryd gair a llinyn o
lythrennau, ac sy'n dychwelyd `True` os yw'r gair yn cynnwys dim ond
llythrennau yn y llinyn.

Dyma amlinelliad o'r swyddogaeth sy'n cynnwys dau doctest. Llenwch y
swyddogaeth fel ei bod yn pasio'r profion hyn, ac ychwanegwch o leiaf un
doctest arall.

```python
def uses_only(word, available):
    """Checks whether a word uses only the available letters.
    
    >>> uses_only('banana', 'ban')
    True
    >>> uses_only('apple', 'apl')
    False
    """
    return None
```

```python
# Ateb yma
```

```python
run_doctests(uses_only)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `uses_all` sy'n cymryd gair a llinyn o
lythrennau, ac sy'n dychwelyd `True` os yw'r gair yn cynnwys pob un o'r
llythrennau yn y llinyn o leiaf unwaith.

Dyma amlinelliad o'r swyddogaeth sy'n cynnwys dau doctest. Llenwch y
swyddogaeth fel ei bod yn pasio'r profion hyn, ac ychwanegwch o leiaf un
doctest arall.

```python
def uses_all(word, required):
    """Checks whether a word uses all required letters.
    
    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    """
    return None
```

```python
# Ateb yma
```

```python
run_doctests(uses_all)
```

### Ymarfer

Mae *The New York Times* yn cyhoeddi pos dyddiol o'r enw "Spelling Bee" sy'n
herio darllenwyr i sillafu cymaint o eiriau â phosibl gan ddefnyddio dim ond
saith llythyren, lle mae un o'r llythrennau'n ofynnol. Mae'n rhaid i'r geiriau
gael o leiaf pedair llythyren.

Er enghraifft, ar y diwrnod yr ysgrifennais hyn, y llythrennau oedd `ACDLORT`,
gyda `R` fel y llythyren ofynnol. Felly mae "color" yn air derbyniol, ond nid
yw "told", am nad yw'n defnyddio `R`, ac nid yw "rat" am mai dim ond tair
llythyren sydd ganddo. Gall llythrennau gael eu hailadrodd, felly mae
"ratatat" yn dderbyniol.

Ysgrifennwch swyddogaeth o'r enw `check_word` sy'n gwirio a yw gair penodol yn
dderbyniol. Dylai gymryd fel paramedrau y gair i'w wirio, llinyn o saith
llythyren ar gael, a llinyn sy'n cynnwys yr unig lythyren ofynnol. Gallwch
ddefnyddio'r swyddogaethau a ysgrifennoch mewn ymarferion blaenorol.

Dyma amlinelliad o'r swyddogaeth sy'n cynnwys doctestau. Llenwch y swyddogaeth
ac yna gwiriwch fod pob prawf yn llwyddo.

```python
def check_word(word, available, required):
    """Check whether a word is acceptable.
    
    >>> check_word('color', 'ACDLORT', 'R')
    True
    >>> check_word('ratatat', 'ACDLORT', 'R')
    True
    >>> check_word('rat', 'ACDLORT', 'R')
    False
    >>> check_word('told', 'ACDLORT', 'R')
    False
    >>> check_word('bee', 'ACDLORT', 'R')
    False
    """
    return False
```

```python
# Ateb yma
```

```python
run_doctests(check_word)
```

Yn ôl rheolau "Spelling Bee",

* Mae geiriau pedair-llythyren yn werth 1 pwynt yr un.

* Mae geiriau hirach yn ennill 1 pwynt y llythyren.

* Mae pob pos yn cynnwys o leiaf un "pangram" sy'n defnyddio pob llythyren.
  Mae'r rhain yn werth 7 pwynt ychwanegol!

Ysgrifennwch swyddogaeth o'r enw `score_word` sy'n cymryd gair a llinyn o
lythrennau ar gael ac yn dychwelyd ei sgôr. Gallwch dybio bod y gair yn
dderbyniol.

Unwaith eto, dyma amlinelliad o'r swyddogaeth gyda doctestau.

```python
def word_score(word, available):
    """Compute the score for an acceptable word.
    
    >>> word_score('card', 'ACDLORT')
    1
    >>> word_score('color', 'ACDLORT')
    5
    >>> word_score('cartload', 'ACDLORT')
    15
    """
    return 0
```

```python
# Ateb yma
```

```python
run_doctests(word_score)
```

Pan fo pob un o'ch swyddogaethau'n pasio eu profion, defnyddiwch y ddolen
ganlynol i chwilio'r rhestr eiriau am eiriau derbyniol ac adio eu sgoriau.

```python
available = 'ACDLORT'
required = 'R'

total = 0

file_object = open('words.txt')
for line in file_object:
    word = line.strip()    
    if check_word(word, available, required):
        score = word_score(word, available)
        total = total + score
        print(word, score)
        
print("Total score", total)
```

Ewch i dudalen "Spelling Bee" yn <https://www.nytimes.com/puzzles/spelling-bee>
a theipiwch y llythrennau sydd ar gael y diwrnod hwnnw. Mae'r llythyren yn y
canol yn ofynnol.

Darganfyddais set o lythrennau sy'n sillafu geiriau â chyfanswm sgôr o 5820.
Allwch chi guro hynny? Efallai bod darganfod y set orau o lythrennau yn rhy
anodd — mae'n rhaid i chi fod yn realydd.

### Ymarfer

Efallai eich bod wedi sylwi bod gan y swyddogaethau a ysgrifennoch yn yr
ymarferion blaenorol lawer yn gyffredin. Mewn gwirionedd, maent mor debyg fel
y gallwch yn aml ddefnyddio un swyddogaeth i ysgrifennu un arall.

Er enghraifft, os nad yw gair yn defnyddio unrhyw un o set o lythrennau
gwaharddedig, mae hynny'n golygu nad yw'n defnyddio unrhyw un ohonynt. Felly
gallwn ysgrifennu fersiwn o `uses_none` fel hyn.

```python
def uses_none(word, forbidden):
    """Checks whether a word avoids forbidden letters.
    
    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return not uses_any(word, forbidden)
```

```python
run_doctests(uses_none)
```

Mae yna hefyd debygrwydd rhwng `uses_only` ac `uses_all` y gallwch fanteisio
arno. Os oes gennych fersiwn o `uses_only` sy'n gweithio, gweler a allwch
ysgrifennu fersiwn o `uses_all` sy'n galw `uses_only`.

### Ymarfer

Os aethoch yn sownd ar y cwestiwn blaenorol, ceisiwch ofyn i gynorthwyydd
rhithwir, "O gael swyddogaeth, `uses_only`, sy'n cymryd dau linyn ac yn gwirio
bod y cyntaf ond yn defnyddio'r llythrennau yn yr ail, ei defnyddio i
ysgrifennu `uses_all`, sy'n cymryd dau linyn ac yn gwirio a yw'r cyntaf yn
defnyddio pob un o lythrennau'r ail, gan ganiatáu ailadrodd."

Defnyddiwch `run_doctests` i wirio'r ateb.

```python
# Ateb yma
```

```python
run_doctests(uses_all)
```

### Ymarfer

Nawr gadewch i ni weld a allwn ysgrifennu `uses_all` ar sail `uses_any`.

Gofynnwch i gynorthwyydd rhithwir, "O gael swyddogaeth, `uses_any`, sy'n
cymryd dau linyn ac yn gwirio a yw'r cyntaf yn defnyddio unrhyw un o
lythrennau'r ail, allwch chi ei defnyddio i ysgrifennu `uses_all`, sy'n
cymryd dau linyn ac yn gwirio a yw'r cyntaf yn defnyddio pob un o lythrennau'r
ail, gan ganiatáu ailadrodd."

Os yw'n dweud y gall, gwnewch yn siŵr eich bod yn profi'r canlyniad!

```python
# Ateb yma
```

```python
# Here's what I got from ChatGPT 4o December 26, 2024
# It's correct, but it makes multiple calls to uses_any 

def uses_all(s1, s2):
    """Checks if all characters in s2 are in s1, allowing repeats."""
    for char in s2:
        if not uses_any(s1, char):
            return False
    return True

```

```python
# Ateb yma
```


<a id="pennod-8"></a>

# 8. Llinynnau a Mynegiadau Rheolaidd

Nid yw llinynnau fel cyfanrifau, rhifau pwynt arnawf, a Booleaid. Mae llinyn yn
**dilyniant**, sy'n golygu ei fod yn cynnwys sawl gwerth mewn trefn
benodol. Yn y bennod hon byddwn yn gweld sut i gyrchu'r gwerthoedd sy'n
cyfansoddi llinyn, a byddwn yn defnyddio swyddogaethau sy'n prosesu llinynnau.

Byddwn hefyd yn defnyddio mynegiadau rheolaidd, sy'n arf pwerus ar gyfer dod o
hyd i batrymau mewn llinyn a pherfformio gweithrediadau fel chwilio a disodli.

Fel ymarfer, cewch gyfle i gymhwyso'r arfau hyn i gêm eiriau o'r enw Wordle.

## Mae Llinyn yn Ddilyniant

Mae llinyn yn ddilyniant o nodau. Gall **nod** fod yn llythyren (mewn
bron unrhyw wyddor), yn ddigid, yn arwydd atalnodi, neu'n fwlch gwyn.

Gallwch ddewis nod o linyn gyda'r gweithredydd cromfachau. Mae'r gosodiad
enghreifftiol hwn yn dewis nod rhif 1 o `fruit` ac yn ei neilltuo i `letter`:

```python
fruit = 'banana'
letter = fruit[1]
```

Gelwir y mynegiad mewn cromfachau yn **mynegai**, a elwir felly am ei
fod yn *mynegi* pa nod yn y dilyniant i'w ddewis. Ond efallai nad yw'r
canlyniad yr hyn rydych yn ei ddisgwyl.

```python
letter
```

Mewn gwirionedd, ail lythyren y llinyn yw'r llythyren â mynegai `1`. Mae
mynegai yn atred o ddechrau'r llinyn, felly atred y llythyren gyntaf yw `0`.

```python
fruit[0]
```

Gallwch feddwl am `'b'` fel llythyren 0fed `'banana'` — ynganir "sero-ed".

Gall y mynegai mewn cromfachau fod yn newidyn.

```python
i = 1
fruit[i]
```

Neu'n fynegiad sy'n cynnwys newidynnau a gweithredyddion.

```python
fruit[i+1]
```

Ond mae'n rhaid i werth y mynegai fod yn gyfanrif — fel arall cewch
`TypeError`.

```python
%%expect TypeError

fruit[1.5]
```

Fel y gwelsom ym Mhennod 1, gallwn ddefnyddio'r swyddogaeth gynhenid `len` i
gael hyd llinyn.

```python
n = len(fruit)
n
```

I gael llythyren olaf llinyn, efallai y cewch eich temtio i ysgrifennu hyn:

```python
%%expect IndexError

fruit[n]
```

Ond mae hynny'n achosi `IndexError` am nad oes llythyren yn `'banana'` â'r
mynegai 6. Am ein bod wedi dechrau cyfrif o `0`, rhifir y chwe llythyren o `0`
i `5`. I gael y nod olaf, mae'n rhaid i chi dynnu `1` o `n`:

```python
fruit[n-1]
```

Ond mae ffordd haws. I gael llythyren olaf llinyn, gallwch ddefnyddio mynegai
negatif, sy'n cyfrif yn ôl o'r diwedd.

```python
fruit[-1]
```

Mae'r mynegai `-1` yn dewis y llythyren olaf, `-2` yn dewis yr ail-olaf, ac yn
y blaen.

## Sleisys Llinyn

Gelwir segment o linyn yn **sleisen**. Mae dewis sleisen yn debyg i
ddewis nod.

```python
fruit = 'banana'
fruit[0:3]
```

Mae'r gweithredydd `[n:m]` yn dychwelyd rhan o'r llinyn o'r `n`fed nod i'r
`m`fed nod, gan gynnwys y cyntaf ond eithrio'r ail. Mae'r ymddygiad hwn yn
wrthreddfol, ond gall helpu dychmygu'r mynegeion yn pwyntio *rhwng* y nodau,
fel yn y ffigur hwn:

```python
from diagram import make_binding, Element, Value

binding = make_binding("fruit", ' b a n a n a ')
elements = [Element(Value(i), None) for i in range(7)]
```

```python
import matplotlib.pyplot as plt
from diagram import diagram, adjust
from matplotlib.transforms import Bbox

width, height, x, y = [1.35, 0.54, 0.23, 0.39]

ax = diagram(width, height)
bbox = binding.draw(ax, x, y)
bboxes = [bbox]

def draw_elts(x, y, elements):
    for elt in elements:
        bbox = elt.draw(ax, x, y, draw_value=False)
        bboxes.append(bbox)

        x1 = (bbox.xmin + bbox.xmax) / 2
        y1 = bbox.ymax + 0.02
        y2 = y1 + 0.14
        handle = plt.plot([x1, x1], [y1, y2], ':', lw=0.5, color='gray')
        x += 0.105
    
draw_elts(x + 0.48, y - 0.25, elements)
bbox = Bbox.union(bboxes)
# adjust(x, y, bbox)
```

Er enghraifft, mae'r sleisen `[3:6]` yn dewis y llythrennau `ana`, sy'n golygu
bod `6` yn gyfreithlon fel rhan o sleisen, ond nid yn gyfreithlon fel mynegai.

Os hepgorwch y mynegai cyntaf, mae'r sleisen yn dechrau ar ddechrau'r llinyn.

```python
fruit[:3]
```

Os hepgorwch yr ail fynegai, mae'r sleisen yn mynd i ddiwedd y llinyn:

```python
fruit[3:]
```

Os yw'r mynegai cyntaf yn fwy na neu'n hafal i'r ail, y canlyniad yw
**llinyn gwag**, a gynrychiolir gan ddau ddyfynnod:

```python
fruit[3:3]
```

Nid yw llinyn gwag yn cynnwys unrhyw nodau ac mae ganddo hyd 0.

Gan barhau â'r enghraifft hon, beth ydych chi'n meddwl mae `fruit[:]` yn ei
olygu? Rhowch gynnig arni a gweld.

```python
fruit[:]
```

## Mae Llinynnau'n Anghyfnewidiol

Mae'n demtasiwn defnyddio'r gweithredydd `[]` ar ochr chwith neilltuad, gyda'r
bwriad o newid nod mewn llinyn, fel hyn:

```python
%%expect TypeError

greeting = 'Hello, world!'
greeting[0] = 'J'
```

`TypeError` yw'r canlyniad. Yn y neges wall, y "gwrthrych" yw'r llinyn a'r
"eitem" yw'r nod y ceisiom ei neilltuo. Am y tro, mae **gwrthrych** yr
un peth â gwerth, ond byddwn yn mireinio'r diffiniad hwnnw'n ddiweddarach.

Rheswm y gwall hwn yw bod llinynnau'n **anghyfnewidiol**, sy'n golygu
na allwch newid llinyn presennol. Y gorau y gallwch ei wneud yw creu llinyn
newydd sy'n amrywiad o'r gwreiddiol.

```python
new_greeting = 'J' + greeting[1:]
new_greeting
```

Mae'r enghraifft hon yn cydgatenu llythyren gyntaf newydd ar sleisen o
`greeting`. Nid oes ganddi unrhyw effaith ar y llinyn gwreiddiol.

```python
greeting
```

## Cymharu Llinynnau

Mae'r gweithredyddion perthynol yn gweithio ar linynnau. I weld a yw dau
linyn yn hafal, gallwn ddefnyddio'r gweithredydd `==`.

```python
word = 'banana'

if word == 'banana':
    print('All right, banana.')
```

Mae gweithrediadau perthynol eraill yn ddefnyddiol ar gyfer rhoi geiriau mewn
trefn yr wyddor:

```python
def compare_word(word):
    if word < 'banana':
        print(word, 'comes before banana.')
    elif word > 'banana':
        print(word, 'comes after banana.')
    else:
        print('All right, banana.')
```

```python
compare_word('apple')
```

Nid yw Python yn trin priflythrennau a llythrennau bach yn yr un ffordd â
phobl. Mae pob priflythyren yn dod cyn pob llythyren fach, felly:

```python
compare_word('Pineapple')
```

I ddatrys y broblem hon, gallwn drosi llinynnau i fformat safonol, fel pob
llythyren fach, cyn perfformio'r gymhariaeth. Cadwch hynny mewn cof os bydd
raid i chi amddiffyn eich hun yn erbyn dyn arfog ag Pineapple.

## Dulliau Llinynnau

Mae llinynnau'n darparu dulliau sy'n perfformio amrywiaeth o weithrediadau
defnyddiol. Mae dull yn debyg i swyddogaeth — mae'n cymryd dadleuon ac yn
dychwelyd gwerth — ond mae'r gystrawen yn wahanol. Er enghraifft, mae'r dull
`upper` yn cymryd llinyn ac yn dychwelyd llinyn newydd gyda phob llythyren yn
briflythyren.

Yn lle'r gystrawen swyddogaeth `upper(word)`, mae'n defnyddio'r gystrawen
dull `word.upper()`.

```python
word = 'banana'
new_word = word.upper()
new_word
```

Mae'r defnydd hwn o'r gweithredydd dot yn nodi enw'r dull, `upper`, ac enw'r
llinyn i gymhwyso'r dull iddo, `word`. Mae'r cromfachau gwag yn nodi nad yw'r
dull hwn yn cymryd unrhyw ddadleuon.

Gelwir galwad dull yn **galwad dull**; yn yr achos hwn, byddem yn
dweud ein bod yn galw `upper` ar `word`.

## Ysgrifennu Ffeiliau

Mae gweithredyddion a dulliau llinynnau'n ddefnyddiol ar gyfer darllen ac
ysgrifennu ffeiliau testun. Fel enghraifft, byddwn yn gweithio gyda thestun
*Dracula*, nofel gan Bram Stoker sydd ar gael o Project Gutenberg
(<https://www.gutenberg.org/ebooks/345>).

```python
download('https://github.com/AllenDowney/ThinkPython/raw/v3/pg345.txt');
```

Rwyf wedi lawrlwytho'r llyfr mewn ffeil testun plaen o'r enw `pg345.txt`, y
gallwn ei hagor i'w darllen fel hyn:

Nid yw'r ddadl allweddair `encoding='utf-8'` yn y llyfr printiedig. Dim ond ar
Windows mae ei hangen.

```python
reader = open('pg345.txt', encoding='utf-8')
```

Yn ogystal â thestun y llyfr, mae'r ffeil hon yn cynnwys adran ar y dechrau
gyda gwybodaeth am y llyfr ac adran ar y diwedd gyda gwybodaeth am y
drwydded. Cyn i ni brosesu'r testun, gallwn dynnu'r deunydd ychwanegol hwn
drwy ddarganfod y llinellau arbennig ar y dechrau a'r diwedd sy'n dechrau
gyda `'***'`.

Mae'r swyddogaeth ganlynol yn cymryd llinell ac yn gwirio a yw'n un o'r
llinellau arbennig. Mae'n defnyddio'r dull `startswith`, sy'n gwirio a yw
llinyn yn dechrau gyda dilyniant penodol o nodau.

```python
def is_special_line(line):
    return line.startswith('*** ')
```

Gallwn ddefnyddio'r swyddogaeth hon i ddolennu drwy'r llinellau yn y ffeil ac
argraffu dim ond y llinellau arbennig.

```python
for line in reader:
    if is_special_line(line):
        print(line.strip())
```

Nawr gadewch i ni greu ffeil newydd, o'r enw `pg345_cleaned.txt`, sy'n
cynnwys dim ond testun y llyfr. Er mwyn dolennu drwy'r llyfr eto, mae'n rhaid
i ni ei hagor eto i'w darllen. Ac, i ysgrifennu ffeil newydd, gallwn ei
hagor i ysgrifennu.

```python
reader = open('pg345.txt', encoding='utf-8')
writer = open('pg345_cleaned.txt', 'w', encoding='utf-8')
```

Mae `open` yn cymryd paramedr dewisol sy'n nodi'r "modd" — yn yr enghraifft
hon, mae `'w'` yn nodi ein bod yn agor y ffeil i ysgrifennu. Os nad yw'r ffeil
yn bodoli, caiff ei chreu; os yw eisoes yn bodoli, disodlir y cynnwys.

Fel cam cyntaf, byddwn yn dolennu drwy'r ffeil nes i ni ddarganfod y llinell
arbennig gyntaf.

```python
for line in reader:
    if is_special_line(line):
        break
```

Mae'r gosodiad `break` yn "torri" allan o'r ddolen — hynny yw, mae'n achosi
i'r ddolen ddod i ben ar unwaith, cyn i ni gyrraedd diwedd y ffeil.

Pan ddaw'r ddolen i ben, mae `line` yn cynnwys y llinell arbennig a wnaeth yr
amod yn wir.

```python
line
```

Am fod `reader` yn cadw golwg ar ble mae yn y ffeil, gallwn ddefnyddio ail
ddolen i godi lle gadawom.

Mae'r ddolen ganlynol yn darllen gweddill y ffeil, un llinell ar y tro. Pan
ddarganfyddir y llinell arbennig sy'n nodi diwedd y testun, mae'n torri allan
o'r ddolen. Fel arall, mae'n ysgrifennu'r llinell i'r ffeil allbwn.

```python
for line in reader:
    if is_special_line(line):
        break
    writer.write(line)
```

Pan ddaw'r ddolen hon i ben, mae `line` yn cynnwys yr ail linell arbennig.

```python
line
```

Ar hyn o bryd mae `reader` a `writer` yn dal ar agor, sy'n golygu y gallem
barhau i ddarllen llinellau o `reader` neu ysgrifennu llinellau i `writer`. I
nodi ein bod wedi gorffen, gallwn gau'r ddwy ffeil drwy alw'r dull `close`.

```python
reader.close()
writer.close()
```

I wirio a fu'r broses hon yn llwyddiannus, gallwn ddarllen ychydig linellau
cyntaf y ffeil newydd a grëwyd gennym.

```python
for line in open('pg345_cleaned.txt', encoding='utf-8'):
    line = line.strip()
    if len(line) > 0:
        print(line)
    if line.endswith('Stoker'):
        break
```

Mae'r dull `endswith` yn gwirio a yw llinyn yn gorffen gyda dilyniant penodol
o nodau.

## Dod o Hyd a Disodli

Yng nghyfieithiad Islandeg *Dracula* o 1901, newidiwyd enw un o'r cymeriadau
o "Jonathan" i "Thomas". I wneud y newid hwn yn y fersiwn Saesneg, gallwn
ddolennu drwy'r llyfr, defnyddio'r dull `replace` i ddisodli un enw ag un
arall, ac ysgrifennu'r canlyniad i ffeil newydd.

Byddwn yn dechrau drwy gyfrif y llinellau yn fersiwn lanhaedig y ffeil.

```python
total = 0
for line in open('pg345_cleaned.txt', encoding='utf-8'):
    total += 1
    
total
```

I weld a yw llinell yn cynnwys "Jonathan", gallwn ddefnyddio'r gweithredydd
`in`, sy'n gwirio a yw'r dilyniant hwn o nodau'n ymddangos yn unrhyw le yn y
llinell.

```python
total = 0
for line in open('pg345_cleaned.txt', encoding='utf-8'):
    if 'Jonathan' in line:
        total += 1

total
```

Mae 199 llinell sy'n cynnwys yr enw, ond nid yw hynny'n gwbl gywir fel cyfanswm
nifer y troeon y mae'n ymddangos, am ei fod yn gallu ymddangos fwy nag unwaith
mewn llinell. I gael y cyfanswm, gallwn ddefnyddio'r dull `count`, sy'n
dychwelyd nifer y troeon y mae dilyniant yn ymddangos mewn llinyn.

```python
total = 0
for line in open('pg345_cleaned.txt', encoding='utf-8'):
    total += line.count('Jonathan')

total
```

Nawr gallwn ddisodli `'Jonathan'` â `'Thomas'` fel hyn:

```python
writer = open('pg345_replaced.txt', 'w', encoding='utf-8')

for line in open('pg345_cleaned.txt', encoding='utf-8'):
    line = line.replace('Jonathan', 'Thomas')
    writer.write(line)
```

Y canlyniad yw ffeil newydd o'r enw `pg345_replaced.txt` sy'n cynnwys fersiwn
o *Dracula* lle gelwir Jonathan Harker yn Thomas.

```python
total = 0
for line in open('pg345_replaced.txt', encoding='utf-8'):
    total += line.count('Thomas')

total
```

## Mynegiadau Rheolaidd

Os gwyddom yn union pa ddilyniant o nodau rydym yn chwilio amdano, gallwn
ddefnyddio'r gweithredydd `in` i'w ddarganfod a'r dull `replace` i'w ddisodli.
Ond mae arf arall, o'r enw **mynegiad rheolaidd**, sy'n gallu
perfformio'r gweithrediadau hyn hefyd — a llawer mwy.

I ddangos hyn, byddaf yn dechrau gydag enghraifft syml ac yn gweithio ein
ffordd ymlaen. Tybiwch, unwaith eto, ein bod am ddarganfod pob llinell sy'n
cynnwys gair penodol. Am newid, gadewch i ni chwilio am gyfeiriadau at
brif gymeriad y llyfr, Count Dracula. Dyma linell sy'n ei grybwyll.

```python
text = "I am Dracula; and I bid you welcome, Mr. Harker, to my house."
```

A dyma'r **patrwm** y byddwn yn ei ddefnyddio i chwilio.

```python
pattern = 'Dracula'
```

Mae modiwl o'r enw `re` yn darparu swyddogaethau sy'n ymwneud â mynegiadau
rheolaidd. Gallwn ei fewnforio fel hyn a defnyddio'r swyddogaeth `search` i
wirio a yw'r patrwm yn ymddangos yn y testun.

```python
import re

result = re.search(pattern, text)
result
```

Os yw'r patrwm yn ymddangos yn y testun, mae `search` yn dychwelyd gwrthrych
`Match` sy'n cynnwys canlyniadau'r chwiliad. Ymhlith gwybodaeth arall, mae
ganddo newidyn o'r enw `string` sy'n cynnwys y testun a chwiliwyd.

```python
result.string
```

Mae hefyd yn darparu dull o'r enw `group` sy'n dychwelyd y rhan o'r testun a
gydweddodd â'r patrwm.

```python
result.group()
```

Ac mae'n darparu dull o'r enw `span` sy'n dychwelyd y mynegai yn y testun lle
mae'r patrwm yn dechrau ac yn gorffen.

```python
result.span()
```

Os nad yw'r patrwm yn ymddangos yn y testun, `None` yw'r gwerth dychwelyd o
`search`.

```python
result = re.search('Count', text)
print(result)
```

Felly gallwn wirio a fu'r chwiliad yn llwyddiannus drwy wirio a yw'r
canlyniad yn `None`.

```python
result == None
```

Gan roi hynny i gyd at ei gilydd, dyma swyddogaeth sy'n dolennu drwy'r
llinellau yn y llyfr nes iddi ddarganfod un sy'n cydweddu â'r patrwm penodol,
ac yn dychwelyd y gwrthrych `Match`.

```python
def find_first(pattern):
    for line in open('pg345_cleaned.txt', encoding='utf-8'):
        result = re.search(pattern, line)
        if result != None:
            return result
```

Gallwn ei defnyddio i ddarganfod y cyfeiriad cyntaf at gymeriad.

```python
result = find_first('Harker')
result.string
```

Ar gyfer yr enghraifft hon, nid oedd angen i ni ddefnyddio mynegiadau
rheolaidd — gallem fod wedi gwneud yr un peth yn haws gyda'r gweithredydd
`in`. Ond gall mynegiadau rheolaidd wneud pethau na all y gweithredydd `in`
eu gwneud.

Er enghraifft, os yw'r patrwm yn cynnwys y nod bar fertigol, `'|'`, gall
gydweddu naill ai â'r dilyniant ar y chwith neu'r dilyniant ar y dde. Tybiwch
ein bod am ddarganfod y cyfeiriad cyntaf at Mina Murray yn y llyfr, ond nad
ydym yn siŵr a gyfeirir ati wrth ei henw cyntaf neu ei chyfenw. Gallwn
ddefnyddio'r patrwm canlynol, sy'n cydweddu ag un o'r ddau enw.

```python
pattern = 'Mina|Murray'
result = find_first(pattern)
result.string
```

Gallwn ddefnyddio patrwm fel hwn i weld faint o weithiau y crybwyllir
cymeriad gan y naill enw neu'r llall. Dyma swyddogaeth sy'n dolennu drwy'r
llyfr ac yn cyfrif nifer y llinellau sy'n cydweddu â'r patrwm penodol.

```python
def count_matches(pattern):
    count = 0
    for line in open('pg345_cleaned.txt', encoding='utf-8'):
        result = re.search(pattern, line)
        if result != None:
            count += 1
    return count
```

Nawr gadewch i ni weld sawl gwaith y crybwyllir Mina.

```python
count_matches('Mina|Murray')
```

Mae'r nod arbennig `'^'` yn cydweddu â dechrau llinyn, felly gallwn
ddarganfod llinell sy'n dechrau gyda phatrwm penodol.

```python
result = find_first('^Dracula')
result.string
```

A'r nod arbennig `'$'` yn cydweddu â diwedd llinyn, felly gallwn ddarganfod
llinell sy'n gorffen gyda phatrwm penodol (gan anwybyddu'r llinell newydd ar
y diwedd).

```python
result = find_first('Harker$')
result.string
```

## Amnewid Llinynnau

Ganed Bram Stoker yn Iwerddon, a phan gyhoeddwyd *Dracula* yn 1897, roedd yn
byw yn Lloegr. Felly byddem yn disgwyl iddo ddefnyddio'r sillafiad Prydeinig
o eiriau fel "centre" a "colour". I wirio, gallwn ddefnyddio'r patrwm
canlynol, sy'n cydweddu naill ai â "centre" neu'r sillafiad Americanaidd
"center".

```python
pattern = 'cent(er|re)'
```

Yn y patrwm hwn, mae'r cromfachau'n amgáu'r rhan o'r patrwm y mae'r bar
fertigol yn gymwys iddi. Felly mae'r patrwm hwn yn cydweddu â dilyniant sy'n
dechrau gyda `'cent'` ac yn gorffen gyda naill ai `'er'` neu `'re'`.

```python
result = find_first(pattern)
result.string
```

Fel y disgwylid, defnyddiodd y sillafiad Prydeinig.

Gallwn hefyd wirio a ddefnyddiodd y sillafiad Prydeinig o "colour". Mae'r
patrwm canlynol yn defnyddio'r nod arbennig `'?'`, sy'n golygu bod y nod
blaenorol yn ddewisol.

```python
pattern = 'colou?r'
```

Mae'r patrwm hwn yn cydweddu naill ai â "colour" gyda'r `'u'` neu "color"
hebddo.

```python
result = find_first(pattern)
line = result.string
line
```

Unwaith eto, fel y disgwylid, defnyddiodd y sillafiad Prydeinig.

Nawr tybiwch ein bod am gynhyrchu argraffiad o'r llyfr gyda sillafiadau
Americanaidd. Gallwn ddefnyddio'r swyddogaeth `sub` yn y modiwl `re`, sy'n
gwneud **amnewid llinynnau**.

```python
re.sub(pattern, 'color', line)
```

Y ddadl gyntaf yw'r patrwm rydym am ei ddarganfod a'i ddisodli, yr ail yw'r
hyn rydym am ei ddisodli ag ef, a'r drydedd yw'r llinyn rydym am ei chwilio.
Yn y canlyniad, gallwch weld bod "colour" wedi'i ddisodli â "color".

```python
# I used this function to search for lines to use as examples

def all_matches(pattern):
    for line in open('pg345_cleaned.txt', encoding='utf-8'):
        result = re.search(pattern, line)
        if result:
            print(line.strip())
```

```python
# Here's the pattern I used (which uses some features we haven't seen)

names = r'(?<!\.\s)[A-Z][a-zA-Z]+'

all_matches(names)
```

## Dadnamu

Pan fyddwch yn darllen ac yn ysgrifennu ffeiliau, gall dadnamu fod yn anodd.
Os ydych yn gweithio mewn llyfr nodiadau Jupyter, gallwch ddefnyddio
**gorchymyn shell**au i helpu. Er enghraifft, i ddangos ychydig
linellau cyntaf ffeil, gallwch ddefnyddio'r gorchymyn `!head`, fel hyn:

```python
!head pg345_cleaned.txt
```

Mae'r ebychnod cychwynnol, `!`, yn nodi mai gorchymyn shell yw hwn, nad yw'n
rhan o Python. I ddangos ychydig linellau olaf, gallwch ddefnyddio `!tail`.

```python
!tail pg345_cleaned.txt
```

Pan fyddwch yn gweithio gyda ffeiliau mawr, gall dadnamu fod yn anodd am y
gallai fod gormod o allbwn i'w wirio â llaw. Strategaeth dadnamu dda yw
dechrau gyda dim ond rhan o'r ffeil, cael y rhaglen i weithio, ac yna ei
rhedeg gyda'r ffeil gyfan.

I wneud ffeil fach sy'n cynnwys rhan o ffeil fwy, gallwn ddefnyddio `!head`
eto gyda'r gweithredydd ailgyfeirio, `>`, sy'n nodi y dylid ysgrifennu'r
canlyniadau i ffeil yn hytrach na'u dangos.

```python
!head pg345_cleaned.txt > pg345_cleaned_10_lines.txt
```

Yn ddiofyn, mae `!head` yn darllen y 10 llinell gyntaf, ond mae'n cymryd dadl
ddewisol sy'n nodi nifer y llinellau i'w darllen.

```python
!head -100 pg345_cleaned.txt > pg345_cleaned_100_lines.txt
```

Mae'r gorchymyn shell hwn yn darllen y 100 llinell gyntaf o
`pg345_cleaned.txt` ac yn eu hysgrifennu i ffeil o'r enw
`pg345_cleaned_100_lines.txt`.

Sylwch: Nid yw'r gorchmynion shell `!head` a `!tail` ar gael ar bob system
weithredu. Os nad ydynt yn gweithio i chi, gallwn ysgrifennu swyddogaethau
tebyg yn Python. Gweler yr ymarfer cyntaf ar ddiwedd y bennod hon am
awgrymiadau.

## Rhestr Termau'r Bennod

**dilyniant:**
Casgliad trefnus o werthoedd lle mae pob gwerth yn cael ei adnabod gan fynegai
cyfanrif.

**nod:**
Elfen o linyn, gan gynnwys llythrennau, rhifau, a symbolau.

**mynegai:**
Gwerth cyfanrif a ddefnyddir i ddewis eitem mewn dilyniant, fel nod mewn
llinyn. Yn Python mae mynegeion yn dechrau o `0`.

**sleisen:**
Rhan o linyn a nodir gan ystod o fynegeion.

**llinyn gwag:**
Llinyn nad yw'n cynnwys unrhyw nodau ac sydd â hyd `0`.

**gwrthrych:**
Rhywbeth y gall newidyn gyfeirio ato. Mae gan wrthrych fath a gwerth.

**anghyfnewidiol:**
Os na ellir newid elfennau gwrthrych, mae'r gwrthrych yn anghyfnewidiol.

**galwad dull:**
Mynegiad — neu ran o fynegiad — sy'n galw dull.

**mynegiad rheolaidd:**
Dilyniant o nodau sy'n diffinio patrwm chwilio.

**patrwm:**
Rheol sy'n nodi'r gofynion y mae'n rhaid i linyn eu bodloni i gyfansoddi
cydweddiad.

**amnewid llinynnau:**
Disodli llinyn, neu ran o linyn, â llinyn arall.

**gorchymyn shell:**
Gosodiad mewn iaith shell, sef iaith a ddefnyddir i ryngweithio â system
weithredu.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn y bennod hon, dim ond crafu wyneb yr hyn y gall mynegiadau rheolaidd ei
wneud a wnaethom. I gael syniad o'r hyn sy'n bosibl, gofynnwch i gynorthwyydd rhithwir, "Beth yw'r nodau arbennig mwyaf cyffredin a ddefnyddir mewn
mynegiadau rheolaidd Python?"

Gallwch hefyd ofyn am batrwm sy'n cydweddu â mathau penodol o linynnau. Er
enghraifft, ceisiwch ofyn:

* Ysgrifennwch fynegiad rheolaidd Python sy'n cydweddu â rhif ffôn 10-digid
  gyda chysylltnodau.

* Ysgrifennwch fynegiad rheolaidd Python sy'n cydweddu â chyfeiriad stryd
  gyda rhif ac enw stryd, wedi'i ddilyn gan `ST` neu `AVE`.

* Ysgrifennwch fynegiad rheolaidd Python sy'n cydweddu ag enw llawn gydag
  unrhyw deitl cyffredin fel `Mr` neu `Mrs` wedi'i ddilyn gan unrhyw nifer o
  enwau sy'n dechrau â phriflythrennau, o bosibl gyda chysylltnodau rhwng
  rhai enwau.

Ac os hoffech weld rhywbeth mwy cymhleth, ceisiwch ofyn am fynegiad rheolaidd
sy'n cydweddu ag unrhyw URL cyfreithlon.

Yn aml mae gan fynegiad rheolaidd y llythyren `r` cyn y dyfynnod, sy'n nodi
mai "llinyn crai" ydyw. Am fwy o wybodaeth, gofynnwch i gynorthwyydd rhithwir,
"Beth yw llinyn crai yn Python?"

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)
```

### Ymarfer

Gweler a allwch ysgrifennu swyddogaeth sy'n gwneud yr un peth â'r gorchymyn
shell `!head`. Dylai gymryd fel dadleuon enw ffeil i'w darllen, nifer y
llinellau i'w darllen, ac enw'r ffeil i ysgrifennu'r llinellau iddi. Os yw'r
trydydd paramedr yn `None`, dylai ddangos y llinellau yn hytrach na'u
hysgrifennu i ffeil.

Ystyriwch ofyn i gynorthwyydd rhithwir am help, ond os gwnewch, dywedwch wrtho
i beidio â defnyddio gosodiad `with` na gosodiad `try`.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau canlynol i brofi eich swyddogaeth.

```python
head('pg345_cleaned.txt', 10)
```

```python
head('pg345_cleaned.txt', 100, 'pg345_cleaned_100_lines.txt')
```

```python
!tail pg345_cleaned_100_lines.txt
```

### Ymarfer

Mae "Wordle" yn gêm eiriau ar-lein lle mae'r nod yn dyfalu gair pum llythyren
mewn chwe chynnig neu lai. Mae'n rhaid i bob cynnig gael ei adnabod fel gair,
heb gynnwys enwau priod.

Ar ôl pob cynnig, cewch wybodaeth am ba rai o'r llythrennau a ddyfalwyd sy'n
ymddangos yn y gair targed, a pha rai sydd yn y safle cywir.

Er enghraifft, tybiwch mai `MOWER` yw'r gair targed a'ch bod yn dyfalu
`TRIED`. Byddech yn dysgu bod `E` yn y gair ac yn y safle cywir, bod `R` yn y
gair ond nid yn y safle cywir, a nad yw `T`, `I`, na `D` yn y gair.

Fel enghraifft wahanol, tybiwch eich bod wedi dyfalu'r geiriau `SPADE` a
`CLERK`, a'ch bod wedi dysgu bod `E` yn y gair, ond nid yn yr un o'r
safleoedd hynny, ac nad yw unrhyw un o'r llythrennau eraill yn ymddangos yn
y gair. O'r geiriau yn y rhestr eiriau, sawl un allai fod y gair targed?
Ysgrifennwch swyddogaeth o'r enw `check_word` sy'n cymryd gair pum llythyren
ac yn gwirio a allai fod y gair targed, o gael y dyfaliadau hyn.

```python
# Ateb yma
```

Gallwch ddefnyddio unrhyw un o'r swyddogaethau o'r bennod flaenorol, fel
`uses_any`.

```python
def uses_any(word, letters):
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Gallwch ddefnyddio'r ddolen ganlynol i brofi eich swyddogaeth.

```python
for line in open('words.txt'):
    word = line.strip()
    if len(word) == 5 and check_word(word):
        print(word)
```

### Ymarfer

Gan barhau â'r ymarfer blaenorol, tybiwch eich bod yn dyfalu'r gair `TOTEM`
ac yn dysgu bod `E` yn *dal* ddim yn y lle cywir, ond bod `M` yn y lle cywir.
Sawl gair sydd ar ôl?

```python
# Ateb yma
```

```python
# Ateb yma
```

### Ymarfer

Mae *The Count of Monte Cristo* yn nofel gan Alexandre Dumas a ystyrir yn
glasur. Serch hynny, yn rhagymadrodd cyfieithiad Saesneg o'r llyfr, mae'r
awdur Umberto Eco yn cyfaddef iddo ganfod y llyfr yn "un o'r nofelau sydd
wedi'u hysgrifennu waethaf erioed".

Yn benodol, mae'n dweud ei bod yn "ddigywilydd o ran ei hailadrodd o'r un
ansoddair," gan sôn yn benodol am y nifer o weithiau y mae "ei chymeriadau
naill ai'n crynu neu'n gwelwi."

I weld a yw ei wrthwynebiad yn ddilys, gadewch i ni gyfrif nifer y
llinellau sy'n cynnwys y gair `pale` ar unrhyw ffurf, gan gynnwys `pale`,
`pales`, `paled`, a `paleness`, yn ogystal â'r gair cysylltiedig `pallor`.
Defnyddiwch un mynegiad rheolaidd sengl sy'n cydweddu ag unrhyw un o'r
geiriau hyn. Fel her ychwanegol, gwnewch yn siŵr nad yw'n cydweddu ag unrhyw
eiriau eraill, fel `impale` — efallai yr hoffech ofyn i gynorthwyydd rhithwir
am help.

Mae'r gell ganlynol yn lawrlwytho'r llyfr o Project Gutenberg
<https://www.gutenberg.org/ebooks/1184>.

```python
download('https://github.com/AllenDowney/ThinkPython/raw/v3/pg1184.txt');
```

Mae'r gell ganlynol yn rhedeg swyddogaeth sy'n darllen y ffeil o Project
Gutenberg ac yn ysgrifennu ffeil sy'n cynnwys dim ond testun y llyfr, nid y
wybodaeth ychwanegol am y llyfr.

```python
def clean_file(input_file, output_file):
    reader = open(input_file, encoding='utf-8')
    writer = open(output_file, 'w', encoding='utf-8')

    for line in reader:
        if is_special_line(line):
            break

    for line in reader:
        if is_special_line(line):
            break
        writer.write(line)
        
    reader.close()
    writer.close()

clean_file('pg1184.txt', 'pg1184_cleaned.txt')
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

Yn ôl y cyfrif hwn, mae'r geiriau hyn yn ymddangos ar `223` llinell o'r
llyfr, felly efallai bod gan Mr. Eco bwynt.


<a id="pennod-9"></a>

# 9. Rhestri

Mae'r bennod hon yn cyflwyno un o fathau cynhenid mwyaf defnyddiol Python,
rhestri. Byddwch hefyd yn dysgu mwy am wrthrychau a beth all ddigwydd pan fydd
sawl newidyn yn cyfeirio at yr un gwrthrych.

Yn yr ymarferion ar ddiwedd y bennod, byddwn yn gwneud rhestr eiriau ac yn ei
defnyddio i chwilio am eiriau arbennig fel palindromau ac anagramau.

## Mae Rhestr yn Ddilyniant

Fel llinyn, mae **rhestr** yn ddilyniant o werthoedd. Mewn llinyn,
nodau yw'r gwerthoedd; mewn rhestr, gallant fod yn unrhyw fath. Gelwir y
gwerthoedd mewn rhestr yn **elfen**nau.

Mae sawl ffordd o greu rhestr newydd; y symlaf yw amgáu'r elfennau mewn
cromfachau sgwâr (`[` a `]`). Er enghraifft, dyma restr o ddau gyfanrif.

```python
numbers = [42, 123]
```

A dyma restr o dri llinyn.

```python
cheeses = ['Cheddar', 'Edam', 'Gouda']
```

Nid oes rhaid i elfennau rhestr fod o'r un math. Mae'r rhestr ganlynol yn
cynnwys llinyn, rhif pwynt arnawf, cyfanrif, a hyd yn oed rhestr arall.

```python
t = ['spam', 2.0, 5, [10, 20]]
```

Gelwir rhestr o fewn rhestr arall yn **rhestr nythol**.

Gelwir rhestr nad yw'n cynnwys unrhyw elfennau yn rhestr wag; gallwch greu un
gyda chromfachau gwag, `[]`.

```python
empty = []
```

Mae'r swyddogaeth `len` yn dychwelyd hyd rhestr.

```python
len(cheeses)
```

Hyd rhestr wag yw `0`.

```python
len(empty)
```

Mae'r ffigur canlynol yn dangos y diagram cyflwr ar gyfer `cheeses`, `numbers`
ac `empty`.

```python
from diagram import make_list, Binding, Value

list1 = make_list(cheeses, dy=-0.3, offsetx=0.17)
binding1 = Binding(Value('cheeses'), list1)

list2 = make_list(numbers, dy=-0.3, offsetx=0.17)
binding2 = Binding(Value('numbers'), list2)

list3 = make_list(empty, dy=-0.3, offsetx=0.1)
binding3 = Binding(Value('empty'), list3)
```

```python
from diagram import diagram, adjust, Bbox

width, height, x, y = [3.66, 1.58, 0.45, 1.2]
ax = diagram(width, height)
bbox1 = binding1.draw(ax, x, y)
bbox2 = binding2.draw(ax, x+2.25, y)
bbox3 = binding3.draw(ax, x+2.25, y-1.0)

bbox = Bbox.union([bbox1, bbox2, bbox3])
#adjust(x, y, bbox)
```

Cynrychiolir rhestri gan flychau gyda'r gair "list" y tu allan a'r elfennau
rhifiedig y tu mewn.

## Mae Rhestri'n Gyfnewidiol

I ddarllen elfen o restr, gallwn ddefnyddio'r gweithredydd cromfachau. `0` yw
mynegai'r elfen gyntaf.

```python
cheeses[0]
```

Yn wahanol i linynnau, mae rhestri'n gyfnewidiol. Pan fydd y gweithredydd
cromfachau'n ymddangos ar ochr chwith neilltuad, mae'n nodi elfen y rhestr y
caiff gwerth ei neilltuo iddi.

```python
numbers[1] = 17
numbers
```

Mae ail elfen `numbers`, a arferai fod yn `123`, bellach yn `17`.

Mae mynegeion rhestr yn gweithio yn yr un ffordd â mynegeion llinyn:

* Gellir defnyddio unrhyw fynegiad cyfanrif fel mynegai.

* Os ceisiwch ddarllen neu ysgrifennu elfen nad yw'n bodoli, cewch
  `IndexError`.

* Os oes gan fynegai werth negatif, mae'n cyfrif yn ôl o ddiwedd y rhestr.

Mae'r gweithredydd `in` yn gweithio ar restri — mae'n gwirio a yw elfen
benodol yn ymddangos yn unrhyw le yn y rhestr.

```python
'Edam' in cheeses
```

```python
'Wensleydale' in cheeses
```

Er y gall rhestr gynnwys rhestr arall, mae'r rhestr nythol yn dal i gyfrif
fel un elfen sengl — felly yn y rhestr ganlynol, dim ond pedair elfen sydd
yna.

```python
t = ['spam', 2.0, 5, [10, 20]]
len(t)
```

Ac nid ystyrir `10` yn elfen o `t` am ei fod yn elfen o restr nythol, nid
`t`.

```python
10 in t
```

## Sleisys Rhestr

Mae'r gweithredydd sleisio'n gweithio ar restri yn yr un ffordd ag y mae'n
gweithio ar linynnau. Mae'r enghraifft ganlynol yn dewis yr ail a'r drydedd
elfen o restr o bedair llythyren.

```python
letters = ['a', 'b', 'c', 'd']
letters[1:3]
```

Os hepgorwch y mynegai cyntaf, mae'r sleisen yn dechrau ar y dechrau.

```python
letters[:2]
```

Os hepgorwch yr ail, mae'r sleisen yn mynd i'r diwedd.

```python
letters[2:]
```

Felly os hepgorwch y ddau, mae'r sleisen yn gopi o'r rhestr gyfan.

```python
letters[:]
```

Ffordd arall o gopïo rhestr yw defnyddio'r swyddogaeth `list`.

```python
list(letters)
```

Am mai `list` yw enw swyddogaeth gynhenid, dylech osgoi ei defnyddio fel enw
newidyn.

## Gweithrediadau Rhestr

Mae'r gweithredydd `+` yn cydgatenu rhestri.

```python
t1 = [1, 2]
t2 = [3, 4]
t1 + t2
```

Mae'r gweithredydd `*` yn ailadrodd rhestr nifer penodol o weithiau.

```python
['spam'] * 4
```

Nid oes unrhyw weithredyddion mathemategol eraill yn gweithio gyda rhestri,
ond mae'r swyddogaeth gynhenid `sum` yn adio'r elfennau.

```python
sum(t1)
```

A `min` a `max` yn darganfod yr elfennau lleiaf a mwyaf.

```python
min(t1)
```

```python
max(t2)
```

## Dulliau Rhestr

Mae Python yn darparu dulliau sy'n gweithredu ar restri. Er enghraifft, mae
`append` yn ychwanegu elfen newydd at ddiwedd rhestr:

```python
letters.append('e')
letters
```

Mae `extend` yn cymryd rhestr fel dadl ac yn ychwanegu pob un o'r elfennau:

```python
letters.extend(['f', 'g'])
letters
```

Mae dau ddull sy'n tynnu elfennau o restr. Os gwyddoch fynegai'r elfen rydych
ei heisiau, gallwch ddefnyddio `pop`.

```python
t = ['a', 'b', 'c']
t.pop(1)
```

Y gwerth dychwelyd yw'r elfen a dynnwyd. A gallwn gadarnhau bod y rhestr
wedi'i haddasu.

```python
t
```

Os gwyddoch yr elfen rydych am ei thynnu (ond nid y mynegai), gallwch
ddefnyddio `remove`:

```python
t = ['a', 'b', 'c']
t.remove('b')
```

`None` yw'r gwerth dychwelyd o `remove`. Ond gallwn gadarnhau bod y rhestr
wedi'i haddasu.

```python
t
```

Os nad yw'r elfen rydych yn gofyn amdani yn y rhestr, mae hynny'n
`ValueError`.

```python
%%expect ValueError

t.remove('d')
```

## Rhestri a Llinynnau

Mae llinyn yn ddilyniant o nodau ac mae rhestr yn ddilyniant o werthoedd, ond
nid yr un peth yw rhestr o nodau a llinyn. I drosi o linyn i restr o nodau,
gallwch ddefnyddio'r swyddogaeth `list`.

```python
s = 'spam'
t = list(s)
t
```

Mae'r swyddogaeth `list` yn torri llinyn yn llythrennau unigol. Os ydych am
dorri llinyn yn eiriau, gallwch ddefnyddio'r dull `split`:

```python
s = 'pining for the fjords'
t = s.split()
t
```

Mae dadl ddewisol o'r enw **terfynydd** yn nodi pa nodau i'w
defnyddio fel ffiniau gair. Mae'r enghraifft ganlynol yn defnyddio
cysylltnod fel terfynydd.

```python
s = 'ex-parrot'
t = s.split('-')
t
```

Os oes gennych restr o linynnau, gallwch eu cydgatenu'n un llinyn gan
ddefnyddio `join`. Mae `join` yn ddull llinyn, felly mae'n rhaid i chi ei
alw ar y terfynydd a phasio'r rhestr fel dadl.

```python
delimiter = ' '
t = ['pining', 'for', 'the', 'fjords']
s = delimiter.join(t)
s
```

Yn yr achos hwn bwlch yw'r terfynydd, felly mae `join` yn rhoi bwlch rhwng
geiriau. I gydio llinynnau heb fylchau, gallwch ddefnyddio'r llinyn gwag,
`''`, fel terfynydd.

## Dolennu Drwy Restr

Gallwch ddefnyddio gosodiad `for` i ddolennu drwy elfennau rhestr.

```python
for cheese in cheeses:
    print(cheese)
```

Er enghraifft, ar ôl defnyddio `split` i wneud rhestr o eiriau, gallwn
ddefnyddio `for` i ddolennu drwyddynt.

```python
s = 'pining for the fjords'

for word in s.split():
    print(word)
```

Nid yw dolen `for` dros restr wag byth yn rhedeg y gosodiadau mewnoledig.

```python
for x in []:
    print('This never happens.')
```

## Trefnu Rhestri

Mae Python yn darparu swyddogaeth gynhenid o'r enw `sorted` sy'n trefnu
elfennau rhestr.

```python
scramble = ['c', 'a', 'b']
sorted(scramble)
```

Mae'r rhestr wreiddiol heb newid.

```python
scramble
```

Mae `sorted` yn gweithio gydag unrhyw fath o ddilyniant, nid dim ond
rhestri. Felly gallwn drefnu'r llythrennau mewn llinyn fel hyn.

```python
sorted('letters')
```

Rhestr yw'r canlyniad. I drosi'r rhestr yn llinyn, gallwn ddefnyddio `join`.

```python
''.join(sorted('letters'))
```

Gyda llinyn gwag fel y terfynydd, cydir elfennau'r rhestr heb ddim
rhyngddynt.

## Gwrthrychau a Gwerthoedd

Os rhedwn y gosodiadau neilltuad hyn:

```python
a = 'banana'
b = 'banana'
```

Gwyddom fod `a` a `b` ill dau'n cyfeirio at linyn, ond nid ydym yn gwybod a
ydynt yn cyfeirio at yr *un* llinyn. Mae dau gyflwr posibl, a ddangosir yn y
ffigur canlynol.

```python
from diagram import Frame, Stack

s = 'banana'
bindings = [Binding(Value(name), Value(repr(s))) for name in 'ab']
frame1 = Frame(bindings, dy=-0.25)

binding1 = Binding(Value('a'), Value(repr(s)), dy=-0.11)
binding2 = Binding(Value('b'), draw_value=False, dy=0.11)
frame2 = Frame([binding1, binding2], dy=-0.25)

stack = Stack([frame1, frame2], dx=1.7, dy=0)
```

```python
width, height, x, y = [2.85, 0.76, 0.17, 0.51]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)
# adjust(x, y, bbox)
```

Yn y diagram ar y chwith, mae `a` a `b` yn cyfeirio at ddau wrthrych
gwahanol sydd â'r un gwerth. Yn y diagram ar y dde, maent yn cyfeirio at yr
un gwrthrych. I wirio a yw dau newidyn yn cyfeirio at yr un gwrthrych,
gallwch ddefnyddio'r gweithredydd `is`.

```python
a = 'banana'
b = 'banana'
a is b
```

Yn yr enghraifft hon, dim ond un gwrthrych llinyn a greodd Python, ac mae
`a` a `b` ill dau'n cyfeirio ato. Ond pan grewch ddwy restr, cewch ddau
wrthrych.

```python
a = [1, 2, 3]
b = [1, 2, 3]
a is b
```

Felly mae'r diagram cyflwr yn edrych fel hyn.

```python
t = [1, 2, 3]
binding1 = Binding(Value('a'), Value(repr(t)))
binding2 = Binding(Value('b'), Value(repr(t)))
frame = Frame([binding1, binding2], dy=-0.25)
```

```python
width, height, x, y = [1.16, 0.76, 0.21, 0.51]
ax = diagram(width, height)
bbox = frame.draw(ax, x, y)
# adjust(x, y, bbox)
```

Yn yr achos hwn byddem yn dweud bod y ddwy restr yn **cyfwerth**, am
fod ganddynt yr un elfennau, ond nid yn **unfath**, am nad ydynt yr
un gwrthrych. Os yw dau wrthrych yn unfath, maent hefyd yn gyfwerth, ond os
ydynt yn gyfwerth, nid ydynt o reidrwydd yn unfath.

## Arallenwi

Os yw `a` yn cyfeirio at wrthrych a'ch bod yn neilltuo `b = a`, mae'r ddau
newidyn yn cyfeirio at yr un gwrthrych.

```python
a = [1, 2, 3]
b = a
b is a
```

Felly mae'r diagram cyflwr yn edrych fel hyn.

```python
t = [1, 2, 3]
binding1 = Binding(Value('a'), Value(repr(t)), dy=-0.11)
binding2 = Binding(Value('b'), draw_value=False, dy=0.11)
frame = Frame([binding1, binding2], dy=-0.25)
```

```python
width, height, x, y = [1.11, 0.81, 0.17, 0.56]
ax = diagram(width, height)
bbox = frame.draw(ax, x, y)
# adjust(x, y, bbox)
```

Gelwir y cysylltiad rhwng newidyn a gwrthrych yn **cyfeiriad**. Yn yr
enghraifft hon, mae dau gyfeiriad at yr un gwrthrych.

Mae gan wrthrych â mwy nag un cyfeiriad fwy nag un enw, felly rydym yn dweud
bod y gwrthrych wedi'i **arallenwi**. Os yw'r gwrthrych
arallenwog yn gyfnewidiol, mae newidiadau a wnaed gydag un enw'n effeithio
ar y llall. Yn yr enghraifft hon, os newidiwn y gwrthrych y mae `b` yn
cyfeirio ato, rydym hefyd yn newid y gwrthrych y mae `a` yn cyfeirio ato.

```python
b[0] = 5
a
```

Felly byddem yn dweud bod `a` yn "gweld" y newid hwn. Er y gall yr ymddygiad
hwn fod yn ddefnyddiol, mae'n dueddol o achosi gwallau. Yn gyffredinol, mae'n
fwy diogel osgoi arallenwi wrth weithio gyda gwrthrychau cyfnewidiol.

Ar gyfer gwrthrychau anghyfnewidiol fel llinynnau, nid yw arallenwi cymaint
o broblem. Yn yr enghraifft hon:

```python
a = 'banana'
b = 'banana'
```

Nid yw bron byth yn gwneud gwahaniaeth a yw `a` a `b` yn cyfeirio at yr un
llinyn ai peidio.

## Dadleuon Rhestr

Pan basiwch restr i swyddogaeth, mae'r swyddogaeth yn cael cyfeiriad at y
rhestr. Os yw'r swyddogaeth yn addasu'r rhestr, mae'r galwr yn gweld y
newid. Er enghraifft, mae `pop_first` yn defnyddio dull rhestr `pop` i dynnu'r
elfen gyntaf o restr.

```python
def pop_first(lst):
    return lst.pop(0)
```

Gallwn ei defnyddio fel hyn.

```python
letters = ['a', 'b', 'c']
pop_first(letters)
```

Y gwerth dychwelyd yw'r elfen gyntaf, sydd wedi'i thynnu o'r rhestr — fel y
gallwn weld drwy ddangos y rhestr a addaswyd.

```python
letters
```

Yn yr enghraifft hon, mae'r paramedr `lst` a'r newidyn `letters` yn
arallenwau o'r un gwrthrych, felly mae'r diagram cyflwr yn edrych fel hyn:

```python
lst = make_list('abc', dy=-0.3, offsetx=0.1)
binding1 = Binding(Value('letters'), draw_value=False)
frame1 = Frame([binding1], name='__main__', loc='left')

binding2 = Binding(Value('lst'), draw_value=False, dx=0.61, dy=0.35)
frame2 = Frame([binding2], name='pop_first', loc='left', offsetx=0.08)

stack = Stack([frame1, frame2], dx=-0.3, dy=-0.5)
```

```python
width, height, x, y = [2.04, 1.24, 1.06, 0.85]
ax = diagram(width, height)
bbox1 = stack.draw(ax, x, y)
bbox2 = lst.draw(ax, x+0.5, y)
bbox = Bbox.union([bbox1, bbox2])
adjust(x, y, bbox)
```

Mae pasio cyfeiriad at wrthrych fel dadl i swyddogaeth yn creu math o
arallenwi. Os yw'r swyddogaeth yn addasu'r gwrthrych, mae'r newidiadau hynny'n
parhau ar ôl i'r swyddogaeth ddod i ben.

## Gwneud Rhestr Eiriau

Yn y bennod flaenorol, darllenom y ffeil `words.txt` a chwilio am eiriau â
phriodweddau penodol, fel defnyddio'r llythyren `e`. Ond fe wnaethom ddarllen
y ffeil gyfan sawl gwaith, nad yw'n effeithlon. Mae'n well darllen y ffeil
unwaith a rhoi'r geiriau mewn rhestr. Mae'r ddolen ganlynol yn dangos sut.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

```python
word_list = []

for line in open('words.txt'):
    word = line.strip()
    word_list.append(word)
    
len(word_list)
```

Cyn y ddolen, cychwynnir `word_list` gyda rhestr wag. Bob tro drwy'r ddolen,
mae'r dull `append` yn ychwanegu gair at y diwedd. Pan fydd y ddolen wedi
gorffen, mae mwy na 113,000 o eiriau yn y rhestr.

Ffordd arall o wneud yr un peth yw defnyddio `read` i ddarllen y ffeil
gyfan i mewn i linyn.

```python
string = open('words.txt').read()
len(string)
```

Y canlyniad yw un llinyn sengl gyda mwy na miliwn o nodau. Gallwn ddefnyddio'r
dull `split` i'w rannu'n rhestr o eiriau.

```python
word_list = string.split()
len(word_list)
```

Nawr, i wirio a yw llinyn yn ymddangos yn y rhestr, gallwn ddefnyddio'r
gweithredydd `in`. Er enghraifft, mae `'demotic'` yn y rhestr.

```python
'demotic' in word_list
```

Ond nid yw `'contrafibularities'`.

```python
'contrafibularities' in word_list
```

A rhaid i mi ddweud, rwy'n anaspeptig am y peth.

## Dadnamu

Sylwch fod y rhan fwyaf o ddulliau rhestr yn addasu'r ddadl ac yn dychwelyd
`None`. Mae hyn yn groes i ddulliau llinyn, sy'n dychwelyd llinyn newydd ac
yn gadael yr un gwreiddiol fel y mae.

Os ydych yn arfer ysgrifennu cod llinyn fel hyn:

```python
word = 'plumage!'
word = word.strip('!')
word
```

Mae'n demtasiwn ysgrifennu cod rhestr fel hyn:

```python
t = [1, 2, 3]
t = t.remove(3)           # WRONG!
```

Mae `remove` yn addasu'r rhestr ac yn dychwelyd `None`, felly mae'n debygol
y bydd y gweithrediad nesaf a berfformiwch gyda `t` yn methu.

```python
%%expect AttributeError

t.remove(2)
```

Mae'r neges wall hon angen tipyn o esbonio. Mae **priodoledd** o
wrthrych yn newidyn neu'n ddull sy'n gysylltiedig ag ef. Yn yr achos hwn,
`None` yw gwerth `t`, sy'n wrthrych `NoneType`, nad oes ganddo briodoledd o'r
enw `remove`, felly `AttributeError` yw'r canlyniad.

Os gwelwch neges wall fel hon, dylech edrych yn ôl drwy'r rhaglen a gweld a
allech fod wedi galw dull rhestr yn anghywir.

## Rhestr Termau'r Bennod

**rhestr:**
Gwrthrych sy'n cynnwys dilyniant o werthoedd.

**elfen:**
Un o'r gwerthoedd mewn rhestr neu ddilyniant arall.

**rhestr nythol:**
Rhestr sy'n elfen o restr arall.

**terfynydd:**
Nod neu linyn a ddefnyddir i nodi ble y dylid rhannu llinyn.

**cyfwerth:**
Yn meddu ar yr un gwerth.

**unfath:**
Bod yr un gwrthrych (sy'n awgrymu cyfwerthedd).

**cyfeiriad:**
Y cysylltiad rhwng newidyn a'i werth.

**wedi'i arallenwi:**
Os oes mwy nag un newidyn yn cyfeirio at wrthrych, mae'r gwrthrych wedi'i
arallenwi.

**priodoledd:**
Un o'r gwerthoedd wedi'u henwi sy'n gysylltiedig â gwrthrych.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn y bennod hon, defnyddiais y geiriau "contrafibularities" ac "anaspeptic",
ond nid ydynt mewn gwirionedd yn eiriau Saesneg go iawn. Fe'u defnyddiwyd yn
y rhaglen deledu Brydeinig *Black Adder*, Cyfres 3, Pennod 2, "Ink and
Incapability".

Fodd bynnag, pan ofynnais i ChatGPT 3.5 (fersiwn Awst 3, 2023) o ble y daeth
y geiriau hynny, honnodd i ddechrau eu bod o Monty Python, ac yn ddiweddarach
honnodd eu bod o ddrama Tom Stoppard, *Rosencrantz and Guildenstern Are
Dead*.

Os gofynnwch nawr, efallai y cewch ganlyniadau gwahanol. Ond mae'r
enghraifft hon yn atgoffâd nad yw cynorthwywyr rhithwir bob amser yn gywir,
felly dylech wirio a yw'r canlyniadau'n gywir. Wrth i chi ennill profiad,
cewch synnwyr o ba gwestiynau y gall cynorthwywyr rhithwir eu hateb yn
ddibynadwy. Yn yr enghraifft hon, gall chwiliad gwe confensiynol adnabod
tarddiad y geiriau hyn yn gyflym.

Os ewch yn sownd ar unrhyw un o ymarferion y bennod hon, ystyriwch ofyn i
gynorthwyydd rhithwir am help. Os cewch ganlyniad sy'n defnyddio nodweddion
nad ydym wedi'u dysgu eto, gallwch roi "rôl" i'r cynorthwyydd rhithwir.

Er enghraifft, cyn i chi ofyn cwestiwn, ceisiwch deipio "Role: Basic Python
Programming Instructor". Ar ôl hynny, dylai'r ymatebion a gewch ddefnyddio
dim ond nodweddion sylfaenol. Os gwelwch o hyd nodweddion nad ydych wedi'u
dysgu, gallwch ddilyn i fyny gyda "Can you write that using only basic
Python features?"

### Ymarfer

Mae dau air yn anagramau os gallwch ad-drefnu llythrennau un i sillafu'r
llall. Er enghraifft, mae `tops` yn anagram o `stop`.

Un ffordd o wirio a yw dau air yn anagramau yw trefnu'r llythrennau yn y
ddau air. Os yw'r rhestri o lythrennau wedi'u trefnu'r un fath, mae'r
geiriau'n anagramau.

Ysgrifennwch swyddogaeth o'r enw `is_anagram` sy'n cymryd dau linyn ac yn
dychwelyd `True` os ydynt yn anagramau.

I'ch helpu ddechrau, dyma amlinelliad o'r swyddogaeth gyda doctestau.

```python
def is_anagram(word1, word2):
    """Checks whether two words are anagrams.
    
    >>> is_anagram('tops', 'stop')
    True
    >>> is_anagram('skate', 'takes')
    True
    >>> is_anagram('tops', 'takes')
    False
    >>> is_anagram('skate', 'stop')
    False
    """
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(is_anagram)
```

Gan ddefnyddio eich swyddogaeth a'r rhestr eiriau, darganfyddwch holl
anagramau `takes`.

```python
# Ateb yma
```

### Ymarfer

Mae Python yn darparu swyddogaeth gynhenid o'r enw `reversed` sy'n cymryd fel
dadl ddilyniant o elfennau — fel rhestr neu linyn — ac yn dychwelyd gwrthrych
`reversed` sy'n cynnwys yr elfennau mewn trefn wrthdro.

```python
reversed('parrot')
```

Os ydych am gael yr elfennau wedi'u gwrthdroi mewn rhestr, gallwch ddefnyddio'r
swyddogaeth `list`.

```python
list(reversed('parrot'))
```

Neu os ydych eu heisiau mewn llinyn, gallwch ddefnyddio'r dull `join`.

```python
''.join(reversed('parrot'))
```

Felly gallwn ysgrifennu swyddogaeth sy'n gwrthdroi gair fel hyn.

```python
def reverse_word(word):
    return ''.join(reversed(word))
```

Mae palindrom yn air sy'n cael ei sillafu'r un fath ymlaen ac yn ôl, fel
"noon" a "rotator". Ysgrifennwch swyddogaeth o'r enw `is_palindrome` sy'n
cymryd dadl llinyn ac yn dychwelyd `True` os yw'n balindrom a `False` fel
arall.

Dyma amlinelliad o'r swyddogaeth gyda doctestau y gallwch eu defnyddio i
wirio eich swyddogaeth.

```python
def is_palindrome(word):
    """Check if a word is a palindrome.
    
    >>> is_palindrome('bob')
    True
    >>> is_palindrome('alice')
    False
    >>> is_palindrome('a')
    True
    >>> is_palindrome('')
    True
    """
    return False
```

```python
# Ateb yma
```

```python
run_doctests(is_palindrome)
```

Gallwch ddefnyddio'r ddolen ganlynol i ddarganfod holl balindromau'r rhestr
eiriau sydd ag o leiaf 7 llythyren.

```python
for word in word_list:
    if len(word) >= 7 and is_palindrome(word):
        print(word)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `reverse_sentence` sy'n cymryd fel dadl
linyn sy'n cynnwys unrhyw nifer o eiriau wedi'u gwahanu gan fylchau. Dylai
ddychwelyd llinyn newydd sy'n cynnwys yr un geiriau mewn trefn wrthdro. Er
enghraifft, os yw'r ddadl yn "Reverse this sentence", dylai'r canlyniad fod
yn "Sentence this reverse".

Awgrym: Gallwch ddefnyddio'r dull `capitalize` i wneud priflythyren o'r gair
cyntaf a throsi'r geiriau eraill yn llythrennau bach.

I'ch helpu ddechrau, dyma amlinelliad o'r swyddogaeth gyda doctestau.

```python
def reverse_sentence(input_string):
    '''Reverse the words in a string and capitalize the first.
    
    >>> reverse_sentence('Reverse this sentence')
    'Sentence this reverse'

    >>> reverse_sentence('Python')
    'Python'

    >>> reverse_sentence('')
    ''

    >>> reverse_sentence('One for all and all for one')
    'One for all and all for one'
    '''
    return None
```

```python
# Ateb yma
```

```python
run_doctests(reverse_sentence)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `total_length` sy'n cymryd rhestr o
linynnau ac yn dychwelyd cyfanswm hyd y llinynnau. Dylai cyfanswm hyd y
geiriau yn `word_list` fod yn $902{,}728$.

```python
# Ateb yma
```

```python
# Ateb yma
```


<a id="pennod-10"></a>

# 10. Geiriaduron

Mae'r bennod hon yn cyflwyno math cynhenid o'r enw geiriadur. Mae'n un o
nodweddion gorau Python — ac yn floc adeiladu llawer o algorithmau effeithlon
a chain.

Byddwn yn defnyddio geiriaduron i gyfrifo nifer y geiriau unigryw mewn llyfr
a nifer y troeon y mae pob un yn ymddangos. Ac yn yr ymarferion, byddwn yn
defnyddio geiriaduron i ddatrys posau geiriau.

## Mae Geiriadur yn Fapio

Mae **geiriadur** yn debyg i restr, ond yn fwy cyffredinol. Mewn
rhestr, mae'n rhaid i'r mynegeion fod yn gyfanrifau; mewn geiriadur gallant
fod yn (bron) unrhyw fath. Er enghraifft, tybiwch ein bod yn gwneud rhestr o
eiriau rhifau, fel hyn.

```python
lst = ['zero', 'one', 'two']
```

Gallwn ddefnyddio cyfanrif fel mynegai i gael y gair cyfatebol.

```python
lst[1]
```

Ond tybiwch ein bod am fynd i'r cyfeiriad arall, a chwilio am air i gael y
cyfanrif cyfatebol. Ni allwn wneud hynny gyda rhestr, ond gallwn gyda
geiriadur. Byddwn yn dechrau drwy greu geiriadur gwag a'i neilltuo i
`numbers`.

```python
numbers = {}
numbers
```

Mae'r cromfachau cyrliog, `{}`, yn cynrychioli geiriadur gwag. I ychwanegu
eitemau at y geiriadur, byddwn yn defnyddio cromfachau sgwâr.

```python
numbers['zero'] = 0
```

Mae'r neilltuad hwn yn ychwanegu **eitem** at y geiriadur, sy'n
cynrychioli cysylltiad **allwedd** a **gwerth**. Yn yr
enghraifft hon, y llinyn `'zero'` yw'r allwedd a'r cyfanrif `0` yw'r gwerth.
Os dangoswn y geiriadur, gwelwn ei fod yn cynnwys un eitem, sy'n cynnwys
allwedd a gwerth wedi'u gwahanu gan golon, `:`.

```python
numbers
```

Gallwn ychwanegu mwy o eitemau fel hyn.

```python
numbers['one'] = 1
numbers['two'] = 2
numbers
```

Nawr mae'r geiriadur yn cynnwys tair eitem.

I chwilio am allwedd a chael y gwerth cyfatebol, rydym yn defnyddio'r
gweithredydd cromfachau.

```python
numbers['two']
```

Os nad yw'r allwedd yn y geiriadur, cawn `KeyError`.

```python
%%expect KeyError
numbers['three']

```

Mae'r swyddogaeth `len` yn gweithio ar eiriaduron; mae'n dychwelyd nifer yr
eitemau.

```python
len(numbers)
```

Mewn iaith fathemategol, mae geiriadur yn cynrychioli **mapio** o
allweddi i werthoedd, felly gallwch hefyd ddweud bod pob allwedd yn "mapio
i" werth. Yn yr enghraifft hon, mae pob gair rhif yn mapio i'r cyfanrif
cyfatebol.

Mae'r ffigur canlynol yn dangos y diagram cyflwr ar gyfer `numbers`.

```python
from diagram import make_dict, Binding, Value

d1 = make_dict(numbers, dy=-0.3, offsetx=0.37)
binding1 = Binding(Value('numbers'), d1)
```

```python
from diagram import diagram, adjust, Bbox

width, height, x, y = [1.83, 1.24, 0.49, 0.85]
ax = diagram(width, height)
bbox = binding1.draw(ax, x, y)
# adjust(x, y, bbox)
```

Cynrychiolir geiriadur gan flwch gyda'r gair "dict" y tu allan a'r eitemau y
tu mewn. Cynrychiolir pob eitem gan allwedd a saeth yn pwyntio at werth. Mae'r
dyfynodau'n nodi mai llinynnau yw'r allweddi yma, nid enwau newidynnau.

## Creu Geiriaduron

Yn yr adran flaenorol fe wnaethom greu geiriadur gwag ac ychwanegu eitemau un
ar y tro gan ddefnyddio'r gweithredydd cromfachau. Yn lle hynny, gallem fod
wedi creu'r geiriadur i gyd ar unwaith fel hyn.

```python
numbers = {'zero': 0, 'one': 1, 'two': 2}
```

Mae pob eitem yn cynnwys allwedd a gwerth wedi'u gwahanu gan golon. Mae'r
eitemau wedi'u gwahanu gan atalnodau ac wedi'u hamgáu mewn cromfachau cyrliog.

Ffordd arall o greu geiriadur yw defnyddio'r swyddogaeth `dict`. Gallwn
wneud geiriadur gwag fel hyn.

```python
empty = dict()
empty
```

A gallwn wneud copi o eiriadur fel hyn.

```python
numbers_copy = dict(numbers)
numbers_copy
```

Mae'n aml yn ddefnyddiol gwneud copi cyn perfformio gweithrediadau sy'n
addasu geiriaduron.

<a id="section_dictionary_in_operator"></a>

## Y Gweithredydd in

Mae'r gweithredydd `in` yn gweithio ar eiriaduron hefyd; mae'n dweud wrthych
a yw rhywbeth yn ymddangos fel *allwedd* yn y geiriadur.

```python
'one' in numbers
```

Nid yw'r gweithredydd `in` yn gwirio a yw rhywbeth yn ymddangos fel gwerth.

```python
1 in numbers
```

I weld a yw rhywbeth yn ymddangos fel gwerth mewn geiriadur, gallwch
ddefnyddio'r dull `values`, sy'n dychwelyd dilyniant o werthoedd, ac yna
ddefnyddio'r gweithredydd `in`.

```python
1 in numbers.values()
```

Mae'r eitemau mewn geiriadur Python yn cael eu storio mewn **tabl hash**,
sef ffordd o drefnu data sydd â phriodwedd ryfeddol: mae'r gweithredydd `in`
yn cymryd tua'r un faint o amser ni waeth faint o eitemau sydd yn y geiriadur.
Mae hynny'n ei gwneud hi'n bosibl ysgrifennu rhai algorithmau rhyfeddol o
effeithlon.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

I ddangos hyn, byddwn yn cymharu dau algorithm ar gyfer darganfod parau o
eiriau lle mae un yn wrthdro'r llall — fel `stressed` a `desserts`. Byddwn
yn dechrau drwy ddarllen y rhestr eiriau.

```python
word_list = open('words.txt').read().split()
len(word_list)
```

A dyma `reverse_word` o'r bennod flaenorol.

```python
def reverse_word(word):
    return ''.join(reversed(word))
```

Mae'r swyddogaeth ganlynol yn dolennu drwy'r geiriau yn y rhestr. Ar gyfer
pob un, mae'n gwrthdroi'r llythrennau ac yna'n gwirio a yw'r gair wedi'i
wrthdroi yn y rhestr eiriau.

```python
def too_slow():
    count = 0
    for word in word_list:
        if reverse_word(word) in word_list:
            count += 1
    return count
```

Mae'r swyddogaeth hon yn cymryd mwy na munud i redeg. Y broblem yw bod y
gweithredydd `in` yn gwirio'r geiriau yn y rhestr un ar y tro, gan ddechrau
ar y dechrau. Os nad yw'n darganfod yr hyn mae'n chwilio amdano — sy'n
digwydd y rhan fwyaf o'r amser — mae'n rhaid iddo chwilio yr holl ffordd i'r
diwedd.

I fesur pa mor hir y mae swyddogaeth yn ei gymryd, gallwn ddefnyddio `%time`,
sef un o "orchmynion hud cynhenid" Jupyter. Nid yw'r gorchmynion hyn yn rhan
o iaith Python, felly efallai na fyddant yn gweithio mewn amgylcheddau
datblygu eraill.

```python
# %time too_slow()
```

Ac mae'r gweithredydd `in` y tu mewn i'r ddolen, felly mae'n rhedeg unwaith
ar gyfer pob gair. Gan fod mwy na 100,000 o eiriau yn y rhestr, ac ar gyfer
pob un rydym yn gwirio mwy na 100,000 o eiriau, cyfanswm nifer y cymariaethau
yw nifer y geiriau wedi'i sgwario — yn fras — sy'n bron 13 biliwn.

```python
len(word_list)**2
```

Gallwn wneud y swyddogaeth hon yn llawer cyflymach gyda geiriadur. Mae'r
ddolen ganlynol yn creu geiriadur sy'n cynnwys y geiriau fel allweddi.

```python
word_dict = {}
for word in word_list:
    word_dict[word] = 1
```

Mae'r gwerthoedd yn `word_dict` i gyd yn `1`, ond gallent fod yn unrhyw
beth, am na fyddwn byth yn chwilio amdanynt — dim ond i wirio a yw allwedd
yn bodoli y byddwn yn defnyddio'r geiriadur hwn.

Nawr dyma fersiwn o'r swyddogaeth flaenorol sy'n disodli `word_list` â
`word_dict`.

```python
def much_faster():
    count = 0
    for word in word_dict:
        if reverse_word(word) in word_dict:
            count += 1
    return count
```

Mae'r swyddogaeth hon yn cymryd llai na chanfed ran o eiliad, felly mae tua
10,000 o weithiau'n gyflymach na'r fersiwn flaenorol.

Yn gyffredinol, mae'r amser y mae'n ei gymryd i ddarganfod elfen mewn rhestr
yn gymesur â hyd y rhestr. Mae'r amser y mae'n ei gymryd i ddarganfod
allwedd mewn geiriadur bron yn gyson — waeth beth fo nifer yr eitemau.

```python
%time much_faster()
```

## Casgliad o Gyfrifon

Tybiwch fod gennych linyn a'ch bod am gyfrif sawl gwaith y mae pob llythyren
yn ymddangos. Mae geiriadur yn arf da ar gyfer y gwaith hwn. Byddwn yn
dechrau gyda geiriadur gwag.

```python
counter = {}
```

Wrth i ni ddolennu drwy'r llythrennau yn y llinyn, tybiwch ein bod yn gweld
y llythyren `'a'` am y tro cyntaf. Gallwn ei hychwanegu at y geiriadur fel
hyn.

```python
counter['a'] = 1
```

Mae'r gwerth `1` yn nodi ein bod wedi gweld y llythyren unwaith. Yn
ddiweddarach, os gwelwn yr un llythyren eto, gallwn gynyddu'r cyfrif fel hyn.

```python
counter['a'] += 1
```

Nawr mae'r gwerth sy'n gysylltiedig ag `'a'` yn `2`, am ein bod wedi gweld y
llythyren ddwywaith.

```python
counter
```

Mae'r swyddogaeth ganlynol yn defnyddio'r nodweddion hyn i gyfrif nifer y
troeon y mae pob llythyren yn ymddangos mewn llinyn.

```python
def value_counts(string):
    counter = {}
    for letter in string:
        if letter not in counter:
            counter[letter] = 1
        else:
            counter[letter] += 1
    return counter
```

Bob tro drwy'r ddolen, os nad yw `letter` yn y geiriadur, rydym yn creu
eitem newydd gydag allwedd `letter` a gwerth `1`. Os yw `letter` eisoes yn y
geiriadur rydym yn cynyddu'r gwerth sy'n gysylltiedig â `letter`.

Dyma enghraifft.

```python
counter = value_counts('brontosaurus')
counter
```

Mae'r eitemau yn `counter` yn dangos bod y llythyren `'b'` yn ymddangos
unwaith, `'r'` yn ymddangos ddwywaith, ac yn y blaen.

## Dolennu a Geiriaduron

Os defnyddiwch eiriadur mewn gosodiad `for`, mae'n traversio allweddi'r
geiriadur. I ddangos hyn, gadewch i ni wneud geiriadur sy'n cyfrif y
llythrennau yn `'banana'`.

```python
counter = value_counts('banana')
counter
```

Mae'r ddolen ganlynol yn argraffu'r allweddi, sef y llythrennau.

```python
for key in counter:
    print(key)
```

I argraffu'r gwerthoedd, gallwn ddefnyddio'r dull `values`.

```python
for value in counter.values():
    print(value)
```

I argraffu'r allweddi a'r gwerthoedd, gallwn ddolennu drwy'r allweddi a
chwilio am y gwerthoedd cyfatebol.

```python
for key in counter:
    value = counter[key]
    print(key, value)
```

Yn y bennod nesaf, fe welwn ffordd fwy cryno o wneud yr un peth.

## Rhestri a Geiriaduron

Gallwch roi rhestr mewn geiriadur fel gwerth. Er enghraifft, dyma eiriadur
sy'n mapio o'r rhif `4` i restr o bedair llythyren.

```python
d = {4: ['r', 'o', 'u', 's']}
d
```

Ond ni allwch roi rhestr mewn geiriadur fel allwedd. Dyma beth sy'n digwydd
os ceisiwn.

```python
%%expect TypeError
letters = list('abcd')
d[letters] = 4
```

Soniais yn gynharach bod geiriaduron yn defnyddio tablau hash, a bod hynny'n
golygu bod yn rhaid i'r allweddi fod yn **hashadwy**.

Mae **hash** yn swyddogaeth sy'n cymryd gwerth (o unrhyw fath) ac yn
dychwelyd cyfanrif. Mae geiriaduron yn defnyddio'r cyfanrifau hyn, a elwir
yn werthoedd hash, i storio ac i chwilio am allweddi.

Dim ond os yw allwedd yn anghyfnewidiol y mae'r system hon yn gweithio, fel
bod ei gwerth hash bob amser yr un fath. Ond os yw allwedd yn gyfnewidiol,
gallai ei gwerth hash newid, ac ni fyddai'r geiriadur yn gweithio. Dyna pam
mae'n rhaid i allweddi fod yn hashadwy, a pham nad yw mathau cyfnewidiol fel
rhestri.

Gan fod geiriaduron yn gyfnewidiol, ni ellir eu defnyddio fel allweddi,
chwaith. Ond *gallant* gael eu defnyddio fel gwerthoedd.

## Casglu Rhestr

Ar gyfer llawer o dasgau rhaglennu, mae'n ddefnyddiol dolennu drwy un rhestr
neu eiriadur wrth adeiladu un arall. Fel enghraifft, byddwn yn dolennu drwy'r
geiriau yn `word_dict` ac yn gwneud rhestr o balindromau — hynny yw, geiriau
sy'n cael eu sillafu'r un fath ymlaen ac yn ôl, fel "noon" a "rotator".

Yn y bennod flaenorol, gofynnodd un o'r ymarferion i chi ysgrifennu
swyddogaeth sy'n gwirio a yw gair yn balindrom. Dyma ddatrysiad sy'n
defnyddio `reverse_word`.

```python
def is_palindrome(word):
    """Check if a word is a palindrome."""
    return reverse_word(word) == word
```

Os dolennwn drwy'r geiriau yn `word_dict`, gallwn gyfrif nifer y
palindromau fel hyn.

```python
count = 0

for word in word_dict:
    if is_palindrome(word):
        count +=1
        
count
```

Erbyn hyn, mae'r patrwm hwn yn gyfarwydd.

* Cyn y ddolen, cychwynnir `count` i `0`.

* Y tu mewn i'r ddolen, os yw `word` yn balindrom, rydym yn cynyddu
  `count`.

* Pan ddaw'r ddolen i ben, mae `count` yn cynnwys cyfanswm nifer y
  palindromau.

Gallwn ddefnyddio patrwm tebyg i wneud rhestr o balindromau.

```python
palindromes = []

for word in word_dict:
    if is_palindrome(word):
        palindromes.append(word)

palindromes[:10]
```

Dyma sut mae'n gweithio:

* Cyn y ddolen, cychwynnir `palindromes` gyda rhestr wag.

* Y tu mewn i'r ddolen, os yw `word` yn balindrom, rydym yn ei ychwanegu at
  ddiwedd `palindromes`.

* Pan ddaw'r ddolen i ben, mae `palindromes` yn rhestr o balindromau.

Yn y ddolen hon, defnyddir `palindromes` fel **cronwr**, sef newidyn
sy'n casglu neu'n cronni data yn ystod cyfrifiant.

Nawr tybiwch ein bod am ddewis dim ond palindromau sydd â saith llythyren
neu fwy. Gallwn ddolennu drwy `palindromes` a gwneud rhestr newydd sy'n
cynnwys dim ond palindromau hir.

```python
long_palindromes = []

for word in palindromes:
    if len(word) >= 7:
        long_palindromes.append(word)
        
long_palindromes
```

Gelwir dolennu drwy restr fel hyn, gan ddewis rhai elfennau a hepgor eraill,
yn **hidlo**.

## Nodiadau

Os rhedoch y swyddogaeth `fibonacci` o Bennod 6 ([Fibonacci](#section_fibonacci)),
efallai eich bod wedi sylwi, po fwyaf yw'r ddadl a roddwch, hwyaf yr amser y
mae'r swyddogaeth yn ei gymryd i redeg.

```python
def fibonacci(n):
    if n == 0:
        return 0
    
    if n == 1:
        return 1

    return fibonacci(n-1) + fibonacci(n-2)
```

Hefyd, mae'r amser rhedeg yn cynyddu'n gyflym. I ddeall pam, ystyriwch y
ffigur canlynol, sy'n dangos y **graff galwadau** ar gyfer
`fibonacci` gyda `n=4`:

```python
from diagram import make_binding, Frame, Arrow

bindings = [make_binding('n', i) for i in range(5)]
frames = [Frame([binding]) for binding in bindings]
```

```python
arrowprops = dict(arrowstyle="-", color='gray', alpha=0.5, ls='-', lw=0.5)

def left_arrow(ax, bbox1, bbox2):
    x = bbox1.xmin + 0.1
    y = bbox1.ymin
    dx = bbox2.xmax - x - 0.1
    dy = bbox2.ymax - y
    arrow = Arrow(dx=dx, dy=dy, arrowprops=arrowprops)
    return arrow.draw(ax, x, y)

def right_arrow(ax, bbox1, bbox2):
    x = bbox1.xmax - 0.1
    y = bbox1.ymin
    dx = bbox2.xmin - x + 0.1
    dy = bbox2.ymax - y
    arrow = Arrow(dx=dx, dy=dy, arrowprops=arrowprops)
    return arrow.draw(ax, x, y)
```

```python
from diagram import diagram, adjust, Bbox

width, height, x, y = [4.94, 2.16, -1.03, 1.91]
ax = diagram(width, height)

dx = 0.6
dy = 0.55

bboxes = []
bboxes.append(frames[4].draw(ax, x+6*dx, y))

bboxes.append(frames[3].draw(ax, x+4*dx, y-dy))
bboxes.append(frames[2].draw(ax, x+8*dx, y-dy))

bboxes.append(frames[2].draw(ax, x+3*dx, y-2*dy))
bboxes.append(frames[1].draw(ax, x+5*dx, y-2*dy))
bboxes.append(frames[1].draw(ax, x+7*dx, y-2*dy))
bboxes.append(frames[0].draw(ax, x+9*dx, y-2*dy))

bboxes.append(frames[1].draw(ax, x+2*dx, y-3*dy))
bboxes.append(frames[0].draw(ax, x+4*dx, y-3*dy))

left_arrow(ax, bboxes[0], bboxes[1])
left_arrow(ax, bboxes[1], bboxes[3])
left_arrow(ax, bboxes[3], bboxes[7])
left_arrow(ax, bboxes[2], bboxes[5])

right_arrow(ax, bboxes[0], bboxes[2])
right_arrow(ax, bboxes[1], bboxes[4])
right_arrow(ax, bboxes[2], bboxes[6])
right_arrow(ax, bboxes[3], bboxes[8])

bbox = Bbox.union(bboxes)
# adjust(x, y, bbox)
```

Mae graff galwadau'n dangos set o fframiau swyddogaeth, gyda llinellau'n
cysylltu pob ffram â fframiau'r swyddogaethau y mae'n eu galw. Ar frig y
graff, mae `fibonacci` gyda `n=4` yn galw `fibonacci` gyda `n=3` ac `n=2`.
Yn ei dro, mae `fibonacci` gyda `n=3` yn galw `fibonacci` gyda `n=2` ac
`n=1`. Ac yn y blaen.

Cyfrwch sawl gwaith y gelwir `fibonacci(0)` a `fibonacci(1)`. Mae hwn yn
ddatrysiad aneffeithlon i'r broblem, ac mae'n gwaethygu wrth i'r ddadl fynd
yn fwy.

Un datrysiad yw cadw golwg ar werthoedd sydd eisoes wedi'u cyfrifo drwy eu
storio mewn geiriadur. Gelwir gwerth a gyfrifwyd o'r blaen ac a storir i'w
ddefnyddio'n ddiweddarach yn **nodyn**. Dyma fersiwn "nodyn-ol" o
`fibonacci`:

```python
known = {0:0, 1:1}

def fibonacci_memo(n):
    if n in known:
        return known[n]

    res = fibonacci_memo(n-1) + fibonacci_memo(n-2)
    known[n] = res
    return res
```

Mae `known` yn eiriadur sy'n cadw golwg ar rifau Fibonacci rydym eisoes yn
eu gwybod. Mae'n dechrau gyda dwy eitem: mae `0` yn mapio i `0` ac mae `1`
yn mapio i `1`.

Pryd bynnag y gelwir `fibonacci_memo`, mae'n gwirio `known`. Os yw'r
canlyniad eisoes yno, gall ddychwelyd ar unwaith. Fel arall mae'n rhaid
iddo gyfrifo'r gwerth newydd, ei ychwanegu at y geiriadur, a'i ddychwelyd.

Wrth gymharu'r ddwy swyddogaeth, mae `fibonacci(40)` yn cymryd tua 30
eiliad i redeg. Mae `fibonacci_memo(40)` yn cymryd tua 30 microeiliad,
felly mae tua miliwn o weithiau'n gyflymach. Yn llyfr nodiadau'r bennod hon,
cewch weld o ble daw'r mesuriadau hyn.

```python
# %time fibonacci(40)
```

```python
%time fibonacci_memo(40)
```

## Dadnamu

Wrth i chi weithio gyda setiau data mwy, gall ddod yn drwsgl dadnamu drwy
argraffu a gwirio'r allbwn â llaw. Dyma rai awgrymiadau ar gyfer dadnamu
setiau data mawr:

1. Lleihewch y mewnbwn: Os yn bosibl, lleihewch faint y set ddata. Er
   enghraifft, os yw'r rhaglen yn darllen ffeil destun, dechreuwch gyda dim
   ond y 10 llinell gyntaf, neu gyda'r enghraifft leiaf y gallwch ei
   darganfod. Gallwch naill ai olygu'r ffeiliau eu hunain, neu (yn well)
   addasu'r rhaglen fel ei bod ond yn darllen y `n` llinell gyntaf.

   Os oes gwall, gallwch leihau `n` i'r gwerth lleiaf lle mae'r gwall yn
   digwydd. Wrth i chi ddarganfod a chywiro gwallau, gallwch gynyddu `n`
   yn raddol.

2. Gwiriwch grynodebau a mathau: Yn lle argraffu a gwirio'r set ddata
   gyfan, ystyriwch argraffu crynodebau o'r data — er enghraifft, nifer yr
   eitemau mewn geiriadur neu gyfanswm rhestr o rifau.

   Achos cyffredin o wallau rhedeg yw gwerth nad yw o'r math cywir. I
   ddadnamu'r math hwn o wall, mae'n aml yn ddigon argraffu math gwerth.

3. Ysgrifennwch hunan-wiriadau: Weithiau gallwch ysgrifennu cod i wirio am
   wallau'n awtomatig. Er enghraifft, os ydych yn cyfrifo cyfartaledd
   rhestr o rifau, gallech wirio nad yw'r canlyniad yn fwy na'r elfen fwyaf
   yn y rhestr nac yn llai na'r lleiaf. Gelwir hyn yn "wiriad synnwyr" am ei
   fod yn canfod canlyniadau sy'n "ddiynsawdd".

   Math arall o wiriad sy'n cymharu canlyniadau dau gyfrifiant gwahanol i
   weld a ydynt yn gyson. Gelwir hyn yn "wiriad cysondeb".

4. Fformatiwch yr allbwn: Gall fformatio allbwn dadnamu ei gwneud yn haws
   sylwi ar wall. Gwelsom enghraifft ym Mhennod 6 ([Dadnamu](#section_debugging_factorial)).
   Arf arall y gallech ei chael yn ddefnyddiol yw'r modiwl `pprint`, sy'n
   darparu swyddogaeth `pprint` sy'n dangos mathau cynhenid mewn fformat
   mwy darllenadwy i bobl (saif `pprint` am "pretty print").

   Unwaith eto, gall amser a dreuliwch yn adeiladu sgaffaldiau leihau'r
   amser a dreuliwch yn dadnamu.

## Rhestr Termau'r Bennod

**geiriadur:**
Gwrthrych sy'n cynnwys parau allwedd-gwerth, a elwir hefyd yn eitemau.

**eitem:**
Mewn geiriadur, enw arall ar bâr allwedd-gwerth.

**allwedd:**
Gwrthrych sy'n ymddangos mewn geiriadur fel rhan gyntaf pâr allwedd-gwerth.

**gwerth:**
Gwrthrych sy'n ymddangos mewn geiriadur fel ail ran pâr allwedd-gwerth. Mae
hyn yn fwy penodol na'n defnydd blaenorol o'r gair "gwerth".

**mapio:**
Perthynas lle mae pob elfen o un set yn cyfateb i elfen o set arall.

**tabl hash:**
Casgliad o barau allwedd-gwerth wedi'u trefnu fel y gallwn chwilio am
allwedd a darganfod ei gwerth yn effeithlon.

**hashadwy:**
Mae mathau anghyfnewidiol fel cyfanrifau, rhifau pwynt arnawf, a llinynnau'n
hashadwy. Nid yw mathau cyfnewidiol fel rhestri a geiriaduron.

**swyddogaeth hash:**
Swyddogaeth sy'n cymryd gwrthrych ac yn cyfrifo cyfanrif a ddefnyddir i
leoli allwedd mewn tabl hash.

**cronwr:**
Newidyn a ddefnyddir mewn dolen i adio neu gronni canlyniad.

**hidlo:**
Dolennu drwy ddilyniant a dewis neu hepgor elfennau.

**graff galwadau:**
Diagram sy'n dangos pob ffram a grëwyd yn ystod cyflawniad rhaglen, gyda
saeth o bob galwr i bob swyddogaeth a elwir.

**nodyn:**
Gwerth a gyfrifwyd i'w storio er mwyn osgoi cyfrifiant diangen yn y
dyfodol.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn y bennod hon, dywedais fod yn rhaid i'r allweddi mewn geiriadur fod yn
hashadwy a rhoddais esboniad byr. Os hoffech ragor o fanylion, gofynnwch i
gynorthwyydd rhithwir, "Pam mae'n rhaid i allweddi mewn geiriaduron Python
fod yn hashadwy?"

Mewn adran flaenorol, fe wnaethom storio rhestr o eiriau fel allweddi mewn
geiriadur fel y gallem ddefnyddio fersiwn effeithlon o'r gweithredydd `in`.
Gallem fod wedi gwneud yr un peth gan ddefnyddio `set`, sy'n fath data
cynhenid arall. Gofynnwch i gynorthwyydd rhithwir, "Sut rwy'n gwneud set
Python o restr o linynnau a gwirio a yw llinyn yn elfen o'r set?"

### Ymarfer

Mae gan eiriaduron ddull o'r enw `get` sy'n cymryd allwedd a gwerth rhagosodedig. Os yw'r allwedd yn ymddangos yn y geiriadur, mae `get` yn
dychwelyd y gwerth cyfatebol; fel arall mae'n dychwelyd y gwerth
rhagosodedig. Er enghraifft, dyma eiriadur sy'n mapio o'r llythrennau mewn
llinyn i nifer y troeon y maent yn ymddangos.

```python
counter = value_counts('brontosaurus')
```

Os chwiliwn am lythyren sy'n ymddangos yn y gair, mae `get` yn dychwelyd
nifer y troeon y mae'n ymddangos.

```python
counter.get('b', 0)
```

Os chwiliwn am lythyren nad yw'n ymddangos, cawn y gwerth rhagosodedig, `0`.

```python
counter.get('c', 0)
```

Defnyddiwch `get` i ysgrifennu fersiwn fwy cryno o `value_counts`. Dylech
allu dileu'r gosodiad `if`.

### Ymarfer

Beth yw'r gair hiraf y gallwch feddwl amdano lle mae pob llythyren yn
ymddangos unwaith yn unig? Gadewch i ni weld a allwn ddarganfod un hirach
na `unpredictably`.

Ysgrifennwch swyddogaeth o'r enw `has_duplicates` sy'n cymryd dilyniant —
fel rhestr neu linyn — fel paramedr ac yn dychwelyd `True` os oes unrhyw
elfen sy'n ymddangos yn y dilyniant fwy nag unwaith.

I'ch helpu ddechrau, dyma amlinelliad o'r swyddogaeth gyda doctestau.

```python
def has_duplicates(t):
    """Check whether any element in a sequence appears more than once.
    
    >>> has_duplicates('banana')
    True
    >>> has_duplicates('ambidextrously')
    False
    >>> has_duplicates([1, 2, 2])
    True
    >>> has_duplicates([1, 2, 3])
    False
    """
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(has_duplicates)
```

Gallwch ddefnyddio'r ddolen hon i ddarganfod y geiriau hiraf heb lythrennau
wedi'u hailadrodd.

```python
no_repeats = []

for word in word_list:
    if len(word) > 12 and not has_duplicates(word):
        no_repeats.append(word)
        
no_repeats
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `find_repeats` sy'n cymryd geiriadur sy'n
mapio o bob allwedd i gyfrif, fel y canlyniad o `value_counts`. Dylai
ddolennu drwy'r geiriadur a dychwelyd rhestr o allweddi sydd â chyfrifon
mwy nag `1`. Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
def find_repeats(counter):
    """Makes a list of keys with values greater than 1.
    
    counter: dictionary that maps from keys to counts
    
    returns: list of keys
    """
    return []
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau canlynol i brofi eich cod. Yn gyntaf,
byddwn yn gwneud geiriadur sy'n mapio o lythrennau i gyfrifon.

```python
counter1 = value_counts('banana')
counter1
```

Dylai'r canlyniad o `find_repeats` fod yn `['a', 'n']`.

```python
repeats = find_repeats(counter1)
repeats
```

Dyma enghraifft arall sy'n dechrau gyda rhestr o rifau. Dylai'r canlyniad
fod yn `[1, 2]`.

```python
counter1 = value_counts([1, 2, 3, 2, 1])
repeats = find_repeats(counter1)
repeats
```

### Ymarfer

Tybiwch eich bod yn rhedeg `value_counts` gyda dau air gwahanol ac yn
cadw'r canlyniadau mewn dau eiriadur.

```python
counter1 = value_counts('brontosaurus')
counter2 = value_counts('apatosaurus')
```

Mae pob geiriadur yn mapio o set o lythrennau i nifer y troeon y maent yn
ymddangos. Ysgrifennwch swyddogaeth o'r enw `add_counters` sy'n cymryd dau
eiriadur fel hyn ac yn dychwelyd geiriadur newydd sy'n cynnwys pob un o'r
llythrennau a chyfanswm nifer y troeon y maent yn ymddangos yn y naill air
neu'r llall.

Mae yna sawl ffordd o ddatrys y broblem hon. Unwaith y bydd gennych
ddatrysiad sy'n gweithio, ystyriwch ofyn i gynorthwyydd rhithwir am
ddatrysiadau gwahanol.

```python
# Ateb yma
```

```python
# Ateb yma
```

### Ymarfer

Mae gair yn "ymgysylltol" os gallwn ei rannu'n ddau air drwy gymryd
llythrennau bob yn ail. Er enghraifft, mae "schooled" yn air ymgysylltol am
y gellir ei rannu'n "shoe" a "cold".

I ddewis llythrennau bob yn ail o linyn, gallwch ddefnyddio gweithredydd
sleisio gyda thri chydran sy'n nodi ble i ddechrau, ble i stopio, a'r
"maint cam" rhwng y llythrennau.

Yn y sleisen ganlynol, `0` yw'r cydran cyntaf, felly rydym yn dechrau
gyda'r llythyren gyntaf. `None` yw'r ail gydran, sy'n golygu y dylem fynd yr
holl ffordd i ddiwedd y llinyn. A `2` yw'r trydydd cydran, felly mae dau
gam rhwng y llythrennau rydym yn eu dewis.

```python
word = 'schooled'
first = word[0:None:2]
first
```

Yn lle darparu `None` fel yr ail gydran, gallwn gael yr un effaith drwy ei
adael allan yn gyfan gwbl. Er enghraifft, mae'r sleisen ganlynol yn dewis
llythrennau bob yn ail, gan ddechrau gyda'r ail lythyren.

```python
second = word[1::2]
second
```

Ysgrifennwch swyddogaeth o'r enw `is_interlocking` sy'n cymryd gair fel dadl
ac yn dychwelyd `True` os gellir ei rannu'n ddau air ymgysylltol.

```python
# Ateb yma
```

Gallwch ddefnyddio'r ddolen ganlynol i ddarganfod y geiriau ymgysylltol yn
y rhestr eiriau.

```python
for word in word_list:
    if len(word) >= 8 and is_interlocking(word):
        first = word[0::2]
        second = word[1::2]
        print(word, first, second)
```


<a id="pennod-11"></a>

# 11. Tŵpls

Mae'r bennod hon yn cyflwyno un math cynhenid arall, y tŵpl, ac yna'n dangos
sut mae rhestri, geiriaduron, a thŵpls yn gweithio gyda'i gilydd. Mae hefyd yn
cyflwyno neilltuad tŵpl a nodwedd ddefnyddiol ar gyfer swyddogaethau â
rhestrau dadleuon o hyd amrywiol: y gweithredyddion pacio a dadbacio.

Yn yr ymarferion, byddwn yn defnyddio tŵpls, ynghyd â rhestri a geiriaduron,
i ddatrys rhagor o bosau geiriau a gweithredu algorithmau effeithlon.

## Mae Tŵpls yn Debyg i Restri

Mae tŵpl yn ddilyniant o werthoedd. Gall y gwerthoedd fod yn unrhyw fath, ac
fe'u mynegeir â chyfanrifau, felly mae tŵpls yn debyg iawn i restri. Y
gwahaniaeth pwysig yw bod tŵpls yn anghyfnewidiol.

I greu tŵpl, gallwch ysgrifennu rhestr o werthoedd wedi'u gwahanu gan
atalnodau.

```python
t = 'l', 'u', 'p', 'i', 'n'
type(t)
```

Er nad yw'n angenrheidiol, mae'n gyffredin amgáu tŵpls mewn cromfachau.

```python
t = ('l', 'u', 'p', 'i', 'n')
type(t)
```

I greu tŵpl ag un elfen sengl, mae'n rhaid i chi gynnwys atalnod terfynol.

```python
t1 = 'p',
type(t1)
```

Nid yw gwerth sengl mewn cromfachau yn dŵpl.

```python
t2 = ('p')
type(t2)
```

Ffordd arall o greu tŵpl yw'r swyddogaeth gynhenid `tuple`. Heb ddadl, mae'n
creu tŵpl gwag.

```python
t = tuple()
t
```

Os yw'r ddadl yn ddilyniant (llinyn, rhestr, neu dŵpl), y canlyniad yw tŵpl
ag elfennau'r dilyniant.

```python
t = tuple('lupin')
t
```

Am mai `tuple` yw enw swyddogaeth gynhenid, dylech osgoi ei defnyddio fel
enw newidyn.

Mae'r rhan fwyaf o weithredyddion rhestr hefyd yn gweithio gyda thŵpls. Er
enghraifft, mae'r gweithredydd cromfachau'n mynegeio elfen.

```python
t[0]
```

A'r gweithredydd sleisio'n dewis ystod o elfennau.

```python
t[1:3]
```

Mae'r gweithredydd `+` yn cydgatenu tŵpls.

```python
tuple('lup') + ('i', 'n')
```

A'r gweithredydd `*` yn dyblygu tŵpl nifer penodol o weithiau.

```python
tuple('spam') * 2 
```

Mae'r swyddogaeth `sorted` yn gweithio gyda thŵpls — ond rhestr yw'r
canlyniad, nid tŵpl.

```python
sorted(t)
```

Mae'r swyddogaeth `reversed` hefyd yn gweithio gyda thŵpls.

```python
reversed(t)
```

Gwrthrych `reversed` yw'r canlyniad, y gallwn ei drosi'n rhestr neu'n dŵpl.

```python
tuple(reversed(t))
```

Ar sail yr enghreifftiau hyd yn hyn, efallai yr ymddengys bod tŵpls yr un
peth â rhestri.

## Ond Mae Tŵpls yn Anghyfnewidiol

Os ceisiwch addasu tŵpl gyda'r gweithredydd cromfachau, cewch `TypeError`.

```python
%%expect TypeError
t[0] = 'L'
```

Ac nid oes gan dŵpls unrhyw un o'r dulliau sy'n addasu rhestri, fel `append`
a `remove`.

```python
%%expect AttributeError

t.remove('l')
```

Cofiwch mai newidyn neu ddull sy'n gysylltiedig â gwrthrych yw
"priodoledd" — mae'r neges wall hon yn golygu nad oes gan dŵpls ddull o'r
enw `remove`.

Am fod tŵpls yn anghyfnewidiol, maent yn hashadwy, sy'n golygu y gellir eu
defnyddio fel allweddi mewn geiriadur. Er enghraifft, mae'r geiriadur
canlynol yn cynnwys dau dŵpl fel allweddi sy'n mapio i gyfanrifau.

```python
d = {}
d[1, 2] = 3
d[3, 4] = 7
```

Gallwn chwilio am dŵpl mewn geiriadur fel hyn:

```python
d[1, 2]
```

Neu os oes gennym newidyn sy'n cyfeirio at dŵpl, gallwn ei ddefnyddio fel
allwedd.

```python
t = (3, 4)
d[t]
```

Gall tŵpls hefyd ymddangos fel gwerthoedd mewn geiriadur.

```python
t = tuple('abc')
d = {'key': t}
d
```

## Neilltuad Tŵpl

Gallwch roi tŵpl o newidynnau ar ochr chwith neilltuad, a thŵpl o
werthoedd ar y dde.

```python
a, b = 1, 2
```

Neilltuir y gwerthoedd i'r newidynnau o'r chwith i'r dde — yn yr
enghraifft hon, mae `a` yn cael y gwerth `1` ac mae `b` yn cael y gwerth
`2`. Gallwn ddangos y canlyniadau fel hyn:

```python
a, b
```

Yn fwy cyffredinol, os yw ochr chwith neilltuad yn dŵpl, gall yr ochr dde
fod yn unrhyw fath o ddilyniant — llinyn, rhestr, neu dŵpl. Er enghraifft, i
rannu cyfeiriad e-bost yn enw defnyddiwr a pharth, gallech ysgrifennu:

```python
email = 'monty@python.org'
username, domain = email.split('@')
```

Rhestr â dwy elfen yw'r gwerth dychwelyd o `split` — neilltuir yr elfen
gyntaf i `username`, a'r ail i `domain`.

```python
username, domain
```

Mae'n rhaid i nifer y newidynnau ar y chwith a nifer y gwerthoedd ar y dde
fod yr un fath — fel arall cewch `ValueError`.

```python
%%expect ValueError
a, b = 1, 2, 3
```

Mae neilltuad tŵpl yn ddefnyddiol os ydych am gyfnewid gwerthoedd dau
newidyn. Gyda neilltuadau confensiynol, mae'n rhaid i chi ddefnyddio
newidyn dros dro, fel hyn:

```python
temp = a
a = b
b = temp
```

Mae hynny'n gweithio, ond gyda neilltuad tŵpl gallwn wneud yr un peth heb
newidyn dros dro.

```python
a, b = b, a
```

Mae hyn yn gweithio am fod pob un o'r mynegiadau ar y dde yn cael eu
gwerthuso cyn unrhyw un o'r neilltuadau.

Gallwn hefyd ddefnyddio neilltuad tŵpl mewn gosodiad `for`. Er enghraifft, i
ddolennu drwy eitemau mewn geiriadur, gallwn ddefnyddio'r dull `items`.

```python
d = {'one': 1, 'two': 2}

for item in d.items():
    key, value = item
    print(key, '->', value)
```

Bob tro drwy'r ddolen, neilltuir tŵpl sy'n cynnwys allwedd a'r gwerth
cyfatebol i `item`.

Gallwn ysgrifennu'r ddolen hon yn fwy cryno, fel hyn:

```python
for key, value in d.items():
    print(key, '->', value)
```

Bob tro drwy'r ddolen, neilltuir allwedd a'r gwerth cyfatebol yn
uniongyrchol i `key` ac i `value`.

## Tŵpls fel Gwerthoedd Dychwelyd

A siarad yn fanwl gywir, dim ond un gwerth y gall swyddogaeth ei ddychwelyd,
ond os yw'r gwerth yn dŵpl, mae'r effaith yr un fath â dychwelyd sawl gwerth.
Er enghraifft, os ydych am rannu dau gyfanrif a chyfrifo'r cyniferydd a'r
gweddill, mae'n aneffeithlon cyfrifo `x//y` ac yna `x%y`. Mae'n well eu
cyfrifo ill dau ar yr un pryd.

Mae'r swyddogaeth gynhenid `divmod` yn cymryd dwy ddadl ac yn dychwelyd tŵpl
o ddau werth, y cyniferydd a'r gweddill.

```python
divmod(7, 3)
```

Gallwn ddefnyddio neilltuad tŵpl i storio elfennau'r tŵpl mewn dau newidyn.

```python
quotient, remainder = divmod(7, 3)
quotient
```

```python
remainder
```

Dyma enghraifft o swyddogaeth sy'n dychwelyd tŵpl.

```python
def min_max(t):
    return min(t), max(t)
```

Mae `max` a `min` yn swyddogaethau cynhenid sy'n darganfod elfennau mwyaf a
lleiaf dilyniant. Mae `min_max` yn cyfrifo'r ddau ac yn dychwelyd tŵpl o
ddau werth.

```python
min_max([2, 4, 1, 3])
```

Gallwn neilltuo'r canlyniadau i newidynnau fel hyn:

```python
low, high = min_max([2, 4, 1, 3])
low, high
```

## Pacio Dadleuon

Gall swyddogaethau gymryd nifer amrywiol o ddadleuon. Mae enw paramedr sy'n
dechrau gyda'r gweithredydd `*` yn **pacio** dadleuon mewn tŵpl. Er
enghraifft, mae'r swyddogaeth ganlynol yn cymryd unrhyw nifer o ddadleuon ac
yn cyfrifo eu cymedr rhifyddol — hynny yw, eu swm wedi'i rannu â nifer y
dadleuon.

```python
def mean(*args):
    return sum(args) / len(args)
```

Gall y paramedr gael unrhyw enw a hoffech, ond mae `args` yn gonfensiynol.
Gallwn alw'r swyddogaeth fel hyn:

```python
mean(1, 2, 3)
```

Os oes gennych ddilyniant o werthoedd a'ch bod am eu pasio i swyddogaeth fel
sawl dadl, gallwch ddefnyddio'r gweithredydd `*` i **dadbacio**'r
tŵpl. Er enghraifft, mae `divmod` yn cymryd union ddwy ddadl — os pasiwch
dŵpl fel paramedr, cewch wall.

```python
%%expect TypeError
t = (7, 3)
divmod(t)
```

Er bod y tŵpl yn cynnwys dwy elfen, mae'n cyfrif fel un ddadl sengl. Ond os
dadbaciwch y tŵpl, caiff ei drin fel dwy ddadl.

```python
divmod(*t)
```

Gall pacio a dadbacio fod yn ddefnyddiol os ydych am addasu ymddygiad
swyddogaeth bresennol. Er enghraifft, mae'r swyddogaeth hon yn cymryd
unrhyw nifer o ddadleuon, yn dileu'r isaf a'r uchaf, ac yn cyfrifo cymedr
y gweddill.

```python
def trimmed_mean(*args):
    low, high = min_max(args)
    trimmed = list(args)
    trimmed.remove(low)
    trimmed.remove(high)
    return mean(*trimmed)
```

Yn gyntaf mae'n defnyddio `min_max` i ddarganfod yr elfennau isaf ac uchaf.
Yna mae'n trosi `args` yn rhestr fel y gall ddefnyddio'r dull `remove`. Yn
olaf mae'n dadbacio'r rhestr fel bod yr elfennau'n cael eu pasio i `mean`
fel dadleuon ar wahân, yn hytrach nag fel un rhestr sengl.

Dyma enghraifft sy'n dangos yr effaith.

```python
mean(1, 2, 3, 10)
```

```python
trimmed_mean(1, 2, 3, 10)
```

Defnyddir y math hwn o gymedr "wedi'i docio" mewn rhai chwaraeon gyda
beirniadaeth oddrychol — fel plymio a gymnasteg — i leihau effaith
beirniad y mae ei sgôr yn gwyro oddi wrth y lleill.

## Zip

Mae tŵpls yn ddefnyddiol ar gyfer dolennu drwy elfennau dau ddilyniant a
pherfformio gweithrediadau ar elfennau cyfatebol. Er enghraifft, tybiwch fod
dau dîm yn chwarae cyfres o saith gêm, a'n bod yn cofnodi eu sgoriau mewn
dwy restr, un ar gyfer pob tîm.

```python
scores1 = [1, 2, 4, 5, 1, 5, 2]
scores2 = [5, 5, 2, 2, 5, 2, 3]
```

Gadewch i ni weld sawl gêm a enillodd pob tîm. Byddwn yn defnyddio `zip`,
sy'n swyddogaeth gynhenid sy'n cymryd dau ddilyniant neu fwy ac yn
dychwelyd **gwrthrych zip**, a enwir felly am ei fod yn paru
elfennau'r dilyniannau fel dannedd sip.

```python
zip(scores1, scores2)
```

Gallwn ddefnyddio'r gwrthrych zip i ddolennu drwy'r gwerthoedd yn y
dilyniannau mewn parau.

```python
for pair in zip(scores1, scores2):
     print(pair)
```

Bob tro drwy'r ddolen, neilltuir tŵpl o sgoriau i `pair`. Felly gallwn
neilltuo'r sgoriau i newidynnau, a chyfrif buddugoliaethau'r tîm cyntaf, fel
hyn:

```python
wins = 0
for team1, team2 in zip(scores1, scores2):
    if team1 > team2:
        wins += 1
        
wins
```

Yn anffodus, dim ond tair gêm a enillodd y tîm cyntaf a chollodd y gyfres.

Os oes gennych ddwy restr a'ch bod am gael rhestr o barau, gallwch ddefnyddio
`zip` a `list`.

```python
t = list(zip(scores1, scores2))
t
```

Rhestr o dŵpls yw'r canlyniad, felly gallwn gael canlyniad y gêm olaf fel
hyn:

```python
t[-1]
```

Os oes gennych restr o allweddi a rhestr o werthoedd, gallwch ddefnyddio
`zip` a `dict` i wneud geiriadur. Er enghraifft, dyma sut y gallwn wneud
geiriadur sy'n mapio o bob llythyren i'w safle yn yr wyddor.

```python
letters = 'abcdefghijklmnopqrstuvwxyz'
numbers = range(len(letters))
letter_map = dict(zip(letters, numbers))
```

Nawr gallwn chwilio am lythyren a chael ei mynegai yn yr wyddor.

```python
letter_map['a'], letter_map['z']
```

Yn y mapio hwn, `0` yw mynegai `'a'` a `25` yw mynegai `'z'`.

Os oes angen i chi ddolennu drwy elfennau dilyniant a'u mynegeion, gallwch
ddefnyddio'r swyddogaeth gynhenid `enumerate`.

```python
enumerate('abc')
```

**gwrthrych enumerate** yw'r canlyniad sy'n dolennu drwy ddilyniant o
barau, lle mae pob pâr yn cynnwys mynegai (yn dechrau o 0) ac elfen o'r
dilyniant penodol.

```python
for index, element in enumerate('abc'):
    print(index, element)
```

## Cymharu a Threfnu

Mae'r gweithredyddion perthynol yn gweithio gyda thŵpls a dilyniannau eraill.
Er enghraifft, os defnyddiwch y gweithredydd `<` gyda thŵpls, mae'n dechrau
drwy gymharu'r elfen gyntaf o bob dilyniant. Os ydynt yn hafal, mae'n mynd
ymlaen i'r pâr nesaf o elfennau, ac yn y blaen, nes iddo ddarganfod pâr
sy'n wahanol.

```python
(0, 1, 2) < (0, 3, 4)
```

Nid ystyrir elfennau dilynol — hyd yn oed os ydynt yn fawr iawn.

```python
(0, 1, 2000000) < (0, 3, 4)
```

Mae'r ffordd hon o gymharu tŵpls yn ddefnyddiol ar gyfer trefnu rhestr o
dŵpls, neu ddarganfod y lleiaf neu'r mwyaf. Fel enghraifft, gadewch i ni
ddarganfod y llythyren fwyaf cyffredin mewn gair. Yn y bennod flaenorol,
ysgrifennom `value_counts`, sy'n cymryd llinyn ac yn dychwelyd geiriadur
sy'n mapio o bob llythyren i nifer y troeon y mae'n ymddangos.

```python
def value_counts(string):
    counter = {}
    for letter in string:
        if letter not in counter:
            counter[letter] = 1
        else:
            counter[letter] += 1
    return counter
```

Dyma'r canlyniad ar gyfer y llinyn `'banana'`.

```python
counter = value_counts('banana')
counter
```

Gyda dim ond tair eitem, gallwn weld yn hawdd mai `'a'` yw'r llythyren fwyaf
aml, sy'n ymddangos deirgwaith. Ond pe bai mwy o eitemau, byddai'n ddefnyddiol
eu trefnu'n awtomatig.

Gallwn gael yr eitemau o `counter` fel hyn.

```python
items = counter.items()
items
```

Gwrthrych `dict_items` yw'r canlyniad sy'n ymddwyn fel rhestr o dŵpls, felly
gallwn ei drefnu fel hyn.

```python
sorted(items)
```

Yr ymddygiad rhagosodedig yw defnyddio elfen gyntaf pob tŵpl i drefnu'r
rhestr, a defnyddio'r ail elfen i dorri cysylltiadau.

Fodd bynnag, i ddarganfod yr eitemau â'r cyfrifon uchaf, rydym am ddefnyddio'r
ail elfen i drefnu'r rhestr. Gallwn wneud hynny drwy ysgrifennu swyddogaeth
sy'n cymryd tŵpl ac yn dychwelyd yr ail elfen.

```python
def second_element(t):
    return t[1]
```

Yna gallwn basio'r swyddogaeth honno i `sorted` fel dadl ddewisol o'r enw
`key`, sy'n nodi y dylid defnyddio'r swyddogaeth hon i gyfrifo'r
**allwedd trefnu** ar gyfer pob eitem.

```python
sorted_items = sorted(items, key=second_element)
sorted_items
```

Mae'r allwedd drefnu'n pennu trefn yr eitemau yn y rhestr. Mae'r llythyren
â'r cyfrif isaf yn ymddangos gyntaf, a'r llythyren â'r cyfrif uchaf yn
ymddangos olaf. Felly gallwn ddarganfod y llythyren fwyaf cyffredin fel hyn.

```python
sorted_items[-1]
```

Os mai dim ond y mwyafswm rydym ei eisiau, nid oes rhaid i ni drefnu'r
rhestr. Gallwn ddefnyddio `max`, sydd hefyd yn cymryd `key` fel dadl
ddewisol.

```python
max(items, key=second_element)
```

I ddarganfod y llythyren â'r cyfrif isaf, gallem ddefnyddio `min` yn yr un
modd.

## Gwrthdroi Geiriadur

Tybiwch eich bod am wrthdroi geiriadur fel y gallwch chwilio am werth a
chael yr allwedd gyfatebol. Er enghraifft, os oes gennych gyfrifydd geiriau
sy'n mapio o bob gair i nifer y troeon y mae'n ymddangos, gallech wneud
geiriadur sy'n mapio o gyfanrifau i'r geiriau sy'n ymddangos y nifer
hwnnw o weithiau.

Ond mae problem — mae'n rhaid i'r allweddi mewn geiriadur fod yn unigryw,
ond nid yw'r gwerthoedd. Er enghraifft, mewn cyfrifydd geiriau, gallai fod
llawer o eiriau â'r un cyfrif.

Felly un ffordd o wrthdroi geiriadur yw creu geiriadur newydd lle mae'r
gwerthoedd yn rhestri o allweddi o'r gwreiddiol. Fel enghraifft, gadewch i
ni gyfrif y llythrennau yn `parrot`.

```python
d =  value_counts('parrot')
d
```

Os gwrthdrown y geiriadur hwn, dylai'r canlyniad fod yn
`{1: ['p', 'a', 'o', 't'], 2: ['r']}`, sy'n dangos mai `'p'`, `'a'`, `'o'`,
ac `'t'` yw'r llythrennau sy'n ymddangos unwaith, a mai `'r'` yw'r
llythyren sy'n ymddangos ddwywaith.

Mae'r swyddogaeth ganlynol yn cymryd geiriadur ac yn dychwelyd ei wrthdro
fel geiriadur newydd.

```python
def invert_dict(d):
    new = {}
    for key, value in d.items():
        if value not in new:
            new[value] = [key]
        else:
            new[value].append(key)
    return new
```

Mae'r gosodiad `for` yn dolennu drwy'r allweddi a'r gwerthoedd yn `d`. Os
nad yw'r gwerth eisoes yn y geiriadur newydd, caiff ei ychwanegu a'i
gysylltu â rhestr sy'n cynnwys un elfen sengl. Fel arall caiff ei ychwanegu
at y rhestr bresennol.

Gallwn ei phrofi fel hyn:

```python
invert_dict(d)
```

A chawn y canlyniad a ddisgwyliwyd gennym.

Dyma'r enghraifft gyntaf i ni ei gweld lle mae'r gwerthoedd yn y geiriadur
yn rhestri. Fe welwn fwy!

<a id="section_debugging_11"></a>

## Dadnamu

Mae rhestri, geiriaduron, a thŵpls yn **strwythur data**. Yn y
bennod hon rydym yn dechrau gweld strwythurau data cyfansawdd, fel rhestri
o dŵpls, neu eiriaduron sy'n cynnwys tŵpls fel allweddi a rhestri fel
gwerthoedd. Mae strwythurau data cyfansawdd yn ddefnyddiol, ond maent yn
dueddol o achosi gwallau pan fydd strwythur data o'r math, maint, neu
strwythur anghywir. Er enghraifft, os yw swyddogaeth yn disgwyl rhestr o
gyfanrifau a chi'n rhoi cyfanrif plaen iddi (nid mewn rhestr), mae'n debygol
na fydd yn gweithio.

I helpu dadnamu'r mathau hyn o wallau, ysgrifennais fodiwl o'r enw
`structshape` sy'n darparu swyddogaeth, a elwir hefyd yn `structshape`, sy'n
cymryd unrhyw fath o strwythur data fel dadl ac yn dychwelyd llinyn sy'n
crynhoi ei strwythur. Gallwch ei lawrlwytho o
<https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/structshape.py>.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/structshape.py');
```

Gallwn ei fewnforio fel hyn.

```python
from structshape import structshape
```

Dyma enghraifft gyda rhestr syml.

```python
t = [1, 2, 3]
structshape(t)
```

Dyma restr o restri.

```python
t2 = [[1,2], [3,4], [5,6]]
structshape(t2)
```

Os nad yw elfennau'r rhestr o'r un math, mae `structshape` yn eu grwpio yn
ôl math.

```python
t3 = [1, 2, 3, 4.0, '5', '6', [7], [8], 9]
structshape(t3)
```

Dyma restr o dŵpls.

```python
s = 'abc'
lt = list(zip(t, s))
structshape(lt)
```

A dyma eiriadur â thair eitem sy'n mapio cyfanrifau i linynnau.

```python
d = dict(lt) 
structshape(d)
```

Os ydych yn cael trafferth cadw golwg ar eich strwythurau data, gall
`structshape` helpu.

## Rhestr Termau'r Bennod

**pacio:**
Casglu sawl dadl mewn tŵpl.

**dadbacio:**
Trin tŵpl (neu ddilyniant arall) fel sawl dadl.

**gwrthrych zip:**
Canlyniad galw'r swyddogaeth gynhenid `zip`, y gellir ei ddefnyddio i
ddolennu drwy ddilyniant o dŵpls.

**gwrthrych enumerate:**
Canlyniad galw'r swyddogaeth gynhenid `enumerate`, y gellir ei ddefnyddio i
ddolennu drwy ddilyniant o dŵpls.

**allwedd trefnu:**
Gwerth, neu swyddogaeth sy'n cyfrifo gwerth, a ddefnyddir i drefnu elfennau
casgliad.

**strwythur data:**
Casgliad o werthoedd, wedi'u trefnu i berfformio gweithrediadau penodol yn
effeithlon.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Efallai y bydd ymarferion y bennod hon yn fwy anodd nag ymarferion penodau
blaenorol, felly rwy'n eich annog i gael help gan gynorthwyydd rhithwir. Wrth
i chi ofyn cwestiynau mwy anodd, efallai y gwelwch nad yw'r atebion yn gywir
ar yr ymgais gyntaf, felly dyma gyfle i ymarfer llunio anogiadau da a dilyn i
fyny gyda mireiniadau da.

Un strategaeth y gallech ei hystyried yw rhannu problem fawr yn ddarnau y
gellir eu datrys gyda swyddogaethau syml. Gofynnwch i'r cynorthwyydd
rhithwir ysgrifennu'r swyddogaethau a'u profi. Yna, unwaith y byddant yn
gweithio, gofynnwch am ddatrysiad i'r broblem wreiddiol.

Ar gyfer rhai o'r ymarferion isod, rwy'n awgrymu pa strwythurau data ac
algorithmau i'w defnyddio. Efallai y gwelwch yr awgrymiadau hyn yn
ddefnyddiol wrth i chi weithio ar y problemau, ond maent hefyd yn anogiadau
da i'w trosglwyddo i gynorthwyydd rhithwir.

### Ymarfer

Yn y bennod hon dywedais y gellir defnyddio tŵpls fel allweddi mewn
geiriaduron am eu bod yn hashadwy, ac maent yn hashadwy am eu bod yn
anghyfnewidiol. Ond nid yw hynny bob amser yn wir.

Os yw tŵpl yn cynnwys gwerth cyfnewidiol, fel rhestr neu eiriadur, nid yw'r
tŵpl yn hashadwy mwyach am ei fod yn cynnwys elfennau nad ydynt yn hashadwy.
Fel enghraifft, dyma dŵpl sy'n cynnwys dwy restr o gyfanrifau.

```python
list0 = [1, 2, 3]
list1 = [4, 5]

t = (list0, list1)
t
```

Ysgrifennwch linell o god sy'n ychwanegu'r gwerth `6` at ddiwedd yr ail
restr yn `t`. Os dangoswch `t`, dylai'r canlyniad fod yn
`([1, 2, 3], [4, 5, 6])`.

```python
# Ateb yma
```

Ceisiwch greu geiriadur sy'n mapio o `t` i linyn, a chadarnhewch eich bod
yn cael `TypeError`.

```python
# Ateb yma
```

Am fwy ar y pwnc hwn, gofynnwch i gynorthwyydd rhithwir, "A yw tŵpls Python
bob amser yn hashadwy?"

### Ymarfer

Yn y bennod hon fe wnaethom eiriadur sy'n mapio o bob llythyren i'w mynegai
yn yr wyddor.

```python
letters = 'abcdefghijklmnopqrstuvwxyz'
numbers = range(len(letters))
letter_map = dict(zip(letters, numbers))
```

Er enghraifft, `0` yw mynegai `'a'`.

```python
letter_map['a']
```

I fynd i'r cyfeiriad arall, gallwn ddefnyddio mynegeio rhestr. Er
enghraifft, `'b'` yw'r llythyren ym mynegai `1`.

```python
letters[1]
```

Gallwn ddefnyddio `letter_map` a `letters` i amgodio a datgodio geiriau gan
ddefnyddio seiffr Cesar.

Mae seiffr Cesar yn fath gwan o amgryptio sy'n golygu symud pob llythyren
nifer penodol o leoedd yn yr wyddor, gan lapio'n ôl i'r dechrau os oes
angen. Er enghraifft, `'c'` yw `'a'` wedi'i symud 2 ac `'a'` yw `'z'` wedi'i
symud 1.

Ysgrifennwch swyddogaeth o'r enw `shift_word` sy'n cymryd fel paramedrau
linyn a chyfanrif, ac yn dychwelyd llinyn newydd sy'n cynnwys llythrennau'r
llinyn wedi'u symud y nifer penodol o leoedd.

I brofi eich swyddogaeth, cadarnhewch fod "cheer" wedi'i symud 7 yn "jolly"
a "melon" wedi'i symud 16 yn "cubed".

Awgrymiadau: Defnyddiwch y gweithredydd modwlws i lapio'n ôl o `'z'` i
`'a'`. Dolennwch drwy lythrennau'r gair, symudwch bob un, a'u hychwanegu at
restr o lythrennau. Yna defnyddiwch `join` i gydgatenu'r llythrennau'n
llinyn.

Gallwch ddefnyddio'r amlinelliad hwn i ddechrau.

```python
def shift_word(word, n):
    """Shift the letters of `word` by `n` places.
    
    >>> shift_word('cheer', 7)
    'jolly'
    >>> shift_word('melon', 16)
    'cubed'
    """
    return None
```

```python
# Ateb yma
```

```python
shift_word('cheer', 7)
```

```python
shift_word('melon', 16)
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(shift_word)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `most_frequent_letters` sy'n cymryd llinyn
ac yn argraffu'r llythrennau yn nhrefn leihaol amlder.

I gael yr eitemau mewn trefn leihaol, gallwch ddefnyddio `reversed` ynghyd â
`sorted`, neu gallwch basio `reverse=True` fel paramedr allweddair i
`sorted`.

Gallwch ddefnyddio'r amlinelliad hwn o'r swyddogaeth i ddechrau.

```python
def most_frequent_letters(string):
    return None
```

```python
# Ateb yma
```

A'r enghraifft hon i brofi eich swyddogaeth.

```python
most_frequent_letters('brontosaurus')
```

Unwaith y bydd eich swyddogaeth yn gweithio, gallwch ddefnyddio'r cod
canlynol i argraffu'r llythrennau mwyaf cyffredin yn *Dracula*, y gallwn ei
lawrlwytho o Project Gutenberg.

```python
download('https://github.com/AllenDowney/ThinkPython/raw/v3/pg345.txt');
```

Nid yw'r ddadl allweddair `encoding='utf-8'` yn y llyfr printiedig. Dim ond
ar Windows mae ei hangen.

```python
string = open('pg345.txt', encoding='utf-8').read()
most_frequent_letters(string)
```

Yn ôl "Codes and Secret Writing" gan Zim, mae'r dilyniant o lythrennau yn
nhrefn leihaol amlder yn Saesneg yn dechrau gyda "ETAONRISH". Sut mae'r
dilyniant hwn yn cymharu â'r canlyniadau o *Dracula*?

<a id="section_exercise_11"></a>

### Ymarfer

Mewn ymarfer blaenorol, profom a yw dau linyn yn anagramau drwy drefnu
llythrennau'r ddau air a gwirio a yw'r llythrennau wedi'u trefnu'r un fath.
Nawr gadewch i ni wneud y broblem ychydig yn fwy heriol.

Byddwn yn ysgrifennu rhaglen sy'n cymryd rhestr o eiriau ac yn argraffu pob
set o eiriau sy'n anagramau. Dyma enghraifft o sut y gallai'r allbwn edrych:

```
['deltas', 'desalt', 'lasted', 'salted', 'slated', 'staled']
['retainers', 'ternaries']
['generating', 'greatening']
['resmelts', 'smelters', 'termless']
```

Awgrym: Ar gyfer pob gair yn y rhestr eiriau, trefnwch y llythrennau a'u
cydio'n ôl yn llinyn. Gwnewch eiriadur sy'n mapio o'r llinyn hwn, wedi'i
drefnu, i restr o eiriau sy'n anagramau ohono.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

```python
word_list = open('words.txt').read().split()
```

Dyma'r swyddogaeth `sort_word` rydym wedi'i defnyddio o'r blaen.

```python
def sort_word(word):
    return ''.join(sorted(word))
```

```python
# Ateb yma
```

I ddarganfod y rhestr hiraf o anagramau, gallwch ddefnyddio'r swyddogaeth
ganlynol, sy'n cymryd pâr allwedd-gwerth lle mae'r allwedd yn llinyn a'r
gwerth yn rhestr o eiriau. Mae'n dychwelyd hyd y rhestr.

```python
def value_length(pair):
    key, value = pair
    return len(value)
```

Gallwn ddefnyddio'r swyddogaeth hon fel allwedd drefnu i ddarganfod
rhestrau hiraf yr anagramau.

```python
anagram_items = sorted(anagram_dict.items(), key=value_length)
for key, value in anagram_items[-10:]:
    print(value)
```

Os ydych am wybod y geiriau hiraf sydd ag anagramau, gallwch ddefnyddio'r
ddolen ganlynol i argraffu rhai ohonynt.

```python
longest = 7

for key, value in anagram_items:
    if len(value) > 1:
        word_len = len(value[0])
        if word_len > longest:
            longest = word_len
            print(value)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `word_distance` sy'n cymryd dau air â'r un
hyd ac yn dychwelyd nifer y mannau lle mae'r ddau air yn wahanol.

Awgrym: Defnyddiwch `zip` i ddolennu drwy lythrennau cyfatebol y geiriau.

Dyma amlinelliad o'r swyddogaeth gyda doctestau y gallwch eu defnyddio i
wirio eich swyddogaeth.

```python
def word_distance(word1, word2):
    """Computes the number of places where two word differ.

    >>> word_distance("hello", "hxllo")
    1
    >>> word_distance("ample", "apply")
    2
    >>> word_distance("kitten", "mutton")
    3
    """
    return None
```

```python
# Ateb yma
```

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)
    
run_doctests(word_distance)
```

### Ymarfer

Mae "metathesis" yn drawsosodiad llythrennau mewn gair. Mae dau air yn
ffurfio "pâr metathesis" os gallwch drawsnewid un yn y llall drwy gyfnewid
dwy lythyren, fel `converse` a `conserve`. Ysgrifennwch raglen sy'n
darganfod pob un o'r parau metathesis yn y rhestr eiriau.

Awgrym: Mae'n rhaid i eiriau mewn pâr metathesis fod yn anagramau o'i
gilydd.

Cydnabyddiaeth: Ysbrydolwyd yr ymarfer hwn gan enghraifft yn <http://puzzlers.org>.

```python
# Ateb yma
```

### Ymarfer

Mae hwn yn ymarfer bonws nad yw yn y llyfr. Mae'n fwy heriol na'r
ymarferion eraill yn y bennod hon, felly efallai yr hoffech ofyn i
gynorthwyydd rhithwir am help, neu ddychwelyd ato ar ôl i chi ddarllen
ychydig mwy o benodau.

Dyma Bos Car Talk arall (<http://www.cartalk.com/content/puzzlers>):

> Beth yw'r gair Saesneg hiraf, sy'n parhau i fod yn air Saesneg dilys, wrth
> i chi dynnu ei lythrennau un ar y tro?
>
> Nawr, gellir tynnu llythrennau o'r naill ben neu'r llall, neu o'r canol,
> ond ni allwch ad-drefnu unrhyw un o'r llythrennau. Bob tro y gollyngwch
> lythyren, rydych yn dod i ben gyda gair Saesneg arall. Os gwnewch hynny,
> byddwch yn y pen draw yn dod i ben gydag un llythyren a bydd honno hefyd
> yn air Saesneg — un sydd i'w ganfod yn y geiriadur. Rwyf am wybod beth
> yw'r gair hiraf a sawl llythyren sydd ganddo?
>
> Rwy'n mynd i roi enghraifft fach wylaidd i chi: Sprite. Iawn? Rydych yn
> dechrau gyda sprite, rydych yn tynnu llythyren i ffwrdd, un o fewn y gair,
> tynnu'r r i ffwrdd, ac mae gennym spite, yna rydym yn tynnu'r e o'r
> diwedd, mae gennym spit, rydym yn tynnu'r s i ffwrdd, mae gennym pit, it,
> ac I.

Ysgrifennwch raglen i ddarganfod pob gair y gellir ei leihau fel hyn, ac
yna darganfod yr hiraf.

Mae'r ymarfer hwn ychydig yn fwy heriol na'r rhan fwyaf, felly dyma rai
awgrymiadau:

1. Efallai yr hoffech ysgrifennu swyddogaeth sy'n cymryd gair ac yn cyfrifo
   rhestr o'r holl eiriau y gellir eu ffurfio drwy dynnu un llythyren.
   Dyma "blant" y gair.

2. Yn ddychweliadol, mae gair yn ostyngadwy os yw unrhyw un o'i blant yn
   ostyngadwy. Fel achos sylfaenol, gallwch ystyried y llinyn gwag yn
   ostyngadwy.

3. Nid yw'r rhestr eiriau rydym wedi bod yn ei defnyddio'n cynnwys geiriau
   un llythyren. Felly efallai y bydd yn rhaid i chi ychwanegu "I" ac "a".

4. I wella perfformiad eich rhaglen, efallai yr hoffech wneud nodiadau o'r
   geiriau y gwyddys eu bod yn ostyngadwy.

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```

```python
# Ateb yma
```


<a id="pennod-12"></a>

# 12. Dadansoddi a Chynhyrchu Testun

Erbyn hyn rydym wedi ymdrin â phrif strwythurau data Python — rhestri,
geiriaduron, a thŵpls — a rhai algorithmau sy'n eu defnyddio. Yn y bennod
hon, byddwn yn eu defnyddio i archwilio dadansoddi testun a chynhyrchu
Markov:

* Mae dadansoddi testun yn ffordd o ddisgrifio'r cysylltiadau ystadegol
  rhwng y geiriau mewn dogfen, fel y tebygolrwydd y bydd un gair yn cael ei
  ddilyn gan un arall, a

* Mae cynhyrchu Markov yn ffordd o gynhyrchu testun newydd gyda geiriau ac
  ymadroddion tebyg i'r testun gwreiddiol.

Mae'r algorithmau hyn yn debyg i rannau o Fodel Iaith Fawr (LLM), sef prif
gydran sgwrsfot.

Byddwn yn dechrau drwy gyfrif nifer y troeon y mae pob gair yn ymddangos
mewn llyfr. Yna byddwn yn edrych ar barau o eiriau, a gwneud rhestr o'r
geiriau a all ddilyn pob gair. Byddwn yn gwneud fersiwn syml o gynhyrchydd
Markov, ac fel ymarfer, cewch gyfle i wneud fersiwn fwy cyffredinol.

## Geiriau Unigryw

Fel cam cyntaf tuag at ddadansoddi testun, gadewch i ni ddarllen llyfr —
*The Strange Case Of Dr. Jekyll And Mr. Hyde* gan Robert Louis Stevenson —
a chyfrif nifer y geiriau unigryw. Mae cyfarwyddiadau ar gyfer lawrlwytho'r
llyfr yn llyfr nodiadau'r bennod hon.

Mae'r gell ganlynol yn lawrlwytho'r llyfr o Project Gutenberg.

```python
download('https://github.com/AllenDowney/ThinkPython/raw/v3/pg43.txt');
```

Mae'r fersiwn sydd ar gael o Project Gutenberg yn cynnwys gwybodaeth am y
llyfr ar y dechrau a gwybodaeth am y drwydded ar y diwedd. Byddwn yn
defnyddio `clean_file` o Bennod 8 i dynnu'r deunydd hwn ac ysgrifennu ffeil
"lân" sy'n cynnwys dim ond testun y llyfr.

```python
def is_special_line(line):
    return line.strip().startswith('*** ')
```

```python
def clean_file(input_file, output_file):
    reader = open(input_file, encoding='utf-8')
    writer = open(output_file, 'w', encoding='utf-8')

    for line in reader:
        if is_special_line(line):
            break

    for line in reader:
        if is_special_line(line):
            break
        writer.write(line)
        
    reader.close()
    writer.close()
```

```python
filename = 'dr_jekyll.txt'
```

```python
clean_file('pg43.txt', filename)
```

Byddwn yn defnyddio dolen `for` i ddarllen llinellau o'r ffeil a `split` i
rannu'r llinellau'n eiriau. Yna, i gadw golwg ar eiriau unigryw, byddwn yn
storio pob gair fel allwedd mewn geiriadur.

Nid yw'r ddadl allweddair `encoding='utf-8'` yn y llyfr printiedig. Dim ond
ar Windows mae ei hangen.

```python
unique_words = {}
for line in open(filename, encoding='utf-8'):
    seq = line.split()
    for word in seq:
        unique_words[word] = 1

len(unique_words)
```

Hyd y geiriadur yw nifer y geiriau unigryw — tua `6000` yn ôl y ffordd hon
o gyfrif. Ond os archwiliwn nhw, fe welwn nad yw rhai'n eiriau dilys.

Er enghraifft, gadewch i ni edrych ar y geiriau hiraf yn `unique_words`.
Gallwn ddefnyddio `sorted` i drefnu'r geiriau, gan basio'r swyddogaeth `len`
fel dadl allweddair fel bod y geiriau'n cael eu trefnu yn ôl hyd.

```python
sorted(unique_words, key=len)[-5:]
```

Mae'r mynegai sleisio, `[-5:]`, yn dewis `5` elfen olaf y rhestr wedi'i
threfnu, sef y geiriau hiraf.

Mae'r rhestr yn cynnwys rhai geiriau hir dilys, fel "circumscription", a
rhai geiriau â chysylltnod, fel "chocolate-coloured". Ond mewn gwirionedd,
dau air wedi'u gwahanu gan dasen yw rhai o'r "geiriau" hiraf. Ac mae geiriau
eraill yn cynnwys atalnodi fel atalnodau llawn, ebychnodau, a dyfynodau.

Felly, cyn i ni symud ymlaen, gadewch i ni ymdrin â thasennau ac atalnodi
arall.

## Atalnodi

I adnabod y geiriau yn y testun, mae angen i ni ymdrin â dau fater:

* Pan fydd tasen yn ymddangos mewn llinell, dylem ei disodli â bwlch —
  yna pan ddefnyddiwn `split`, bydd y geiriau wedi'u gwahanu.

* Ar ôl rhannu'r geiriau, gallwn ddefnyddio `strip` i dynnu atalnodi.

I ymdrin â'r mater cyntaf, gallwn ddefnyddio'r swyddogaeth ganlynol, sy'n
cymryd llinyn, yn disodli tasennau â bylchau, yn rhannu'r llinyn, ac yn
dychwelyd y rhestr sy'n deillio o hynny.

```python
def split_line(line):
    return line.replace('—', ' ').split()
```

Sylwch mai dim ond tasennau, nid cysylltnodau, y mae `split_line` yn eu
disodli. Dyma enghraifft.

```python
split_line('coolness—frightened')
```

Nawr, i dynnu atalnodi o ddechrau a diwedd pob gair, gallwn ddefnyddio
`strip`, ond mae angen rhestr o nodau a ystyrir yn atalnodi.

Mae nodau mewn llinynnau Python yn Unicode, sef safon ryngwladol a
ddefnyddir i gynrychioli llythrennau mewn bron pob gwyddor, rhifau,
symbolau, arwyddion atalnodi, a mwy. Mae'r modiwl `unicodedata` yn darparu
swyddogaeth `category` y gallwn ei defnyddio i ddweud pa nodau sy'n
atalnodi. O gael llythyren, mae'n dychwelyd llinyn gyda gwybodaeth am ba
gategori y mae'r llythyren ynddo.

```python
import unicodedata

unicodedata.category('A')
```

Llinyn categori `'A'` yw `'Lu'` — mae'r `'L'` yn golygu ei bod yn llythyren
ac mae'r `'u'` yn golygu ei bod yn briflythyren.

Llinyn categori `'.'` yw `'Po'` — mae'r `'P'` yn golygu ei bod yn atalnodi
ac mae'r `'o'` yn golygu bod ei his-gategori yn "arall".

```python
unicodedata.category('.')
```

Gallwn ddarganfod yr arwyddion atalnodi yn y llyfr drwy wirio am nodau â
chategorïau sy'n dechrau gyda `'P'`. Mae'r ddolen ganlynol yn storio'r
arwyddion atalnodi unigryw mewn geiriadur.

```python
punc_marks = {}
for line in open(filename, encoding='utf-8'):
    for char in line:
        category = unicodedata.category(char)
        if category.startswith('P'):
            punc_marks[char] = 1
```

I wneud rhestr o arwyddion atalnodi, gallwn gydio allweddi'r geiriadur yn
llinyn.

```python
punctuation = ''.join(punc_marks)
print(punctuation)
```

Nawr ein bod yn gwybod pa nodau yn y llyfr sy'n atalnodi, gallwn ysgrifennu
swyddogaeth sy'n cymryd gair, yn tynnu atalnodi o'r dechrau a'r diwedd, ac
yn ei drosi'n llythrennau bach.

```python
def clean_word(word):
    return word.strip(punctuation).lower()
```

Dyma enghraifft.

```python
clean_word('“Behold!”')
```

Am fod `strip` yn tynnu nodau o'r dechrau a'r diwedd, mae'n gadael geiriau
â chysylltnod ar eu pen eu hun.

```python
clean_word('pocket-handkerchief')
```

Nawr dyma ddolen sy'n defnyddio `split_line` a `clean_word` i adnabod y
geiriau unigryw yn y llyfr.

```python
unique_words2 = {}
for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        unique_words2[word] = 1

len(unique_words2)
```

Gyda'r diffiniad caethach hwn o'r hyn yw gair, mae tua 4000 o eiriau
unigryw. A gallwn gadarnhau bod y rhestr o eiriau hiraf wedi'i glanhau.

```python
sorted(unique_words2, key=len)[-5:]
```

Nawr gadewch i ni weld sawl gwaith y defnyddir pob gair.

## Amlder Geiriau

Mae'r ddolen ganlynol yn cyfrifo amlder pob gair unigryw.

```python
word_counter = {}
for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        if word not in word_counter:
            word_counter[word] = 1
        else:
            word_counter[word] += 1
```

Y tro cyntaf i ni weld gair, rydym yn cychwyn ei amlder i `1`. Os gwelwn yr
un gair eto'n ddiweddarach, rydym yn cynyddu ei amlder.

I weld pa eiriau sy'n ymddangos amlaf, gallwn ddefnyddio `items` i gael y
parau allwedd-gwerth o `word_counter`, a'u trefnu yn ôl ail elfen y pâr,
sef yr amlder. Yn gyntaf byddwn yn diffinio swyddogaeth sy'n dewis yr ail
elfen.

```python
def second_element(t):
    return t[1]
```

Nawr gallwn ddefnyddio `sorted` gyda dwy ddadl allweddair:

* Mae `key=second_element` yn golygu y trefnir yr eitemau yn ôl amlder y
  geiriau.

* Mae `reverse=True` yn golygu y trefnir yr eitemau mewn trefn wrthdro,
  gyda'r geiriau mwyaf aml yn gyntaf.

```python
items = sorted(word_counter.items(), key=second_element, reverse=True)
```

Dyma'r pum gair mwyaf aml.

```python
for word, freq in items[:5]:
    print(freq, word, sep='\t')
```

Yn yr adran nesaf, byddwn yn amgáu'r ddolen hon mewn swyddogaeth. A byddwn
yn ei defnyddio i ddangos nodwedd newydd — paramedrau dewisol.

## Paramedrau Dewisol

Rydym wedi defnyddio swyddogaethau cynhenid sy'n cymryd paramedrau
dewisol. Er enghraifft, mae `round` yn cymryd paramedr dewisol o'r enw
`ndigits` sy'n nodi faint o leoedd degol i'w cadw.

```python
round(3.141592653589793, ndigits=3)
```

Ond nid dim ond swyddogaethau cynhenid — gallwn ysgrifennu swyddogaethau â
pharamedrau dewisol, hefyd. Er enghraifft, mae'r swyddogaeth ganlynol yn
cymryd dau baramedr, `word_counter` ac `num`.

```python
def print_most_common(word_counter, num=5):
    items = sorted(word_counter.items(), key=second_element, reverse=True)

    for word, freq in items[:num]:
        print(freq, word, sep='\t')
```

Mae'r ail baramedr yn edrych fel gosodiad neilltuad, ond nid yw — paramedr
dewisol ydyw.

Os galwch y swyddogaeth hon gydag un ddadl, mae `num` yn cael y
**gwerth rhagosodedig**, sef `5`.

```python
print_most_common(word_counter)
```

Os galwch y swyddogaeth hon gyda dwy ddadl, neilltuir yr ail ddadl i `num`
yn lle'r gwerth rhagosodedig.

```python
print_most_common(word_counter, 3)
```

Yn yr achos hwnnw, byddem yn dweud bod y ddadl ddewisol yn **disodli**
y gwerth rhagosodedig.

Os oes gan swyddogaeth baramedrau gofynnol a dewisol, mae'n rhaid i bob un
o'r paramedrau gofynnol ddod yn gyntaf, wedi'u dilyn gan y rhai dewisol.

```python
%%expect SyntaxError

def bad_function(n=5, word_counter):
    return None
```

## Tynnu Geiriaduron

Tybiwch ein bod am sillafwirio llyfr — hynny yw, darganfod rhestr o eiriau
a allai fod wedi'u camsillafu. Un ffordd o wneud hynny yw darganfod geiriau
yn y llyfr nad ydynt yn ymddangos mewn rhestr o eiriau dilys. Mewn penodau
blaenorol, rydym wedi defnyddio rhestr o eiriau a ystyrir yn ddilys mewn
gemau geiriau fel Scrabble. Nawr byddwn yn defnyddio'r rhestr hon i
sillafwirio Robert Louis Stevenson.

Gallwn feddwl am y broblem hon fel tynnu setiau — hynny yw, rydym am
ddarganfod yr holl eiriau o un set (y geiriau yn y llyfr) nad ydynt yn y
llall (y geiriau yn y rhestr).

Mae'r gell ganlynol yn lawrlwytho'r rhestr eiriau.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

Fel rydym wedi'i wneud o'r blaen, gallwn ddarllen cynnwys `words.txt` a'i
rannu'n rhestr o linynnau.

```python
word_list = open('words.txt').read().split()
```

Yna byddwn yn storio'r geiriau fel allweddi mewn geiriadur fel y gallwn
ddefnyddio'r gweithredydd `in` i wirio'n gyflym a yw gair yn ddilys.

```python
valid_words = {}
for word in word_list:
    valid_words[word] = 1
```

Nawr, i adnabod geiriau sy'n ymddangos yn y llyfr ond nid yn y rhestr
eiriau, byddwn yn defnyddio `subtract`, sy'n cymryd dau eiriadur fel
paramedrau ac yn dychwelyd geiriadur newydd sy'n cynnwys yr holl allweddi o'r
naill nad ydynt yn y llall.

```python
def subtract(d1, d2):
    res = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res
```

Dyma sut rydym yn ei defnyddio.

```python
diff = subtract(word_counter, valid_words)
```

I gael sampl o eiriau a allai fod wedi'u camsillafu, gallwn argraffu'r
geiriau mwyaf cyffredin yn `diff`.

```python
print_most_common(diff)
```

Mae'r rhan fwyaf o'r geiriau "camsillafedig" mwyaf cyffredin yn enwau a
rhai geiriau un-llythyren (mae Mr. Utterson yn gyfaill a chyfreithiwr Dr.
Jekyll).

Os dewiswn eiriau sy'n ymddangos unwaith yn unig, maent yn fwy tebygol o
fod yn gamgymeriadau sillafu gwirioneddol. Gallwn wneud hynny drwy ddolennu
drwy'r eitemau a gwneud rhestr o eiriau ag amlder `1`.

```python
singletons = []
for word, freq in diff.items():
    if freq == 1:
        singletons.append(word)
```

Dyma'r ychydig elfennau olaf o'r rhestr.

```python
singletons[-5:]
```

Mae'r rhan fwyaf ohonynt yn eiriau dilys nad ydynt yn y rhestr eiriau. Ond
mae'n ymddangos bod `'reindue'` yn gamsillafiad o `'reinduce'`, felly o
leiaf fe wnaethom ddarganfod un gwall go iawn.

## Rhifau Ar Hap

Fel cam tuag at gynhyrchu testun Markov, nesaf byddwn yn dewis dilyniant ar
hap o eiriau o `word_counter`. Ond yn gyntaf gadewch i ni siarad am
hapgrwydd.

O gael yr un mewnbynnau, mae'r rhan fwyaf o raglenni cyfrifiadurol yn
**penderfyniadol**, sy'n golygu eu bod yn cynhyrchu'r un allbynnau
bob tro. Mae penderfynoliaeth fel arfer yn beth da, gan ein bod yn disgwyl
i'r un cyfrifiad roi'r un canlyniad. Ar gyfer rhai cymwysiadau, serch
hynny, rydym am i'r cyfrifiadur fod yn anrhagweladwy. Mae gemau'n un
enghraifft, ond mae mwy.

Mae gwneud rhaglen yn wirioneddol an-benderfyniadol yn anodd, ond mae
ffyrdd o'i ffugio. Un ohonynt yw defnyddio algorithmau sy'n cynhyrchu
rhifau **ffug-hap**. Nid yw rhifau ffug-hap yn wirioneddol ar hap am
eu bod yn cael eu cynhyrchu gan gyfrifiant penderfyniadol, ond wrth edrych
ar y rhifau'n unig mae bron yn amhosibl gwahaniaethu rhyngddynt a rhifau ar
hap.

Mae'r modiwl `random` yn darparu swyddogaethau sy'n cynhyrchu rhifau
ffug-hap — y byddaf yn eu galw'n syml "ar hap" o hyn ymlaen. Gallwn ei
fewnforio fel hyn.

```python
import random
```

```python
# this cell initializes the random number generator so it 
# generates the same sequence each time the notebook runs.

random.seed(4)
```

Mae'r modiwl `random` yn darparu swyddogaeth o'r enw `choice` sy'n dewis
elfen o restr ar hap, gyda phob elfen â'r un tebygolrwydd o gael ei dewis.

```python
t = [1, 2, 3]
random.choice(t)
```

Os galwch y swyddogaeth eto, efallai y cewch yr un elfen eto, neu un
wahanol.

```python
random.choice(t)
```

Yn y pen draw, rydym yn disgwyl cael pob elfen tua'r un nifer o weithiau.

Os defnyddiwch `choice` gyda geiriadur, cewch `KeyError`.

```python
%%expect KeyError

random.choice(word_counter)
```

I ddewis allwedd ar hap, mae'n rhaid i chi roi'r allweddi mewn rhestr ac
yna galw `choice`.

```python
words = list(word_counter)
random.choice(words)
```

Os cynhyrchwn ddilyniant ar hap o eiriau, nid yw'n gwneud fawr o synnwyr.

```python
for i in range(6):
    word = random.choice(words)
    print(word, end=' ')
```

Rhan o'r broblem yw nad ydym yn ystyried bod rhai geiriau'n fwy cyffredin
nag eraill. Bydd y canlyniadau'n well os dewiswn eiriau â gwahanol
"bwysau", fel bod rhai'n cael eu dewis yn amlach nag eraill.

Os defnyddiwn y gwerthoedd o `word_counter` fel pwysau, dewisir pob gair â
thebygolrwydd sy'n dibynnu ar ei amlder.

```python
weights = word_counter.values()
```

Mae'r modiwl `random` yn darparu swyddogaeth arall o'r enw `choices` sy'n
cymryd pwysau fel dadl ddewisol.

```python
random.choices(words, weights=weights)
```

Ac mae'n cymryd dadl ddewisol arall, `k`, sy'n nodi nifer y geiriau i'w
dewis.

```python
random_words = random.choices(words, weights=weights, k=6)
random_words
```

Rhestr o linynnau yw'r canlyniad y gallwn eu cydio'n rhywbeth sy'n edrych
yn fwy fel brawddeg.

```python
' '.join(random_words)
```

Os dewiswch eiriau o'r llyfr ar hap, cewch synnwyr o'r eirfa, ond mae
cyfres o eiriau ar hap yn anaml yn gwneud synnwyr am nad oes perthynas rhwng
geiriau olynol. Er enghraifft, mewn brawddeg go iawn rydych yn disgwyl i
fannod fel "the" gael ei dilyn gan ansoddair neu enw, ac yn ôl pob tebyg nid
berf na adferf. Felly'r cam nesaf yw edrych ar y perthnasoedd hyn rhwng
geiriau.

## Deuair

Yn lle edrych ar un gair ar y tro, nawr byddwn yn edrych ar ddilyniannau o
ddau air, a elwir yn **deuair**. Gelwir dilyniant o dri gair yn
**triair**, a gelwir dilyniant â nifer amhenodol o eiriau yn
**n-air**.

Gadewch i ni ysgrifennu rhaglen sy'n darganfod yr holl ddeuair yn y llyfr a
nifer y troeon y mae pob un yn ymddangos. I storio'r canlyniadau, byddwn
yn defnyddio geiriadur lle

* Tŵpls o linynnau sy'n cynrychioli deuair yw'r allweddi, a

* Cyfanrifau sy'n cynrychioli amlderau yw'r gwerthoedd.

Gadewch i ni ei alw'n `bigram_counter`.

```python
bigram_counter = {}
```

Mae'r swyddogaeth ganlynol yn cymryd rhestr o ddau linyn fel paramedr. Yn
gyntaf mae'n gwneud tŵpl o'r ddau linyn, y gellir ei ddefnyddio fel allwedd
mewn geiriadur. Yna mae'n ychwanegu'r allwedd at `bigram_counter`, os nad
yw'n bodoli, neu'n cynyddu'r amlder os yw.

```python
def count_bigram(bigram):
    key = tuple(bigram)
    if key not in bigram_counter:
        bigram_counter[key] = 1
    else:
        bigram_counter[key] += 1
```

Wrth i ni fynd drwy'r llyfr, mae'n rhaid i ni gadw golwg ar bob pâr o
eiriau olynol. Felly os gwelwn y dilyniant "man is not truly one", byddem
yn ychwanegu'r deuair "man is", "is not", "not truly", ac yn y blaen.

I gadw golwg ar y deuair hyn, byddwn yn defnyddio rhestr o'r enw `window`,
am ei bod fel ffenestr sy'n llithro dros dudalennau'r llyfr, gan ddangos
dim ond dau air ar y tro. I ddechrau, mae `window` yn wag.

```python
window = []
```

Byddwn yn defnyddio'r swyddogaeth ganlynol i brosesu'r geiriau un ar y
tro.

```python
def process_word(word):
    window.append(word)
    
    if len(window) == 2:
        count_bigram(window)
        window.pop(0)
```

Y tro cyntaf y gelwir y swyddogaeth hon, mae'n ychwanegu'r gair penodol at
`window`. Gan mai dim ond un gair sydd yn y ffenestr, nid oes gennym
ddeuair eto, felly mae'r swyddogaeth yn dod i ben.

Yr ail dro y'i gelwir — a phob tro wedi hynny — mae'n ychwanegu ail air at
`window`. Gan fod dau air yn y ffenestr, mae'n galw `count_bigram` i gadw
golwg ar sawl gwaith y mae pob deuair yn ymddangos. Yna mae'n defnyddio
`pop` i dynnu'r gair cyntaf o'r ffenestr.

Mae'r rhaglen ganlynol yn dolennu drwy'r geiriau yn y llyfr ac yn eu
prosesu un ar y tro.

```python
for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        process_word(word)
```

Geiriadur sy'n mapio o bob deuair i nifer y troeon y mae'n ymddangos yw'r
canlyniad. Gallwn ddefnyddio `print_most_common` i weld y deuair mwyaf
cyffredin.

```python
print_most_common(bigram_counter)
```

Wrth edrych ar y canlyniadau hyn, gallwn gael synnwyr o ba barau o eiriau
sy'n fwyaf tebygol o ymddangos gyda'i gilydd. Gallwn hefyd ddefnyddio'r
canlyniadau i gynhyrchu testun ar hap, fel hyn.

```python
random.seed(0)
```

```python
bigrams = list(bigram_counter)
weights = bigram_counter.values()
random_bigrams = random.choices(bigrams, weights=weights, k=6)
```

Rhestr o'r deuair sy'n ymddangos yn y llyfrau yw `bigrams`. Rhestr o'u
hamlderau yw `weights`, felly mae `random_bigrams` yn sampl lle mae'r
tebygolrwydd y dewisir deuair yn gymesur â'i amlder.

Dyma'r canlyniadau.

```python
for pair in random_bigrams:
    print(' '.join(pair), end=' ')
```

Mae'r ffordd hon o gynhyrchu testun yn well na dewis geiriau ar hap, ond
nid yw'n gwneud llawer o synnwyr o hyd.

## Dadansoddiad Markov

Gallwn wneud yn well gyda dadansoddiad testun cadwyn Markov, sy'n cyfrifo,
ar gyfer pob gair mewn testun, y rhestr o eiriau sy'n dod nesaf. Fel
enghraifft, byddwn yn dadansoddi'r geiriau hyn o gân Monty Python *Eric,
the Half a Bee*:

```python
song = """
Half a bee, philosophically,
Must, ipso facto, half not be.
But half the bee has got to be
Vis a vis, its entity. D'you see?
"""
```

I storio'r canlyniadau, byddwn yn defnyddio geiriadur sy'n mapio o bob gair
i'r rhestr o eiriau sy'n ei ddilyn.

```python
successor_map = {}
```

Fel enghraifft, gadewch i ni ddechrau gyda dau air cyntaf y gân.

```python
first = 'half'
second = 'a'
```

Os nad yw'r gair cyntaf yn `successor_map`, mae'n rhaid i ni ychwanegu
eitem newydd sy'n mapio o'r gair cyntaf i restr sy'n cynnwys yr ail air.

```python
successor_map[first] = [second]
successor_map
```

Os yw'r gair cyntaf eisoes yn y geiriadur, gallwn chwilio amdano i gael y
rhestr o olynwyr rydym wedi'u gweld hyd yn hyn, ac ychwanegu'r un newydd.

```python
first = 'half'
second = 'not'

successor_map[first].append(second)
successor_map
```

Mae'r swyddogaeth ganlynol yn amgáu'r camau hyn.

```python
def add_bigram(bigram):
    first, second = bigram
    
    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)
```

Os yw'r un deuair yn ymddangos fwy nag unwaith, ychwanegir yr ail air at y
rhestr fwy nag unwaith. Fel hyn, mae `successor_map` yn cadw golwg ar sawl
gwaith y mae pob olynydd yn ymddangos.

Fel y gwnaethom yn yr adran flaenorol, byddwn yn defnyddio rhestr o'r enw
`window` i storio parau o eiriau olynol. A byddwn yn defnyddio'r
swyddogaeth ganlynol i brosesu'r geiriau un ar y tro.

```python
def process_word_bigram(word):
    window.append(word)
    
    if len(window) == 2:
        add_bigram(window)
        window.pop(0)
```

Dyma sut rydym yn ei defnyddio i brosesu geiriau'r gân.

```python
successor_map = {}
window = []

for word in song.split():
    word = clean_word(word)
    process_word_bigram(word)
```

A dyma'r canlyniadau.

```python
successor_map
```

Gall y gair `'half'` gael ei ddilyn gan `'a'`, `'not'`, neu `'the'`. Gall y
gair `'a'` gael ei ddilyn gan `'bee'` neu `'vis'`. Mae'r rhan fwyaf o'r
geiriau eraill yn ymddangos unwaith yn unig, felly dim ond un gair sy'n eu
dilyn.

Nawr gadewch i ni ddadansoddi'r llyfr.

```python
successor_map = {}
window = []

for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        process_word_bigram(word)
```

Gallwn chwilio am unrhyw air a darganfod y geiriau a all ei ddilyn.

```python
# I used this cell to find a predecessor with a good number of possible successors
# and at least one repeated word.

def has_duplicates(t):
    return len(set(t)) < len(t)

for key, value in successor_map.items():
    if len(value) == 7 and has_duplicates(value):
        print(key, value)
```

```python
successor_map['going']
```

Yn y rhestr hon o olynwyr, sylwch fod y gair `'to'` yn ymddangos deirgwaith
— dim ond unwaith y mae'r olynwyr eraill yn ymddangos.

## Cynhyrchu Testun

Gallwn ddefnyddio canlyniadau'r adran flaenorol i gynhyrchu testun newydd
gyda'r un cysylltiadau rhwng geiriau olynol ag yn y gwreiddiol. Dyma sut
mae'n gweithio:

* Gan ddechrau gydag unrhyw air sy'n ymddangos yn y testun, rydym yn
  chwilio am ei olynwyr posibl ac yn dewis un ar hap.

* Yna, gan ddefnyddio'r gair a ddewiswyd, rydym yn chwilio am ei olynwyr
  posibl, ac yn dewis un ar hap.

Gallwn ailadrodd y broses hon i gynhyrchu cymaint o eiriau ag y dymunwn.
Fel enghraifft, gadewch i ni ddechrau gyda'r gair `'although'`. Dyma'r
geiriau a all ei ddilyn.

```python
word = 'although'
successors = successor_map[word]
successors
```

```python
# this cell initializes the random number generator so it 
# starts at the same point in the sequence each time this
# notebook runs.

random.seed(2)
```

Gallwn ddefnyddio `choice` i ddewis o'r rhestr â'r un tebygolrwydd.

```python
word = random.choice(successors)
word
```

Os yw'r un gair yn ymddangos fwy nag unwaith yn y rhestr, mae'n fwy
tebygol o gael ei ddewis.

Gan ailadrodd y camau hyn, gallwn ddefnyddio'r ddolen ganlynol i
gynhyrchu cyfres hirach.

```python
for i in range(10):
    successors = successor_map[word]
    word = random.choice(successors)
    print(word, end=' ')
```

Mae'r canlyniad yn swnio'n debycach i frawddeg go iawn, ond nid yw'n
gwneud llawer o synnwyr o hyd.

Gallwn wneud yn well gan ddefnyddio mwy nag un gair fel allwedd yn
`successor_map`. Er enghraifft, gallwn wneud geiriadur sy'n mapio o bob
deuair — neu driair — i'r rhestr o eiriau sy'n dod nesaf. Fel ymarfer, cewch
gyfle i weithredu'r dadansoddiad hwn a gweld sut mae'r canlyniadau'n edrych.

## Dadnamu

Erbyn hyn rydym yn ysgrifennu rhaglenni mwy sylweddol, ac efallai y gwelwch
eich hun yn treulio mwy o amser yn dadnamu. Os ydych yn sownd ar nam anodd,
dyma ychydig o bethau i roi cynnig arnynt:

* Darllen: Archwiliwch eich cod, ei ddarllen yn ôl i chi'ch hun, a gwiriwch
  ei fod yn dweud yr hyn roeddech yn bwriadu ei ddweud.

* Rhedeg: Arbrofwch drwy wneud newidiadau a rhedeg gwahanol fersiynau. Yn
  aml, os dangoswch y peth iawn yn y lle iawn yn y rhaglen, mae'r broblem
  yn dod yn amlwg, ond weithiau mae'n rhaid i chi adeiladu sgaffaldiau.

* Myfyrio: Cymerwch amser i feddwl! Pa fath o wall ydyw: cystrawen,
  rhedeg, neu semantig? Pa wybodaeth y gallwch ei chael o'r negeseuon gwall, neu o allbwn y rhaglen? Pa fath o wall a allai achosi'r broblem
  rydych yn ei gweld? Beth wnaethoch chi newid ddiwethaf, cyn i'r broblem
  ymddangos?

* Dadnamu Hwyaden Rwber: Os eglurwch y broblem i rywun arall, weithiau
  byddwch yn darganfod yr ateb cyn i chi orffen gofyn y cwestiwn. Yn aml
  nid oes angen y person arall arnoch; gallech jest siarad â hwyaden
  rwber. A dyna darddiad y strategaeth adnabyddus a elwir yn
  **dadnamu hwyaden rwber**. Nid wyf yn dyfeisio hyn — gweler
  <https://en.wikipedia.org/wiki/Rubber_duck_debugging>.

* Encilio: Ar ryw adeg, y peth gorau i'w wneud yw bacio i fyny — dadwneud
  newidiadau diweddar — nes i chi gyrraedd rhaglen sy'n gweithio. Yna
  gallwch ddechrau ailadeiladu.

* Gorffwys: Os rhowch seibiant i'ch ymennydd, weithiau bydd yn darganfod y
  broblem i chi.

Mae rhaglenwyr newydd weithiau'n mynd yn sownd ar un o'r gweithgareddau
hyn ac yn anghofio'r lleill. Mae gan bob gweithgaredd ei fodd methu ei hun.

Er enghraifft, mae darllen eich cod yn gweithio os mai gwall teipograffyddol
yw'r broblem, ond nid os mai camddealltwriaeth gysyniadol ydyw. Os nad
ydych yn deall beth mae eich rhaglen yn ei wneud, gallwch ei darllen 100
gwaith a byth weld y gwall, am fod y gwall yn eich pen.

Gall rhedeg arbrofion weithio, yn enwedig os rhedwch brofion bach, syml.
Ond os rhedwch arbrofion heb feddwl na darllen eich cod, gall gymryd amser
hir i ddarganfod beth sy'n digwydd.

Mae'n rhaid i chi gymryd amser i feddwl. Mae dadnamu fel gwyddoniaeth
arbrofol. Dylai fod gennych o leiaf un ddamcaniaeth am beth yw'r broblem.
Os oes dau bosibilrwydd neu fwy, ceisiwch feddwl am brawf a fyddai'n
dileu un ohonynt.

Ond bydd hyd yn oed y technegau dadnamu gorau'n methu os oes gormod o
wallau, neu os yw'r cod rydych yn ceisio'i drwsio'n rhy fawr ac yn rhy
gymhleth. Weithiau'r dewis gorau yw encilio, gan symleiddio'r rhaglen nes i
chi ddychwelyd at rywbeth sy'n gweithio.

Mae rhaglenwyr newydd yn aml yn amharod i encilio am na allant ddioddef
dileu llinell o god (hyd yn oed os yw'n anghywir). Os yw'n gwneud i chi
deimlo'n well, copïwch eich rhaglen i ffeil arall cyn i chi ddechrau ei
thynnu i lawr. Yna gallwch gopïo'r darnau yn ôl un ar y tro.

Mae darganfod nam anodd yn gofyn am ddarllen, rhedeg, myfyrio, encilio, ac
weithiau orffwys. Os ewch yn sownd ar un o'r gweithgareddau hyn, rhowch
gynnig ar y lleill.

## Rhestr Termau'r Bennod

**gwerth rhagosodedig:**
Y gwerth a neilltuir i baramedr os na ddarperir dadl.

**disodli:**
Disodli gwerth rhagosodedig â dadl.

**penderfyniadol:**
Mae rhaglen benderfyniadol yn gwneud yr un peth bob tro y mae'n rhedeg, o
gael yr un mewnbynnau.

**ffug-hap:**
Mae dilyniant ffug-hap o rifau'n ymddangos yn ar hap, ond fe'i cynhyrchir
gan raglen benderfyniadol.

**deuair:**
Dilyniant o ddwy elfen, geiriau yn aml.

**triair:**
Dilyniant o dair elfen.

**n-air:**
Dilyniant o nifer amhenodol o elfennau.

**dadnamu hwyaden rwber:**
Ffordd o ddadnamu drwy esbonio problem yn uchel i wrthrych difywyd.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Yn `add_bigram`, mae'r gosodiad `if` yn creu rhestr newydd neu'n ychwanegu
elfen at restr bresennol, yn dibynnu a yw'r allwedd eisoes yn y geiriadur.

```python
def add_bigram(bigram):
    first, second = bigram
    
    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)
```

Mae geiriaduron yn darparu dull o'r enw `setdefault` y gallwn ei ddefnyddio
i wneud yr un peth yn fwy cryno. Gofynnwch i gynorthwyydd rhithwir sut mae'n
gweithio, neu gopïwch `add_bigram` i gynorthwyydd rhithwir a gofyn "Allwch
chi ailysgrifennu hyn gan ddefnyddio `setdefault`?"

Yn y bennod hon fe wnaethom weithredu dadansoddi a chynhyrchu testun cadwyn
Markov. Os ydych yn chwilfrydig, gallwch ofyn i gynorthwyydd rhithwir am
ragor o wybodaeth ar y pwnc. Un o'r pethau y gallech eu dysgu yw bod
cynorthwywyr rhithwir yn defnyddio algorithmau sy'n debyg mewn sawl ffordd
— ond hefyd yn wahanol mewn ffyrdd pwysig. Gofynnwch i gynorthwyydd, "Beth
yw'r gwahaniaethau rhwng modelau iaith fawr fel GPT a dadansoddi testun
cadwyn Markov?"

### Ymarfer

Ysgrifennwch swyddogaeth sy'n cyfrif nifer y troeon y mae pob triair
(dilyniant o dri gair) yn ymddangos. Os profwch eich swyddogaeth gyda
thestun *Dr. Jekyll and Mr. Hyde*, dylech ddarganfod mai'r triair mwyaf
cyffredin yw "said the lawyer".

Awgrym: Ysgrifennwch swyddogaeth o'r enw `count_trigram` sy'n debyg i
`count_bigram`. Yna ysgrifennwch swyddogaeth o'r enw `process_word_trigram`
sy'n debyg i `process_word_bigram`.

```python
# Ateb yma
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r ddolen ganlynol i ddarllen y llyfr a phrosesu'r
geiriau.

```python
trigram_counter = {}
window = []

for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        process_word_trigram(word)
```

Yna defnyddiwch `print_most_common` i ddarganfod y triair mwyaf cyffredin
yn y llyfr.

```python
print_most_common(trigram_counter)
```

### Ymarfer

Nawr gadewch i ni weithredu dadansoddiad testun cadwyn Markov gyda mapio o
bob deuair i restr o olynwyr posibl.

Gan ddechrau gyda `add_bigram`, ysgrifennwch swyddogaeth o'r enw
`add_trigram` sy'n cymryd rhestr o dri gair ac yn ychwanegu neu'n
diweddaru eitem yn `successor_map`, gan ddefnyddio'r ddau air cyntaf fel
allwedd a'r trydydd gair fel olynydd posibl.

```python
# Ateb yma
```

Dyma fersiwn o `process_word_trigram` sy'n galw `add_trigram`.

```python
def process_word_trigram(word):
    window.append(word)
    
    if len(window) == 3:
        add_trigram(window)
        window.pop(0)
```

Gallwch ddefnyddio'r ddolen ganlynol i brofi eich swyddogaeth gyda geiriau
"Eric, the Half a Bee".

```python
successor_map = {}
window = []

for string in song.split():
    word = string.strip(punctuation).lower()
    process_word_trigram(word)
```

Os yw eich swyddogaeth yn gweithio fel y bwriadwyd, dylai'r rhagflaenydd
`('half', 'a')` fapio i restr gydag un elfen sengl, `'bee'`. Mewn
gwirionedd, fel mae'n digwydd, dim ond unwaith y mae pob deuair yn y gân
hon yn ymddangos, felly mae gan bob un o'r gwerthoedd yn `successor_map`
un elfen sengl.

```python
successor_map
```

Gallwch ddefnyddio'r ddolen ganlynol i brofi eich swyddogaeth gyda geiriau'r
llyfr.

```python
successor_map = {}
window = []

for line in open(filename, encoding='utf-8'):
    for word in split_line(line):
        word = clean_word(word)
        process_word_trigram(word)
```

Yn yr ymarfer nesaf, byddwch yn defnyddio'r canlyniadau i gynhyrchu testun
newydd ar hap.

### Ymarfer

Ar gyfer yr ymarfer hwn, byddwn yn tybio mai `successor_map` yw geiriadur
sy'n mapio o bob deuair i'r rhestr o eiriau sy'n ei ddilyn.

```python
# this cell initializes the random number generator so it 
# starts at the same point in the sequence each time this
# notebook runs.

random.seed(3)
```

I gynhyrchu testun ar hap, byddwn yn dechrau drwy ddewis allwedd ar hap o
`successor_map`.

```python
successors = list(successor_map)
bigram = random.choice(successors)
bigram
```

Nawr ysgrifennwch ddolen sy'n cynhyrchu 50 gair arall gan ddilyn y camau
hyn:

1. Yn `successor_map`, chwiliwch am y rhestr o eiriau a all ddilyn
   `bigram`.

2. Dewiswch un ohonynt ar hap a'i argraffu.

3. Ar gyfer yr iteriad nesaf, gwnewch ddeuair newydd sy'n cynnwys ail air
   `bigram` a'r olynydd a ddewiswyd.

Er enghraifft, os dechreuwn gyda'r deuair `('doubted', 'if')` a dewis
`'from'` fel ei olynydd, y deuair nesaf yw `('if', 'from')`.

```python
# Ateb yma
```

Os yw popeth yn gweithio, dylech ddarganfod bod y testun a gynhyrchwyd yn
adnabyddadwy debyg o ran arddull i'r gwreiddiol, a bod rhai ymadroddion yn
gwneud synnwyr, ond gallai'r testun grwydro o un pwnc i'r llall.

Fel ymarfer bonws, addaswch eich datrysiad i'r ddau ymarfer diwethaf i
ddefnyddio triair fel allweddi yn `successor_map`, a gweld pa effaith sydd
ganddo ar y canlyniadau.


<a id="pennod-13"></a>

# 13. Ffeiliau a Chronfeydd Data

Mae'r rhan fwyaf o'r rhaglenni rydym wedi'u gweld hyd yn hyn yn
**darfodedig** yn yr ystyr eu bod yn rhedeg am gyfnod byr ac yn
cynhyrchu allbwn, ond pan ddônt i ben, mae eu data'n diflannu. Bob tro y
rhedwch raglen ddarfodedig, mae'n dechrau gyda llechen lân.

Mae rhaglenni eraill yn **parhaus**: maent yn rhedeg am amser hir
(neu drwy'r amser); maent yn cadw o leiaf rhywfaint o'u data mewn storfa
hirdymor; ac os ydynt yn cau i lawr ac yn ailddechrau, maent yn codi lle
gadawsant.

Ffordd syml i raglenni gynnal eu data yw drwy ddarllen ac ysgrifennu
ffeiliau testun. Dewis amgen mwy amryddawn yw storio data mewn cronfa
ddata. Mae cronfeydd data'n ffeiliau arbenigol y gellir eu darllen a'u
hysgrifennu'n fwy effeithlon na ffeiliau testun, ac maent yn darparu
galluoedd ychwanegol.

Yn y bennod hon, byddwn yn ysgrifennu rhaglenni sy'n darllen ac yn
ysgrifennu ffeiliau testun a chronfeydd data, ac fel ymarfer byddwch yn
ysgrifennu rhaglen sy'n chwilio casgliad o luniau am ddyblygiadau. Ond cyn y
gallwch weithio gyda ffeil, mae'n rhaid i chi ei darganfod, felly byddwn yn
dechrau gydag enwau ffeiliau, llwybrau, a chyfeiriaduron.

## Enwau Ffeiliau a Llwybrau

Mae ffeiliau wedi'u trefnu'n **cyfeiriadur**ion, a elwir hefyd yn
"ffolderi". Mae gan bob rhaglen sy'n rhedeg **cyfeiriadur gwaith cyfredol**,
sef y cyfeiriadur rhagosodedig ar gyfer y rhan fwyaf o weithrediadau. Er
enghraifft, pan agorwch ffeil, mae Python yn chwilio amdani yn y cyfeiriadur
gwaith cyfredol.

Mae'r modiwl `os` yn darparu swyddogaethau ar gyfer gweithio gyda ffeiliau a
chyfeiriaduron ("os" yw talfyriad "operating system"). Mae'n darparu
swyddogaeth o'r enw `getcwd` sy'n cael enw'r cyfeiriadur gwaith cyfredol.

```python
# this cell replaces `os.cwd` with a function that returns a fake path

import os

def getcwd():
    return "/home/dinsdale"

os.getcwd = getcwd
```

```python
import os

os.getcwd()
```

Cyfeiriadur cartref defnyddiwr o'r enw `dinsdale` yw'r canlyniad yn yr
enghraifft hon. Gelwir llinyn fel `'/home/dinsdale'` sy'n adnabod ffeil neu
gyfeiriadur yn **llwybr**.

Ystyrir enw ffeil syml fel `'memo.txt'` hefyd yn llwybr, ond mae'n
**llwybr cymharol** am ei fod yn nodi enw ffeil yn gymharol i'r
cyfeiriadur cyfredol. Yn yr enghraifft hon, y cyfeiriadur cyfredol yw
`/home/dinsdale`, felly mae `'memo.txt'` yn gyfystyr â'r llwybr cyflawn
`/home/dinsdale/memo.txt`.

Nid yw llwybr sy'n dechrau gyda `/` yn dibynnu ar y cyfeiriadur cyfredol —
gelwir ef yn **llwybr absoliwt**. I ddarganfod y llwybr absoliwt at
ffeil, gallwch ddefnyddio `abspath`.

```python
os.path.abspath('memo.txt')
```

Mae'r modiwl `os` yn darparu swyddogaethau eraill ar gyfer gweithio gydag
enwau ffeiliau a llwybrau. Mae `listdir` yn dychwelyd rhestr o gynnwys y
cyfeiriadur penodol, gan gynnwys ffeiliau a chyfeiriaduron eraill. Dyma
enghraifft sy'n rhestru cynnwys cyfeiriadur o'r enw `photos`.

```python
os.listdir('photos')
```

Mae'r cyfeiriadur hwn yn cynnwys ffeil destun o'r enw `notes.txt` a thri
chyfeiriadur. Mae'r cyfeiriaduron yn cynnwys ffeiliau delwedd ar ffurf
JPEG.

```python
os.listdir('photos/jan-2023')
```

I wirio a yw ffeil neu gyfeiriadur yn bodoli, gallwn ddefnyddio
`os.path.exists`.

```python
os.path.exists('photos')
```

```python
os.path.exists('photos/apr-2023')
```

I wirio a yw llwybr yn cyfeirio at ffeil neu gyfeiriadur, gallwn ddefnyddio
`isdir`, sy'n dychwelyd `True` os yw llwybr yn cyfeirio at gyfeiriadur.

```python
os.path.isdir('photos')
```

Ac `isfile` sy'n dychwelyd `True` os yw llwybr yn cyfeirio at ffeil.

```python
os.path.isfile('photos/notes.txt')
```

Un her wrth weithio gyda llwybrau yw eu bod yn edrych yn wahanol ar
wahanol systemau gweithredu. Ar macOS a systemau UNIX fel Linux, gwahenir
enwau cyfeiriaduron a ffeiliau mewn llwybr gan flaenslaes, `/`. Mae Windows
yn defnyddio ôl-slaes, `\`. Felly, os rhedwch yr enghreifftiau hyn ar
Windows, fe welwch ôl-slaesys yn y llwybrau, a bydd yn rhaid i chi ddisodli'r
blaenslaesys yn yr enghreifftiau.

Neu, i ysgrifennu cod sy'n gweithio ar y ddwy system, gallwch ddefnyddio
`os.path.join`, sy'n cydio enwau cyfeiriadur a ffeil mewn llwybr gan
ddefnyddio blaenslaes neu ôl-slaes, yn dibynnu ar ba system weithredu rydych
yn ei defnyddio.

```python
os.path.join('photos', 'jan-2023', 'photo1.jpg')
```

Yn ddiweddarach yn y bennod hon byddwn yn defnyddio'r swyddogaethau hyn i
chwilio set o gyfeiriaduron a darganfod yr holl ffeiliau delwedd.

## Llinynnau-f

Un ffordd i raglenni storio data yw ei ysgrifennu i ffeil destun. Er
enghraifft, tybiwch eich bod yn wyliwr camelod, a'ch bod am gofnodi nifer y
camelod rydych wedi'u gweld yn ystod cyfnod o arsylwi. A thybiwch, mewn
blwyddyn a hanner, eich bod wedi gweld `23` camel. Gallai'r data yn eich
llyfr gwylio camelod edrych fel hyn.

```python
num_years = 1.5
num_camels = 23
```

I ysgrifennu'r data hwn i ffeil, gallwch ddefnyddio'r dull `write`, a
welsom ym Mhennod 8. Mae'n rhaid i ddadl `write` fod yn llinyn, felly os
ydym am roi gwerthoedd eraill mewn ffeil, mae'n rhaid i ni eu trosi'n
llinynnau. Y ffordd hawsaf o wneud hynny yw gyda'r swyddogaeth gynhenid
`str`.

Dyma sut mae'n edrych:

```python
writer = open('camel-spotting-book.txt', 'w')
writer.write(str(num_years))
writer.write(str(num_camels))
writer.close()
```

Mae hynny'n gweithio, ond nid yw `write` yn ychwanegu bwlch na llinell newydd oni bai eich bod yn ei gynnwys yn benodol. Os darllenwn y ffeil yn
ôl, gwelwn fod y ddau rif wedi'u rhedeg at ei gilydd.

```python
open('camel-spotting-book.txt').read()
```

Ar y lleiaf, dylem ychwanegu bwlch gwyn rhwng y rhifau. A tra byddwn wrthi,
gadewch i ni ychwanegu peth testun esboniadol.

I ysgrifennu cyfuniad o linynnau a gwerthoedd eraill, gallwn ddefnyddio
**llinyn-f**, sef llinyn sydd â'r llythyren `f` cyn y dyfynnod
agoriadol, ac sy'n cynnwys un mynegiad Python neu fwy mewn cromfachau cyrliog. Mae'r llinyn-f canlynol yn cynnwys un mynegiad, sef enw newidyn.

```python
f'I have spotted {num_camels} camels'
```

Llinyn lle mae'r mynegiad wedi'i werthuso a'i ddisodli â'r canlyniad yw'r
canlyniad. Gall fod mwy nag un mynegiad.

```python
f'In {num_years} years I have spotted {num_camels} camels'
```

A gall y mynegiadau gynnwys gweithredyddion a galwadau swyddogaeth.

```python
line = f'In {round(num_years * 12)} months I have spotted {num_camels} camels'
line
```

Felly gallem ysgrifennu'r data i ffeil destun fel hyn.

```python
writer = open('camel-spotting-book.txt', 'w')
writer.write(f'Years of observation: {num_years}\n')
writer.write(f'Camels spotted: {num_camels}\n')
writer.close()
```

Mae'r ddau linyn-f yn gorffen gyda'r dilyniant `\n`, sy'n ychwanegu nod
llinell newydd.

Gallwn ddarllen y ffeil yn ôl fel hyn:

```python
data = open('camel-spotting-book.txt').read()
print(data)
```

Mewn llinyn-f, trosir mynegiad mewn cromfachau cyrliog yn llinyn, felly
gallwch gynnwys rhestri, geiriaduron, a mathau eraill.

```python
t = [1, 2, 3]
d = {'one': 1}
f'Here is a list {t} and a dictionary {d}'
```

Os yw llinyn-f yn cynnwys mynegiad annilys, gwall yw'r canlyniad.

```python
%%expect TypeError

f'This is not a valid expression {t + 2}'
```

## YAML

Un o'r rhesymau mae rhaglenni'n darllen ac yn ysgrifennu ffeiliau yw i
storio **data cyfluniad**, sef gwybodaeth sy'n nodi beth y dylai'r
rhaglen ei wneud a sut.

Er enghraifft, mewn rhaglen sy'n chwilio am luniau dyblyg, efallai y bydd
gennym eiriadur o'r enw `config` sy'n cynnwys enw'r cyfeiriadur i'w chwilio,
enw cyfeiriadur arall lle dylai storio'r canlyniadau, a rhestr o estyniadau
ffeil y dylai eu defnyddio i adnabod ffeiliau delwedd.

Dyma sut y gallai edrych:

```python
config = {
    'photo_dir': 'photos',
    'data_dir': 'photo_info',
    'extensions': ['jpg', 'jpeg'],
}
```

I ysgrifennu'r data hwn mewn ffeil destun, gallem ddefnyddio llinynnau-f,
fel yn yr adran flaenorol. Ond mae'n haws defnyddio modiwl o'r enw `yaml`
sydd wedi'i ddylunio ar gyfer union y math hwn o beth.

Mae'r modiwl `yaml` yn darparu swyddogaethau i weithio gyda ffeiliau YAML,
sef ffeiliau testun wedi'u fformatio i fod yn hawdd i bobl *a* rhaglenni eu
darllen a'u hysgrifennu.

Dyma enghraifft sy'n defnyddio'r swyddogaeth `dump` i ysgrifennu'r geiriadur
`config` i ffeil YAML.

```python
# this cell installs the pyyaml package, which provides the yaml module

try:
    import yaml
except ImportError:
    !pip install pyyaml
```

```python
import yaml

config_filename = 'config.yaml'
writer = open(config_filename, 'w')
yaml.dump(config, writer)
writer.close()
```

Os darllenwn gynnwys y ffeil yn ôl, gallwn weld sut mae'r fformat YAML yn
edrych.

```python
readback = open(config_filename).read()
print(readback)
```

Nawr, gallwn ddefnyddio `safe_load` i ddarllen y ffeil YAML yn ôl.

```python
reader = open(config_filename)
config_readback = yaml.safe_load(reader)
config_readback
```

Geiriadur newydd sy'n cynnwys yr un wybodaeth â'r gwreiddiol yw'r canlyniad,
ond nid yr un geiriadur ydyw.

```python
config is config_readback
```

Gelwir trosi gwrthrych fel geiriadur yn llinyn yn **cyfresu**.
Gelwir trosi'r llinyn yn ôl yn wrthrych yn **dadgyfresu**. Os
cyfresoch ac yna dadgyfresu gwrthrych, dylai'r canlyniad fod yn gyfwerth
â'r gwreiddiol.

## Shelve

Hyd yn hyn rydym wedi bod yn darllen ac yn ysgrifennu ffeiliau testun —
nawr gadewch i ni ystyried cronfeydd data. Mae **cronfa ddata** yn
ffeil sydd wedi'i threfnu ar gyfer storio data. Mae rhai cronfeydd data
wedi'u trefnu fel tabl gyda rhesi a cholofnau o wybodaeth. Mae eraill
wedi'u trefnu fel geiriadur sy'n mapio o allweddi i werthoedd; fe'u gelwir
weithiau'n **storfa allwedd-gwerth**oedd.

Mae'r modiwl `shelve` yn darparu swyddogaethau ar gyfer creu a diweddaru
storfa allwedd-gwerth o'r enw "silff". Fel enghraifft, byddwn yn creu silff
i gynnwys capsiynau ar gyfer y ffigurau yn y cyfeiriadur `photos`. Byddwn
yn defnyddio'r geiriadur `config` i gael enw'r cyfeiriadur lle dylem roi'r
silff.

```python
config['data_dir']
```

Gallwn ddefnyddio `os.makedirs` i greu'r cyfeiriadur hwn, os nad yw eisoes
yn bodoli.

```python
os.makedirs(config['data_dir'], exist_ok=True)
```

A `os.path.join` i wneud llwybr sy'n cynnwys enw'r cyfeiriadur ac enw ffeil
y silff, `captions`.

```python
db_file = os.path.join(config['data_dir'], 'captions')
db_file
```

Nawr gallwn ddefnyddio `shelve.open` i agor ffeil y silff. Mae'r ddadl `c`
yn nodi y dylid creu'r ffeil os oes angen.

```python
import shelve

db = shelve.open(db_file, 'c')
db
```

Os cewch wall fel `db type could not be determined`, yr achos mwyaf
tebygol yw bod ffeil â'r un enw eisoes yn bodoli ond nad yw'n gronfa ddata
shelve ddilys (er enghraifft, efallai ei bod wedi'i llygru neu ei chreu gan
rywbeth arall).

Yn yr achos hwnnw, y datrysiad symlaf yw dileu'r ffeil bresennol a rhedeg y
cod eto fel y gall `shelve.open` greu cronfa ddata newydd.

Yn swyddogol, gwrthrych `DbfilenameShelf` yw'r gwerth dychwelyd, a elwir yn
fwy achlysurol yn wrthrych silff.

Mae'r gwrthrych silff yn ymddwyn mewn sawl ffordd fel geiriadur. Er
enghraifft, gallwn ddefnyddio'r gweithredydd cromfachau i ychwanegu eitem,
sef mapio o allwedd i werth.

```python
key = 'jan-2023/photo1.jpg' 
db[key] = 'Cat nose'
```

Yn yr enghraifft hon, llwybr at ffeil ddelwedd yw'r allwedd a llinyn sy'n
disgrifio'r ddelwedd yw'r gwerth.

Rydym hefyd yn defnyddio'r gweithredydd cromfachau i chwilio am allwedd a
chael y gwerth cyfatebol.

```python
value = db[key]
value
```

Os gwnewch neilltuad arall i allwedd bresennol, mae `shelve` yn disodli'r
hen werth.

```python
db[key] = 'Close up view of a cat nose'
db[key]
```

Mae rhai dulliau geiriadur, fel `keys`, `values` ac `items`, hefyd yn
gweithio gyda gwrthrychau silff.

```python
list(db.keys())
```

```python
list(db.values())
```

Gallwn ddefnyddio'r gweithredydd `in` i wirio a yw allwedd yn ymddangos
yn y silff.

```python
key in db
```

A gallwn ddefnyddio gosodiad `for` i ddolennu drwy'r allweddi.

```python
for key in db:
    print(key, ':', db[key])
```

Fel gyda ffeiliau eraill, dylech gau'r gronfa ddata pan fyddwch wedi
gorffen.

```python
db.close()
```

Nawr os rhestrwn gynnwys y cyfeiriadur data, gwelwn ddwy ffeil.

```python
# When you open a shelve file, a backup file is created that has the suffix `.bak`.
# If you run this notebook more than once, you might see that file left behind.
# This cell removes it so the output shown in the book is correct.

!rm -f photo_info/captions.bak
```

```python
os.listdir(config['data_dir'])
```

Mae `captions.dat` yn cynnwys y data rydym newydd ei storio. Mae
`captions.dir` yn cynnwys gwybodaeth am drefniant y gronfa ddata sy'n ei
gwneud yn fwy effeithlon i'w chyrchu. Mae'r ôl-ddodiad `dir` yn sefyll am
"directory", ond nid oes a wnelo ddim â'r cyfeiriaduron rydym wedi bod yn
gweithio gyda nhw sy'n cynnwys ffeiliau.

<a id="section_storing_data_structure"></a>

## Storio Strwythurau Data

Yn yr enghraifft flaenorol, llinynnau yw'r allweddi a'r gwerthoedd yn y
silff. Ond gallwn hefyd ddefnyddio silff i gynnwys strwythurau data fel
rhestri a geiriaduron.

Fel enghraifft, gadewch i ni ailymweld â'r enghraifft anagramau o ymarfer
ym Mhennod 11 ([Ymarfer](#section_exercise_11)). Cofiwch ein bod wedi gwneud
geiriadur sy'n mapio o linyn wedi'i drefnu o lythrennau i'r rhestr o
eiriau y gellir eu sillafu gyda'r llythrennau hynny. Er enghraifft, mae'r
allwedd `'opst'` yn mapio i'r rhestr `['opts', 'post', 'pots', 'spot',
'stop', 'tops']`.

Byddwn yn defnyddio'r swyddogaeth ganlynol i drefnu llythrennau gair.

```python
def sort_word(word):
    return ''.join(sorted(word))
```

A dyma enghraifft.

```python
word = 'pots'
key = sort_word(word)
key
```

Nawr gadewch i ni agor silff o'r enw `anagram_map`. Mae'r ddadl `'n'` yn
golygu y dylem bob amser greu silff newydd, wag, hyd yn oed os oes un eisoes
yn bodoli.

```python
db = shelve.open('anagram_map', 'n')
```

Nawr gallwn ychwanegu eitem at y silff fel hyn.

```python
db[key] = [word]
db[key]
```

Yn yr eitem hon, llinyn yw'r allwedd a rhestr o linynnau yw'r gwerth.

Nawr tybiwch ein bod yn darganfod gair arall sy'n cynnwys yr un llythrennau,
fel `tops`

```python
word = 'tops'
key = sort_word(word)
key
```

Mae'r allwedd yr un fath â'r enghraifft flaenorol, felly rydym am ychwanegu
ail air at yr un rhestr o linynnau. Dyma sut y byddem yn ei wneud pe bai
`db` yn eiriadur.

```python
db[key].append(word)          # INCORRECT
```

Ond os rhedwn hynny ac yna chwilio am yr allwedd yn y silff, mae'n edrych
fel nad yw wedi'i diweddaru.

```python
db[key]
```

Dyma'r broblem: pan chwiliwn am yr allwedd, cawn restr o linynnau, ond os
addaswn y rhestr o linynnau, nid yw'n effeithio ar y silff. Os ydym am
ddiweddaru'r silff, mae'n rhaid i ni ddarllen yr hen werth, ei ddiweddaru,
ac yna ysgrifennu'r gwerth newydd yn ôl i'r silff.

```python
anagram_list = db[key]
anagram_list.append(word)
db[key] = anagram_list
```

Nawr mae'r gwerth yn y silff wedi'i ddiweddaru.

```python
db[key]
```

Fel ymarfer, gallwch orffen yr enghraifft hon drwy ddarllen y rhestr eiriau
a storio'r holl anagramau mewn silff.

```python
db.close()
```

## Gwirio Ffeiliau Cyfwerth

Nawr gadewch i ni ddychwelyd at nod y bennod hon: chwilio am wahanol
ffeiliau sy'n cynnwys yr un data. Un ffordd o wirio yw darllen cynnwys y
ddwy ffeil a'u cymharu.

Os yw'r ffeiliau'n cynnwys delweddau, mae'n rhaid i ni eu hagor gyda modd
`'rb'`, lle mae `'r'` yn golygu ein bod am ddarllen y cynnwys ac mae `'b'`
yn nodi **modd deuaidd**. Mewn modd deuaidd, ni ddehonglir y
cynnwys fel testun — fe'u trinir fel dilyniant o fytiau.

Dyma enghraifft sy'n agor ac yn darllen ffeil ddelwedd.

```python
path1 = 'photos/jan-2023/photo1.jpg'
data1 = open(path1, 'rb').read()
type(data1)
```

Gwrthrych `bytes` yw'r canlyniad o `read` — fel mae'r enw'n awgrymu, mae'n
cynnwys dilyniant o fytiau.

Yn gyffredinol nid yw cynnwys ffeil ddelwedd yn ddarllenadwy i bobl. Ond os
darllenwn gynnwys ail ffeil, gallwn ddefnyddio'r gweithredydd `==` i
gymharu.

```python
path2 = 'photos/jan-2023/photo2.jpg'
data2 = open(path2, 'rb').read()
data1 == data2
```

Nid yw'r ddwy ffeil hyn yn gyfwerth.

Gadewch i ni amgáu'r hyn sydd gennym hyd yn hyn mewn swyddogaeth.

```python
def same_contents(path1, path2):
    data1 = open(path1, 'rb').read()
    data2 = open(path2, 'rb').read()
    return data1 == data2
```

Os mai dim ond dwy ffeil sydd gennym, mae'r swyddogaeth hon yn ddewis da.
Ond tybiwch fod gennym nifer fawr o ffeiliau a'n bod am wybod a oes unrhyw
ddwy ohonynt yn cynnwys yr un data. Byddai'n aneffeithlon cymharu pob pâr o
ffeiliau.

Dewis amgen yw defnyddio swyddogaeth hash, sy'n cymryd cynnwys ffeil ac yn
cyfrifo **crynodeb**, sydd fel arfer yn gyfanrif mawr. Os yw dwy
ffeil yn cynnwys yr un data, bydd ganddynt yr un crynodeb. Os yw dwy ffeil
yn wahanol, *bron bob amser* bydd ganddynt wahanol grynodebau.

Mae'r modiwl `hashlib` yn darparu sawl swyddogaeth hash — yr un y byddwn
yn ei defnyddio yw `md5`. Byddwn yn dechrau drwy ddefnyddio `hashlib.md5`
i greu gwrthrych `HASH`.

```python
import hashlib

md5_hash = hashlib.md5()
type(md5_hash)
```

<a id="section_md5_digest"></a>

Mae'r gwrthrych `HASH` yn darparu dull `update` sy'n cymryd cynnwys y
ffeil fel dadl.

```python
md5_hash.update(data1)
```

Nawr gallwn ddefnyddio `hexdigest` i gael y crynodeb fel llinyn o ddigidau
hecsadegol sy'n cynrychioli cyfanrif yn sail 16.

```python
digest = md5_hash.hexdigest()
digest
```

Mae'r swyddogaeth ganlynol yn amgáu'r camau hyn.

```python
def md5_digest(filename):
    data = open(filename, 'rb').read()
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    digest = md5_hash.hexdigest()
    return digest
```

Os hasiwn gynnwys ffeil wahanol, gallwn gadarnhau ein bod yn cael crynodeb
gwahanol.

```python
filename2 = 'photos/feb-2023/photo2.jpg'
md5_digest(filename2)
```

Nawr mae gennym bron bopeth sydd ei angen arnom i ddarganfod ffeiliau
cyfwerth. Y cam olaf yw chwilio cyfeiriadur a darganfod yr holl ffeiliau
delwedd.

<a id="section_walking_directories"></a>

## Cerdded Cyfeiriaduron

Mae'r swyddogaeth ganlynol yn cymryd fel dadl y cyfeiriadur rydym am ei
chwilio. Mae'n defnyddio `listdir` i ddolennu drwy gynnwys y cyfeiriadur.
Pan ddarganfyddir ffeil, mae'n argraffu ei llwybr cyflawn. Pan ddarganfyddir
cyfeiriadur, mae'n galw ei hun yn ddychweliadol i chwilio'r is-gyfeiriadur.

```python
def walk(dirname):
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)

        if os.path.isfile(path):
            print(path)
        elif os.path.isdir(path):
            walk(path)
```

Gallwn ei defnyddio fel hyn:

```python
walk('photos')
```

Mae trefn y canlyniadau'n dibynnu ar fanylion y system weithredu.

## Dadnamu

Pan fyddwch yn darllen ac yn ysgrifennu ffeiliau, efallai y dowch ar draws
problemau gyda bylchau gwyn. Gall y gwallau hyn fod yn anodd eu dadnamu am
fod nodau bwlch gwyn fel arfer yn anweledig. Er enghraifft, dyma linyn
sy'n cynnwys bylchau, tab a gynrychiolir gan y dilyniant `\t`, a llinell
newydd a gynrychiolir gan y dilyniant `\n`. Pan argraffwn ef, nid ydym yn
gweld y nodau bwlch gwyn.

```python
s = '1 2\t 3\n 4'
print(s)
```

Gall y swyddogaeth gynhenid `repr` helpu. Mae'n cymryd unrhyw wrthrych fel
dadl ac yn dychwelyd cynrychiolaeth linyn o'r gwrthrych. Ar gyfer
llinynnau, mae'n cynrychioli nodau bwlch gwyn gyda dilyniannau slaes
wrthol.

```python
print(repr(s))
```

Gall hyn fod yn ddefnyddiol ar gyfer dadnamu.

Problem arall y gallech ddod ar ei thraws yw bod gwahanol systemau'n
defnyddio gwahanol nodau i nodi diwedd llinell. Mae rhai systemau'n
defnyddio llinell newydd, a gynrychiolir fel `\n`. Mae eraill yn defnyddio
nod dychwel, a gynrychiolir fel `\r`. Mae rhai'n defnyddio'r ddau. Os
symudwch ffeiliau rhwng gwahanol systemau, gall yr anghysondebau hyn
achosi problemau.

Mae priflythrennu enwau ffeiliau yn fater arall y gallech ddod ar ei draws
os gweithiwch gyda gwahanol systemau gweithredu. Ar macOS a UNIX, gall
enwau ffeiliau gynnwys llythrennau bach a phriflythrennau, digidau, a'r
rhan fwyaf o symbolau. Ond mae llawer o gymwysiadau Windows yn anwybyddu'r
gwahaniaeth rhwng llythrennau bach a phriflythrennau, ac nid yw sawl
symbol a ganiateir yn macOS a UNIX yn cael eu caniatáu yn Windows.

## Rhestr Termau'r Bennod

**darfodedig:**
Mae rhaglen ddarfodedig fel arfer yn rhedeg am gyfnod byr a, phan ddaw i
ben, collir ei data.

**parhaus:**
Mae rhaglen barhaus yn rhedeg yn ddiddiwedd ac yn cadw o leiaf rhywfaint
o'i data mewn storfa barhaol.

**cyfeiriadur:**
Casgliad o ffeiliau a chyfeiriaduron eraill.

**cyfeiriadur gwaith cyfredol:**
Y cyfeiriadur rhagosodedig a ddefnyddir gan raglen oni nodir cyfeiriadur
arall.

**llwybr:**
Llinyn sy'n nodi dilyniant o gyfeiriaduron, yn aml yn arwain at ffeil.

**llwybr cymharol:**
Llwybr sy'n dechrau o'r cyfeiriadur gwaith cyfredol, neu gyfeiriadur
penodol arall.

**llwybr absoliwt:**
Llwybr nad yw'n dibynnu ar y cyfeiriadur cyfredol.

**llinyn-f:**
Llinyn sydd â'r llythyren `f` cyn y dyfynnod agoriadol, ac sy'n cynnwys un
mynegiad neu fwy mewn cromfachau cyrliog.

**data cyfluniad:**
Data, wedi'u storio mewn ffeil yn aml, sy'n nodi beth y dylai rhaglen ei
wneud a sut.

**cyfresu:**
Trosi gwrthrych yn llinyn.

**dadgyfresu:**
Trosi llinyn yn wrthrych.

**cronfa ddata:**
Ffeil y mae ei chynnwys wedi'i drefnu i berfformio gweithrediadau penodol
yn effeithlon.

**storfa allwedd-gwerth:**
Cronfa ddata y mae ei chynnwys wedi'i drefnu fel geiriadur ag allweddi
sy'n cyfateb i werthoedd.

**modd deuaidd:**
Ffordd o agor ffeil fel y dehonglir y cynnwys fel dilyniant o fytiau yn
hytrach na dilyniant o nodau.

**swyddogaeth hash:**
Swyddogaeth sy'n cymryd gwrthrych ac yn cyfrifo cyfanrif, a elwir weithiau
yn grynodeb.

**crynodeb:**
Canlyniad swyddogaeth hash, yn enwedig pan ddefnyddir ef i wirio a yw dau
wrthrych yr un fath.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Mae sawl pwnc a gododd yn y bennod hon na wnes i eu hesbonio'n fanwl. Dyma
rai cwestiynau y gallwch eu gofyn i gynorthwyydd rhithwir i gael rhagor o
wybodaeth.

* "Beth yw'r gwahaniaethau rhwng rhaglenni darfodedig a pharhaus?"

* "Beth yw rhai enghreifftiau o raglenni parhaus?"

* "Beth yw'r gwahaniaeth rhwng llwybr cymharol a llwybr absoliwt?"

* "Pam mae gan y modiwl `yaml` swyddogaethau o'r enw `load` a `safe_load`?"

* "Pan ysgrifennaf silff Python, beth yw'r ffeiliau ag ôl-ddodiadau `dat` a
  `dir`?"

* "Heblaw storfeydd allwedd-gwerth, pa fathau eraill o gronfeydd data sydd
  yna?"

* "Pan ddarllenaf ffeil, beth yw'r gwahaniaeth rhwng modd deuaidd a modd
  testun?"

* "Beth yw'r gwahaniaethau rhwng gwrthrych bytes a llinyn?"

* "Beth yw swyddogaeth hash?"

* "Beth yw crynodeb MD5?"

Fel arfer, os ewch yn sownd ar unrhyw un o'r ymarferion canlynol, ystyriwch
ofyn i gynorthwyydd rhithwir am help. Ynghyd â'ch cwestiwn, efallai yr
hoffech ludo'r swyddogaethau perthnasol o'r bennod hon.

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `replace_all` sy'n cymryd fel dadleuon
linyn patrwm, llinyn disodli, a dau enw ffeil. Dylai ddarllen y ffeil
gyntaf ac ysgrifennu'r cynnwys i'r ail ffeil (gan ei chreu os oes angen).
Os yw'r llinyn patrwm yn ymddangos yn unrhyw le yn y cynnwys, dylid ei
ddisodli â'r llinyn disodli.

Dyma amlinelliad o'r swyddogaeth i'ch helpu ddechrau.

```python
def replace_all(old, new, source_path, dest_path):
    # read the contents of the source file
    reader = open(source_path)

    # replace the old string with the new
    
    # write the result into the destination file
    
```

```python
# Ateb yma
```

I brofi eich swyddogaeth, darllenwch y ffeil `photos/notes.txt`, disodli
`'photos'` â `'images'`, ac ysgrifennu'r canlyniad i'r ffeil
`photos/new_notes.txt`.

```python
source_path = 'photos/notes.txt'
open(source_path).read()
```

```python
dest_path = 'photos/new_notes.txt'
old = 'photos'
new = 'images'
replace_all(old, new, source_path, dest_path)
```

```python
open(dest_path).read()
```

### Ymarfer

Mewn adran flaenorol ([Storio Strwythurau Data](#section_storing_data_structure)), fe wnaethom
ddefnyddio'r modiwl `shelve` i wneud storfa allwedd-gwerth sy'n mapio o
linyn wedi'i drefnu o lythrennau i restr o anagramau. I orffen yr
enghraifft, ysgrifennwch swyddogaeth o'r enw `add_word` sy'n cymryd fel
dadleuon linyn a gwrthrych silff.

Dylai drefnu llythrennau'r gair i wneud allwedd, yna gwirio a yw'r allwedd
eisoes yn y silff. Os nad yw, dylai wneud rhestr sy'n cynnwys y gair newydd
a'i hychwanegu at y silff. Os yw, dylai ychwanegu'r gair newydd at y gwerth
presennol.

```python
# Ateb yma
```

Gallwch ddefnyddio'r ddolen hon i brofi eich swyddogaeth.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/words.txt');
```

```python
word_list = open('words.txt').read().split()

db = shelve.open('anagram_map', 'n')
for word in word_list:
    add_word(word, db)
```

Os yw popeth yn gweithio, dylech allu chwilio am allwedd fel `'opst'` a
chael rhestr o eiriau y gellir eu sillafu gyda'r llythrennau hynny.

```python
db['opst']
```

```python
for key, value in db.items():
    if len(value) > 8:
        print(value)
```

```python
db.close()
```

### Ymarfer

Mewn casgliad mawr o ffeiliau, efallai y bydd mwy nag un copi o'r un ffeil,
wedi'u storio mewn gwahanol gyfeiriaduron neu gydag enwau ffeil gwahanol.
Nod yr ymarfer hwn yw chwilio am ddyblygiadau. Fel enghraifft, byddwn yn
gweithio gyda ffeiliau delwedd yn y cyfeiriadur `photos`.

Dyma sut y bydd yn gweithio:

* Byddwn yn defnyddio'r swyddogaeth `walk` o'r adran ar gerdded cyfeiriaduron
  ([Cerdded Cyfeiriaduron](#section_walking_directories)) i chwilio'r cyfeiriadur hwn am
  ffeiliau sy'n gorffen gydag un o'r estyniadau yn `config['extensions']`.

* Ar gyfer pob ffeil, byddwn yn defnyddio `md5_digest`
  ([uchod](#section_md5_digest)) i gyfrifo crynodeb o'r cynnwys.

* Gan ddefnyddio silff, byddwn yn gwneud mapio o bob crynodeb i restr o
  lwybrau â'r crynodeb hwnnw.

* Yn olaf, byddwn yn chwilio'r silff am unrhyw grynodebau sy'n mapio i sawl
  ffeil.

* Os darganfyddwn rai, byddwn yn defnyddio `same_contents` i gadarnhau bod
  y ffeiliau'n cynnwys yr un data.

Awgrymaf rai swyddogaethau i'w hysgrifennu'n gyntaf, ac yna byddwn yn dod â
phopeth at ei gilydd.

1. I adnabod ffeiliau delwedd, ysgrifennwch swyddogaeth o'r enw `is_image`
   sy'n cymryd llwybr a rhestr o estyniadau ffeil, ac yn dychwelyd `True`
   os yw'r llwybr yn gorffen gydag un o'r estyniadau yn y rhestr. Awgrym:
   Defnyddiwch `os.path.splitext` — neu gofynnwch i gynorthwyydd rhithwir
   ysgrifennu'r swyddogaeth hon i chi.

```python
# Ateb yma
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(is_image)
```

2. Ysgrifennwch swyddogaeth o'r enw `add_path` sy'n cymryd fel dadleuon
   lwybr a silff. Dylai ddefnyddio `md5_digest` i gyfrifo crynodeb o
   gynnwys y ffeil. Yna dylai ddiweddaru'r silff, naill ai drwy greu eitem
   newydd sy'n mapio o'r crynodeb i restr sy'n cynnwys y llwybr, neu drwy
   ychwanegu'r llwybr at y rhestr os yw'n bodoli.

```python
# Ateb yma
```

3. Ysgrifennwch fersiwn o `walk` o'r enw `walk_images` sy'n cymryd
   cyfeiriadur ac yn cerdded drwy'r ffeiliau yn y cyfeiriadur a'i
   is-gyfeiriaduron. Ar gyfer pob ffeil, dylai ddefnyddio `is_image` i
   wirio a yw'n ffeil ddelwedd a `add_path` i'w hychwanegu at y silff.

```python
# Ateb yma
```

Pan fydd popeth yn gweithio, gallwch ddefnyddio'r rhaglen ganlynol i greu'r
silff, chwilio'r cyfeiriadur `photos` ac ychwanegu llwybrau at y silff, ac
yna gwirio a oes sawl ffeil â'r un crynodeb.

```python
db = shelve.open('photos/digests', 'n')
walk_images('photos')

for digest, paths in db.items():
    if len(paths) > 1:
        print(paths)
```

Dylech ddarganfod un pâr o ffeiliau sydd â'r un crynodeb. Defnyddiwch
`same_contents` i wirio a ydynt yn cynnwys yr un data.

```python
# Ateb yma
```


<a id="pennod-14"></a>

# 14. Dosbarthiadau a Swyddogaethau

Erbyn hyn rydych yn gwybod sut i ddefnyddio swyddogaethau i drefnu cod a
sut i ddefnyddio mathau cynhenid i drefnu data. Y cam nesaf yw
**Rhaglennu Gwrthrych-gyfeiriadol**, sy'n defnyddio mathau a
ddiffinnir gan raglenwyr i drefnu cod a data fel ei gilydd.

Mae rhaglennu gwrthrych-gyfeiriadol yn bwnc mawr, felly byddwn yn mynd
ymlaen yn raddol. Yn y bennod hon, byddwn yn dechrau gyda chod nad yw'n
idiomatig — hynny yw, nid dyma'r math o god y mae rhaglenwyr profiadol yn
ei ysgrifennu — ond mae'n lle da i ddechrau. Yn y ddwy bennod nesaf, byddwn
yn defnyddio nodweddion ychwanegol i ysgrifennu cod mwy idiomatig.

## Mathau a Ddiffinnir gan Raglenwyr

Rydym wedi defnyddio llawer o fathau cynhenid Python — nawr byddwn yn
diffinio math newydd. Fel enghraifft gyntaf, byddwn yn creu math o'r enw
`Time` sy'n cynrychioli amser o'r dydd. Gelwir math a ddiffinnir gan
raglennydd hefyd yn **dosbarth**. Mae diffiniad dosbarth yn edrych
fel hyn:

```python
class Time:
    """Represents a time of day."""
```

Mae'r pennawd yn dangos mai `Time` yw enw'r dosbarth newydd. Llinyn dogfennu sy'n esbonio at beth y mae'r dosbarth yw'r corff. Mae diffinio
dosbarth yn creu **gwrthrych dosbarth**.

Mae'r gwrthrych dosbarth yn debyg i ffatri ar gyfer creu gwrthrychau. I
greu gwrthrych `Time`, rydych yn galw `Time` fel pe bai'n swyddogaeth.

```python
lunch = Time()
```

Gwrthrych newydd y mae ei fath yn `__main__.Time` yw'r canlyniad, lle mae
`__main__` yn enw'r modiwl lle diffinnir `Time`.

```python
type(lunch)
```

Pan argraffwch wrthrych, mae Python yn dweud wrthych pa fath ydyw a ble mae
wedi'i storio mewn cof (mae'r rhagddodiad `0x` yn golygu bod y rhif sy'n
dilyn yn hecsadegol).

```python
print(lunch)
```

Gelwir creu gwrthrych newydd yn **enghreifftiad**, ac mae'r
gwrthrych yn **enghraifft** o'r dosbarth.

## Priodoleddau

Gall gwrthrych gynnwys newidynnau, a elwir yn **priodoledd**au. Gallwn
greu priodoleddau gan ddefnyddio nodiant dot.

```python
lunch.hour = 11
lunch.minute = 59
lunch.second = 1
```

Mae'r enghraifft hon yn creu priodoleddau o'r enw `hour`, `minute`, a
`second`, sy'n cynnwys oriau, munudau, ac eiliadau'r amser `11:59:01`, sef
amser cinio hyd y gwn i.

Mae'r diagram canlynol yn dangos cyflwr `lunch` a'i briodoleddau ar ôl y
neilltuadau hyn.

```python
from diagram import make_frame, make_binding

d1 = dict(hour=11, minute=59, second=1)
frame = make_frame(d1, name='Time', dy=-0.3, offsetx=0.48)
binding = make_binding('lunch', frame)
```

```python
from diagram import diagram, adjust

width, height, x, y = [1.77, 1.24, 0.25, 0.86]
ax = diagram(width, height)
bbox = binding.draw(ax, x, y)
#adjust(x, y, bbox)
```

Mae'r newidyn `lunch` yn cyfeirio at wrthrych `Time`, sy'n cynnwys tair
priodoledd. Mae pob priodoledd yn cyfeirio at gyfanrif. Gelwir diagram cyflwr fel hwn — sy'n dangos gwrthrych a'i briodoleddau — yn
**diagram gwrthrych**.

Gallwch ddarllen gwerth priodoledd gan ddefnyddio'r gweithredydd dot.

```python
lunch.hour
```

Gallwch ddefnyddio priodoledd fel rhan o unrhyw fynegiad.

```python
total_minutes = lunch.hour * 60 + lunch.minute
total_minutes
```

A gallwch ddefnyddio'r gweithredydd dot mewn mynegiad mewn llinyn-f.

```python
f'{lunch.hour}:{lunch.minute}:{lunch.second}'
```

Ond sylwch nad yw'r enghraifft flaenorol yn y fformat safonol. I'w drwsio,
mae'n rhaid i ni argraffu'r priodoleddau `minute` a `second` gyda sero
blaenorol. Gallwn wneud hynny drwy ymestyn y mynegiadau mewn cromfachau cyrliog gyda **penodwr fformat**. Yn yr enghraifft ganlynol, mae'r
penodwyr fformat yn dangos y dylai `minute` a `second` gael eu harddangos
gydag o leiaf dau ddigid a sero blaenorol os oes angen.

```python
f'{lunch.hour}:{lunch.minute:02d}:{lunch.second:02d}'
```

Byddwn yn defnyddio'r llinyn-f hwn i ysgrifennu swyddogaeth sy'n dangos
gwerth gwrthrych `Time`. Gallwch basio gwrthrych fel dadl yn y ffordd
arferol. Er enghraifft, mae'r swyddogaeth ganlynol yn cymryd gwrthrych
`Time` fel dadl.

```python
def print_time(time):
    s = f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}'
    print(s)
```

Pan alwn hi, gallwn basio `lunch` fel dadl.

```python
print_time(lunch)
```

## Gwrthrychau fel Gwerthoedd Dychwelyd

Gall swyddogaethau ddychwelyd gwrthrychau. Er enghraifft, mae `make_time`
yn cymryd paramedrau o'r enw `hour`, `minute`, a `second`, yn eu storio fel
priodoleddau mewn gwrthrych `Time`, ac yn dychwelyd y gwrthrych newydd.

```python
def make_time(hour, minute, second):
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time
```

Efallai y bydd yn syndod bod gan y paramedrau'r un enwau â'r priodoleddau,
ond mae hynny'n ffordd gyffredin o ysgrifennu swyddogaeth fel hon. Dyma
sut rydym yn defnyddio `make_time` i greu gwrthrych `Time`.

```python
time = make_time(11, 59, 1)
print_time(time)
```

## Mae Gwrthrychau'n Gyfnewidiol

Tybiwch eich bod yn mynd i weld ffilm, fel *Monty Python and the Holy
Grail*, sy'n dechrau am `9:20 PM` ac yn para `92` munud, sef awr `32`
munud. Pryd fydd y ffilm yn gorffen?

Yn gyntaf, byddwn yn creu gwrthrych `Time` sy'n cynrychioli'r amser
cychwyn.

```python
start = make_time(9, 20, 0)
print_time(start)
```

I ddarganfod yr amser gorffen, gallwn addasu priodoleddau'r gwrthrych
`Time`, gan ychwanegu hyd y ffilm.

```python
start.hour += 1
start.minute += 32
print_time(start)
```

Bydd y ffilm drosodd am 10:52 PM.

Gadewch i ni amgáu'r cyfrifiant hwn mewn swyddogaeth a'i gyffredinoli i
gymryd hyd y ffilm mewn tri pharamedr: `hours`, `minutes`, ac `seconds`.

```python
def increment_time(time, hours, minutes, seconds):
    time.hour += hours
    time.minute += minutes
    time.second += seconds
```

Dyma enghraifft sy'n dangos yr effaith.

```python
start = make_time(9, 20, 0)
increment_time(start, 1, 32, 0)
print_time(start)
```

Mae'r diagram pentwr canlynol yn dangos cyflwr y rhaglen ychydig cyn i
`increment_time` addasu'r gwrthrych.

```python
from diagram import Frame, Binding, Value, Stack

d1 = dict(hour=9, minute=20, second=0)
obj1 = make_frame(d1, name='Time', dy=-0.25, offsetx=0.78)

binding1 = make_binding('start', frame, draw_value=False, dx=0.7)
frame1 = Frame([binding1], name='__main__', loc='left', offsetx=-0.2)

binding2 = Binding(Value('time'), draw_value=False, dx=0.7, dy=0.35)
binding3 = make_binding('hours', 1)
binding4 = make_binding('minutes',32)
binding5 = make_binding('seconds', 0)
frame2 = Frame([binding2, binding3, binding4, binding5], name='increment_time', 
               loc='left', dy=-0.25, offsetx=0.08)

stack = Stack([frame1, frame2], dx=-0.3, dy=-0.5)
```

```python
from diagram import Bbox

width, height, x, y = [3.4, 1.89, 1.75, 1.5]
ax = diagram(width, height)
bbox1 = stack.draw(ax, x, y)
bbox2 = obj1.draw(ax, x+0.23, y)
bbox = Bbox.union([bbox1, bbox2])
# adjust(x, y, bbox)
```

Y tu mewn i'r swyddogaeth, mae `time` yn arallenw o `start`, felly pan
addesir `time`, mae `start` yn newid.

Mae'r swyddogaeth hon yn gweithio, ond ar ôl iddi redeg, rydym yn cael ein
gadael â newidyn o'r enw `start` sy'n cyfeirio at wrthrych sy'n cynrychioli'r
amser *gorffen*, ac nid oes gennym bellach wrthrych sy'n cynrychioli'r
amser cychwyn. Byddai'n well gadael `start` heb ei newid a gwneud gwrthrych
newydd i gynrychioli'r amser gorffen. Gallwn wneud hynny drwy gopïo `start`
ac addasu'r copi.

## Copïo

Mae'r modiwl `copy` yn darparu swyddogaeth o'r enw `copy` a all ddyblygu
unrhyw wrthrych. Gallwn ei fewnforio fel hyn.

```python
from copy import copy
```

I weld sut mae'n gweithio, gadewch i ni ddechrau gyda gwrthrych `Time`
newydd sy'n cynrychioli amser cychwyn y ffilm.

```python
start = make_time(9, 20, 0)
```

A gwneud copi.

```python
end = copy(start)
```

Nawr mae `start` ac `end` yn cynnwys yr un data.

```python
print_time(start)
print_time(end)
```

Ond mae'r gweithredydd `is` yn cadarnhau nad ydynt yr un gwrthrych.

```python
start is end
```

Gadewch i ni weld beth mae'r gweithredydd `==` yn ei wneud.

```python
start == end
```

Efallai y byddech yn disgwyl i `==` gynhyrchu `True` am fod y gwrthrychau'n
cynnwys yr un data. Ond ar gyfer dosbarthiadau a ddiffinnir gan raglenwyr,
mae ymddygiad rhagosodedig y gweithredydd `==` yr un fath â'r gweithredydd
`is` — mae'n gwirio unfathrwydd, nid cyfwerthedd.

## Swyddogaethau Pur

Gallwn ddefnyddio `copy` i ysgrifennu swyddogaethau pur nad ydynt yn
addasu eu paramedrau. Er enghraifft, dyma swyddogaeth sy'n cymryd
gwrthrych `Time` a hyd mewn oriau, munudau, ac eiliadau. Mae'n gwneud copi
o'r gwrthrych gwreiddiol, yn defnyddio `increment_time` i addasu'r copi,
ac yn ei ddychwelyd.

```python
def add_time(time, hours, minutes, seconds):
    total = copy(time)
    increment_time(total, hours, minutes, seconds)
    return total
```

Dyma sut rydym yn ei defnyddio.

```python
end = add_time(start, 1, 32, 0)
print_time(end)
```

Gwrthrych newydd sy'n cynrychioli amser gorffen y ffilm yw'r gwerth dychwelyd. A gallwn gadarnhau nad yw `start` wedi newid.

```python
print_time(start)
```

Mae `add_time` yn swyddogaeth bur am nad yw'n addasu unrhyw un o'r
gwrthrychau a basiwyd iddi fel dadleuon a'i hunig effaith yw dychwelyd
gwerth.

Gellir gwneud unrhyw beth y gellir ei wneud gyda swyddogaethau amhur hefyd
gyda swyddogaethau pur. Mewn gwirionedd, dim ond swyddogaethau pur y mae
rhai ieithoedd rhaglennu'n eu caniatáu. Efallai y bydd rhaglenni sy'n
defnyddio swyddogaethau pur yn llai tueddol o achosi gwallau, ond mae
swyddogaethau amhur weithiau'n gyfleus a gallant fod yn fwy effeithlon.

Yn gyffredinol, rwy'n awgrymu eich bod yn ysgrifennu swyddogaethau pur pryd
bynnag y mae'n rhesymol a dim ond yn troi at swyddogaethau amhur os oes
mantais gymhellol. Gellid galw'r dull hwn yn **arddull rhaglennu swyddogaethol**.

## Prototeip a Chlwt

Yn yr enghraifft flaenorol, mae'n ymddangos bod `increment_time` ac
`add_time` yn gweithio, ond os rhown gynnig ar enghraifft arall, fe welwn
nad ydynt yn gwbl gywir.

Tybiwch eich bod yn cyrraedd y theatr ac yn darganfod bod y ffilm yn
dechrau am `9:40`, nid `9:20`. Dyma beth sy'n digwydd pan gyfrifwn yr amser
gorffen wedi'i ddiweddaru.

```python
start = make_time(9, 40, 0)
end = add_time(start, 1, 32, 0)
print_time(end)
```

Nid yw'r canlyniad yn amser dilys. Y broblem yw nad yw `increment_time` yn
ymdrin ag achosion lle mae nifer yr eiliadau neu'r munudau'n adio i fwy na
`60`.

Dyma fersiwn well sy'n gwirio a yw `second` yn fwy na neu'n hafal i `60` —
os felly, mae'n cynyddu `minute` — yna'n gwirio a yw `minute` yn fwy na
neu'n hafal i `60` — os felly, mae'n cynyddu `hour`.

```python
def increment_time(time, hours, minutes, seconds):
    time.hour += hours
    time.minute += minutes
    time.second += seconds

    if time.second >= 60:
        time.second -= 60
        time.minute += 1

    if time.minute >= 60:
        time.minute -= 60
        time.hour += 1
```

Mae trwsio `increment_time` hefyd yn trwsio `add_time`, sy'n ei
defnyddio. Felly nawr mae'r enghraifft flaenorol yn gweithio'n gywir.

```python
end = add_time(start, 1, 32, 0)
print_time(end)
```

Ond mae'r swyddogaeth hon yn dal i fod yn anghywir, am y gallai'r dadleuon
fod yn fwy na `60`. Er enghraifft, tybiwch ein bod yn cael yr amser rhedeg
fel `92` munud, yn hytrach nag `1` awr a `32` munud. Gallem alw `add_time`
fel hyn.

```python
end = add_time(start, 0, 92, 0)
print_time(end)
```

Nid yw'r canlyniad yn amser dilys. Felly gadewch i ni roi cynnig ar ddull
gwahanol, gan ddefnyddio'r swyddogaeth `divmod`. Byddwn yn gwneud copi o
`start` ac yn ei addasu drwy gynyddu'r briodoledd `minute`.

```python
end = copy(start)
end.minute = start.minute + 92
end.minute
```

Nawr `132` yw `minute`, sef `2` awr a `12` munud. Gallwn ddefnyddio
`divmod` i rannu â `60` a dychwelyd nifer yr oriau cyflawn a nifer y
munudau sy'n weddill.

```python
carry, end.minute = divmod(end.minute, 60)
carry, end.minute
```

Nawr mae `minute` yn gywir, a gallwn ychwanegu'r oriau at `hour`.

```python
end.hour += carry
print_time(end)
```

Mae'r canlyniad yn amser dilys. Gallwn wneud yr un peth gyda `hour` ac
`second`, ac amgáu'r broses gyfan mewn swyddogaeth.

```python
def increment_time(time, hours, minutes, seconds):
    time.hour += hours
    time.minute += minutes
    time.second += seconds
    
    carry, time.second = divmod(time.second, 60)
    carry, time.minute = divmod(time.minute + carry, 60)
    carry, time.hour = divmod(time.hour + carry, 24)
```

Gyda'r fersiwn hon o `increment_time`, mae `add_time` yn gweithio'n gywir,
hyd yn oed os yw'r dadleuon yn fwy na `60`.

```python
end = add_time(start, 0, 90, 120)
print_time(end)
```

Mae'r adran hon yn dangos cynllun datblygu rhaglenni a alwaf yn
**prototeip a chlwt**. Dechreuom gyda phrototeip syml a oedd yn
gweithio'n gywir ar gyfer yr enghraifft gyntaf. Yna fe'i profom gydag
enghreifftiau mwy anodd — pan ddarganfyddom wall, addasom y rhaglen i'w
drwsio, fel rhoi clwt ar deiar â thwll.

Gall y dull hwn fod yn effeithiol, yn enwedig os nad oes gennych eto
ddealltwriaeth ddofn o'r broblem. Ond gall cywiriadau graddol gynhyrchu cod
sy'n ddiangen o gymhleth — am ei fod yn ymdrin â llawer o achosion arbennig
— ac yn annibynadwy — am ei bod yn anodd gwybod a ydych wedi darganfod yr
holl wallau.

## Datblygu Dylunio-yn-Gyntaf

Cynllun amgen yw **datblygu dylunio-yn-gyntaf**, sy'n golygu mwy o
gynllunio cyn creu prototeip. Mewn proses dylunio-yn-gyntaf, weithiau mae
mewnwelediad lefel-uchel i'r broblem yn gwneud rhaglennu'n llawer haws.

Yn yr achos hwn, y mewnwelediad yw y gallwn feddwl am wrthrych `Time` fel
rhif tri-digid yn sail 60 — a elwir hefyd yn sexagesimal. Y briodoledd
`second` yw'r "golofn unedau", y briodoledd `minute` yw'r "golofn
trigeiniau", a'r briodoledd `hour` yw'r "golofn tri-chwe-chant". Pan
ysgrifennom `increment_time`, roeddem i bob pwrpas yn gwneud adio yn sail
60, a dyna pam roedd yn rhaid i ni gario o un golofn i'r nesaf.

Mae'r arsylwad hwn yn awgrymu dull arall ar gyfer y broblem gyfan — gallwn
drosi gwrthrychau `Time` yn gyfanrifau a manteisio ar y ffaith bod Python yn
gwybod sut i wneud rhifyddeg cyfanrif.

Dyma swyddogaeth sy'n trosi o `Time` i gyfanrif.

```python
def time_to_int(time):
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds
```

Nifer yr eiliadau ers dechrau'r dydd yw'r canlyniad. Er enghraifft, mae
`01:01:01` yn `1` awr, `1` munud ac `1` eiliad ers dechrau'r dydd, sef swm
`3600` eiliad, `60` eiliad, ac `1` eiliad.

```python
time = make_time(1, 1, 1)
print_time(time)
time_to_int(time)
```

A dyma swyddogaeth sy'n mynd i'r cyfeiriad arall — trosi cyfanrif yn
wrthrych `Time` — gan ddefnyddio'r swyddogaeth `divmod`.

```python
def int_to_time(seconds):
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)
```

Gallwn ei phrofi drwy drosi'r enghraifft flaenorol yn ôl yn `Time`.

```python
time = int_to_time(3661)
print_time(time)
```

Gan ddefnyddio'r swyddogaethau hyn, gallwn ysgrifennu fersiwn fwy cryno o
`add_time`.

```python
def add_time(time, hours, minutes, seconds):
    duration = make_time(hours, minutes, seconds)
    seconds = time_to_int(time) + time_to_int(duration)
    return int_to_time(seconds)
```

Mae'r llinell gyntaf yn trosi'r dadleuon yn wrthrych `Time` o'r enw
`duration`. Mae'r ail linell yn trosi `time` a `duration` yn eiliadau ac
yn eu hadio. Mae'r drydedd linell yn trosi'r swm yn wrthrych `Time` ac yn
ei ddychwelyd.

Dyma sut mae'n gweithio.

```python
start = make_time(9, 40, 0)
end = add_time(start, 1, 32, 0)
print_time(end)
```

Mewn rhai ffyrdd, mae trosi o sail 60 i sail 10 ac yn ôl yn anoddach na
jest ymdrin ag amseroedd. Mae trosi sail yn fwy haniaethol; mae ein
greddf ar gyfer ymdrin â gwerthoedd amser yn well.

Ond os oes gennym y mewnwelediad i drin amseroedd fel rhifau sail 60 — ac
yn buddsoddi'r ymdrech i ysgrifennu'r swyddogaethau trosi `time_to_int` ac
`int_to_time` — cawn raglen sy'n fyrrach, yn haws ei darllen a'i dadnamu,
ac yn fwy dibynadwy.

Mae hefyd yn haws ychwanegu nodweddion yn ddiweddarach. Er enghraifft,
dychmygwch dynnu dau wrthrych `Time` i ddarganfod yr hyd rhyngddynt. Y dull
naïf yw gweithredu tynnu gydag echwynna. Mae defnyddio'r swyddogaethau
trosi'n haws ac yn fwy tebygol o fod yn gywir.

Yn eironig, weithiau mae gwneud problem yn anoddach — neu'n fwy
cyffredinol — yn ei gwneud yn haws, am fod llai o achosion arbennig a llai
o gyfleoedd am wallau.

## Dadnamu

Mae Python yn darparu sawl swyddogaeth gynhenid sy'n ddefnyddiol ar gyfer
profi a dadnamu rhaglenni sy'n gweithio gyda gwrthrychau. Er enghraifft, os
nad ydych yn siŵr pa fath yw gwrthrych, gallwch ofyn.

```python
type(start)
```

Gallwch hefyd ddefnyddio `isinstance` i wirio a yw gwrthrych yn enghraifft
o ddosbarth penodol.

```python
isinstance(end, Time)
```

Os nad ydych yn siŵr a oes gan wrthrych briodoledd benodol, gallwch
ddefnyddio'r swyddogaeth gynhenid `hasattr`.

```python
hasattr(start, 'hour')
```

I gael yr holl briodoleddau, a'u gwerthoedd, mewn geiriadur, gallwch
ddefnyddio `vars`.

```python
vars(start)
```

Mae'r modiwl `structshape`, a welsom ym Mhennod 11 ([Dadnamu](#section_debugging_11)),
hefyd yn gweithio gyda mathau a ddiffinnir gan raglenwyr.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython/v3/structshape.py');
```

```python
from structshape import structshape

t = start, end
structshape(t)
```

## Rhestr Termau'r Bennod

**Rhaglennu Gwrthrych-gyfeiriadol:**
Arddull rhaglennu sy'n defnyddio gwrthrychau i drefnu cod a data.

**dosbarth:**
Math a ddiffinnir gan raglennydd. Mae diffiniad dosbarth yn creu gwrthrych
dosbarth newydd.

**gwrthrych dosbarth:**
Gwrthrych sy'n cynrychioli dosbarth — dyma ganlyniad diffiniad dosbarth.

**enghreifftiad:**
Y broses o greu gwrthrych sy'n perthyn i ddosbarth.

**enghraifft:**
Gwrthrych sy'n perthyn i ddosbarth.

**priodoledd:**
Newidyn sy'n gysylltiedig â gwrthrych, a elwir hefyd yn newidyn
enghraifft.

**diagram gwrthrych:**
Cynrychiolaeth graffigol o wrthrych, ei briodoleddau, a'u gwerthoedd.

**penodwr fformat:**
Mewn llinyn-f, mae penodwr fformat yn pennu sut mae gwerth yn cael ei
drosi'n llinyn.

**swyddogaeth bur:**
Swyddogaeth nad yw'n addasu ei pharamedrau nac yn cael unrhyw effaith
heblaw dychwelyd gwerth.

**arddull rhaglennu swyddogaethol:**
Ffordd o raglennu sy'n defnyddio swyddogaethau pur pryd bynnag y bo modd.

**prototeip a chlwt:**
Ffordd o ddatblygu rhaglenni drwy ddechrau gyda drafft bras ac ychwanegu
nodweddion a thrwsio namau yn raddol.

**datblygu dylunio-yn-gyntaf:**
Ffordd o ddatblygu rhaglenni gyda mwy o gynllunio gofalus na phrototeip a
chlwt.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Mae llawer o eirfa newydd yn y bennod hon. Gall sgwrs gyda chynorthwyydd rhithwir helpu i gadarnhau eich dealltwriaeth. Ystyriwch ofyn:

* "Beth yw'r gwahaniaeth rhwng dosbarth a math?"

* "Beth yw'r gwahaniaeth rhwng gwrthrych ac enghraifft?"

* "Beth yw'r gwahaniaeth rhwng newidyn a phriodoledd?"

* "Beth yw manteision ac anfanteision swyddogaethau pur o'u cymharu â
  swyddogaethau amhur?"

Gan ein bod newydd ddechrau gyda rhaglennu gwrthrych-gyfeiriadol, nid yw'r
cod yn y bennod hon yn idiomatig — nid dyma'r math o god y mae rhaglenwyr
profiadol yn ei ysgrifennu. Os gofynnwch i gynorthwyydd rhithwir am help
gyda'r ymarferion, mae'n debygol y gwelwch nodweddion nad ydym wedi'u
trafod eto. Yn benodol, mae'n debygol y gwelwch ddull o'r enw `__init__` a
ddefnyddir i gychwyn priodoleddau enghraifft.

Os yw'r nodweddion hyn yn gwneud synnwyr i chi, ewch ymlaen a'u defnyddio.
Ond os nad ydynt, byddwch yn amyneddgar — fe gyrhaeddwn yno'n fuan. Yn y
cyfamser, gweler a allwch ddatrys yr ymarferion canlynol gan ddefnyddio dim
ond y nodweddion rydym wedi'u trafod hyd yn hyn.

Hefyd, yn y bennod hon gwelsom un enghraifft o benodwr fformat. Am fwy o
wybodaeth, gofynnwch "Pa benodwyr fformat y gellir eu defnyddio mewn
llinyn-f Python?"

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `subtract_time` sy'n cymryd dau wrthrych
`Time` ac yn dychwelyd y cyfnod rhyngddynt mewn eiliadau — gan dybio mai
dau amser yr un diwrnod ydynt.

Dyma amlinelliad o'r swyddogaeth i'ch helpu ddechrau.

```python
def subtract_time(t1, t2):
    """Compute the difference between two times in seconds.
    
    >>> subtract_time(make_time(3, 2, 1), make_time(3, 2, 0))
    1
    >>> subtract_time(make_time(3, 2, 1), make_time(3, 0, 0))
    121
    >>> subtract_time(make_time(11, 12, 0), make_time(9, 40, 0))
    5520
    """
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)

run_doctests(subtract_time)
```

### Ymarfer

Ysgrifennwch swyddogaeth o'r enw `is_after` sy'n cymryd dau wrthrych `Time`
ac yn dychwelyd `True` os yw'r amser cyntaf yn hwyrach yn y dydd na'r ail, a
`False` fel arall.

Dyma amlinelliad o'r swyddogaeth i'ch helpu ddechrau.

```python
def is_after(t1, t2):
    """Checks whether `t1` is after `t2`.
    
    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 0))
    True
    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 1))
    False
    >>> is_after(make_time(11, 12, 0), make_time(9, 40, 0))
    True
    """
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio `doctest` i brofi eich swyddogaeth.

```python
run_doctests(is_after)
```

### Ymarfer

Dyma ddiffiniad ar gyfer dosbarth `Date` sy'n cynrychioli dyddiad — hynny
yw, blwyddyn, mis, a diwrnod o'r mis.

```python
class Date:
    """Represents a year, month, and day"""
```

1. Ysgrifennwch swyddogaeth o'r enw `make_date` sy'n cymryd `year`,
   `month`, a `day` fel paramedrau, yn gwneud gwrthrych `Date`, yn
   neilltuo'r paramedrau i briodoleddau, ac yn dychwelyd y gwrthrych
   newydd. Crëwch wrthrych sy'n cynrychioli Mehefin 22, 1933.

2. Ysgrifennwch swyddogaeth o'r enw `print_date` sy'n cymryd gwrthrych
   `Date`, yn defnyddio llinyn-f i fformatio'r priodoleddau, ac yn
   argraffu'r canlyniad. Os profwch ef gyda'r `Date` a grëoch, dylai'r
   canlyniad fod yn `1933-06-22`.

3. Ysgrifennwch swyddogaeth o'r enw `is_after` sy'n cymryd dau wrthrych
   `Date` fel paramedrau ac yn dychwelyd `True` os yw'r cyntaf yn dod ar ôl
   yr ail. Crëwch ail wrthrych sy'n cynrychioli Medi 17, 1933, a gwiriwch a
   yw'n dod ar ôl y gwrthrych cyntaf.

Awgrym: Efallai y gwelwch hi'n ddefnyddiol ysgrifennu swyddogaeth o'r enw
`date_to_tuple` sy'n cymryd gwrthrych `Date` ac yn dychwelyd tŵpl sy'n
cynnwys ei briodoleddau yn nhrefn blwyddyn, mis, diwrnod.

Gallwch ddefnyddio'r amlinelliad swyddogaeth hwn i ddechrau.

```python
def make_date(year, month, day):
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi `make_date`.

```python
birthday1 = make_date(1933, 6, 22)
```

```python
birthday2 = make_date(1933, 9, 17)
```

Gallwch ddefnyddio'r amlinelliad swyddogaeth hwn i ddechrau.

```python
def print_date(date):
    print('')
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghraifft hon i brofi `print_date`.

```python
print_date(birthday1)
```

Gallwch ddefnyddio'r amlinelliad swyddogaeth hwn i ddechrau.

```python
def is_after(date1, date2):
    return None
```

```python
# Ateb yma
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi `is_after`.

```python
is_after(birthday1, birthday2)  # should be False
```

```python
is_after(birthday2, birthday1)  # should be True
```


<a id="pennod-15"></a>

# 15. Dosbarthiadau a Dulliau

Mae Python yn **iaith wrthrych-gyfeiriadol** — hynny yw, mae'n
darparu nodweddion sy'n cefnogi rhaglennu gwrthrych-gyfeiriadol, sydd â'r
nodweddion diffiniol hyn:

* Mynegir y rhan fwyaf o'r cyfrifiant mewn termau gweithrediadau ar
  wrthrychau.

* Mae gwrthrychau'n aml yn cynrychioli pethau yn y byd go iawn, ac mae
  dulliau'n aml yn cyfateb i'r ffyrdd y mae pethau yn y byd go iawn yn
  rhyngweithio.

* Mae rhaglenni'n cynnwys diffiniadau dosbarth a dull.

Er enghraifft, yn y bennod flaenorol diffiniom ddosbarth `Time` sy'n
cyfateb i'r ffordd y mae pobl yn cofnodi amser y dydd, a diffiniom
swyddogaethau sy'n cyfateb i'r mathau o bethau y mae pobl yn eu gwneud
gydag amseroedd. Ond nid oedd cysylltiad eglur rhwng diffiniad y dosbarth
`Time` a'r diffiniadau swyddogaeth a ddilynodd. Gallwn wneud y cysylltiad
yn eglur drwy ailysgrifennu swyddogaeth fel **dull**, a ddiffinnir
y tu mewn i ddiffiniad dosbarth.

## Diffinio Dulliau

Yn y bennod flaenorol diffiniom ddosbarth o'r enw `Time` ac ysgrifennu
swyddogaeth o'r enw `print_time` sy'n dangos amser y dydd.

```python
class Time:
    """Represents the time of day."""

def print_time(time):
    s = f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}'
    print(s)
```

I wneud `print_time` yn ddull, y cyfan sydd angen i ni ei wneud yw symud y
diffiniad swyddogaeth y tu mewn i'r diffiniad dosbarth. Sylwch ar y newid
mewn mewnoliad.

Ar yr un pryd, byddwn yn newid enw'r paramedr o `time` i `self`. Nid yw'r
newid hwn yn angenrheidiol, ond mae'n gonfensiynol i baramedr cyntaf dull
gael ei enwi'n `self`.

```python
class Time:
    """Represents the time of day."""    

    def print_time(self):
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        print(s)
```

I alw'r dull hwn, mae'n rhaid i chi basio gwrthrych `Time` fel dadl. Dyma'r
swyddogaeth y byddwn yn ei defnyddio i wneud gwrthrych `Time`.

```python
def make_time(hour, minute, second):
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time
```

A dyma enghraifft `Time`.

```python
start = make_time(9, 40, 0)
```

Nawr mae dwy ffordd o alw `print_time`. Y ffordd gyntaf (a lleiaf
cyffredin) yw defnyddio cystrawen swyddogaeth.

```python
Time.print_time(start)
```

Yn y fersiwn hon, `Time` yw enw'r dosbarth, `print_time` yw enw'r dull, a
phasir `start` fel paramedr. Yr ail ffordd (a mwy idiomatig) yw defnyddio
cystrawen dull:

```python
start.print_time()
```

Yn y fersiwn hon, `start` yw'r gwrthrych y gelwir y dull arno, a elwir yn
**derbynnydd**, yn seiliedig ar yr analogi bod galw dull yn debyg i
anfon neges at wrthrych.

Waeth beth yw'r gystrawen, mae ymddygiad y dull yr un fath. Neilltuir y
derbynnydd i'r paramedr cyntaf, felly y tu mewn i'r dull, mae `self` yn
cyfeirio at yr un gwrthrych â `start`.

## Dull Arall

Dyma'r swyddogaeth `time_to_int` o'r bennod flaenorol.

```python
def time_to_int(time):
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds
```

A dyma fersiwn wedi'i hailysgrifennu fel dull.

```python
%%add_method_to Time

    def time_to_int(self):
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds
```

Mae'r llinell gyntaf yn defnyddio'r gorchymyn arbennig `add_method_to`,
sy'n ychwanegu dull at ddosbarth a ddiffiniwyd o'r blaen. Mae'r gorchymyn
hwn yn gweithio mewn llyfr nodiadau Jupyter, ond nid yw'n rhan o Python,
felly ni fydd yn gweithio mewn amgylcheddau eraill. Fel arfer, mae holl
ddulliau dosbarth y tu mewn i'r diffiniad dosbarth, felly fe'u diffinnir
ar yr un pryd â'r dosbarth. Ond ar gyfer y llyfr hwn, mae'n ddefnyddiol
diffinio un dull ar y tro.

Fel yn yr enghraifft flaenorol, mae'r diffiniad dull wedi'i fewnoli ac
mae enw'r paramedr yn `self`. Ar wahân i hynny, mae'r dull yr un fath â'r
swyddogaeth. Dyma sut rydym yn ei alw.

```python
start.time_to_int()
```

Mae'n gyffredin dweud ein bod yn "galw" swyddogaeth ac yn "galw" dull, ond
maent yn golygu'r un peth.

## Dulliau Statig

Fel enghraifft arall, gadewch i ni ystyried y swyddogaeth `int_to_time`.
Dyma'r fersiwn o'r bennod flaenorol.

```python
def int_to_time(seconds):
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)
```

Mae'r swyddogaeth hon yn cymryd `seconds` fel paramedr ac yn dychwelyd
gwrthrych `Time` newydd. Os trosom ef yn ddull o'r dosbarth `Time`, mae'n
rhaid i ni ei alw ar wrthrych `Time`. Ond os ydym yn ceisio creu gwrthrych
`Time` newydd, ar beth rydym i fod i'w alw?

Gallwn ddatrys y broblem iâr-ac-wy hon gan ddefnyddio **dull statig**,
sef dull nad yw'n gofyn am enghraifft o'r dosbarth i'w alw. Dyma sut
rydym yn ailysgrifennu'r swyddogaeth hon fel dull statig.

```python
%%add_method_to Time

    def int_to_time(seconds):
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return make_time(hour, minute, second)
```

Am ei fod yn ddull statig, nid oes ganddo `self` fel paramedr. I'w alw,
rydym yn defnyddio `Time`, sef y gwrthrych dosbarth.

```python
start = Time.int_to_time(34800)
```

Gwrthrych newydd sy'n cynrychioli 9:40 yw'r canlyniad.

```python
start.print_time()
```

Nawr ein bod gennym `Time.int_to_time`, gallwn ei defnyddio i ysgrifennu
`add_time` fel dull. Dyma'r swyddogaeth o'r bennod flaenorol.

```python
def add_time(time, hours, minutes, seconds):
    duration = make_time(hours, minutes, seconds)
    seconds = time_to_int(time) + time_to_int(duration)
    return int_to_time(seconds)
```

A dyma fersiwn wedi'i hailysgrifennu fel dull.

```python
%%add_method_to Time

    def add_time(self, hours, minutes, seconds):
        duration = make_time(hours, minutes, seconds)
        seconds = Time.time_to_int(self) + Time.time_to_int(duration)
        return Time.int_to_time(seconds)
```

Mae gan `add_time` `self` fel paramedr am nad yw'n ddull statig. Mae'n
ddull cyffredin — a elwir hefyd yn **dull enghraifft**. I'w alw,
mae angen enghraifft `Time` arnom.

```python
end = start.add_time(1, 32, 0)
end.print_time()
```

## Cymharu Gwrthrychau Time

Fel un enghraifft arall, gadewch i ni ysgrifennu `is_after` fel dull. Dyma'r
swyddogaeth `is_after`, sy'n ddatrysiad i ymarfer yn y bennod flaenorol.

```python
def is_after(t1, t2):
    return time_to_int(t1) > time_to_int(t2)
```

A dyma hi fel dull.

```python
%%add_method_to Time

    def is_after(self, other):
        return self.time_to_int() > other.time_to_int()
```

Am ein bod yn cymharu dau wrthrych, a'r paramedr cyntaf yn `self`, byddwn
yn galw'r ail baramedr yn `other`. I ddefnyddio'r dull hwn, mae'n rhaid i
ni ei alw ar un gwrthrych a phasio'r llall fel dadl.

```python
end.is_after(start)
```

Un peth braf am y gystrawen hon yw ei bod bron yn darllen fel cwestiwn,
"ydy `end` ar ôl `start`?"

## Y Dull `__str__`

Pan ysgrifennwch ddull, gallwch ddewis bron unrhyw enw a hoffech. Fodd
bynnag, mae gan rai enwau ystyron arbennig. Er enghraifft, os oes gan
wrthrych ddull o'r enw `__str__`, mae Python yn defnyddio'r dull hwnnw i
drosi'r gwrthrych yn llinyn. Er enghraifft, dyma ddull `__str__` ar gyfer
gwrthrych amser.

```python
%%add_method_to Time

    def __str__(self):
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        return s
```

Mae'r dull hwn yn debyg i `print_time`, o'r bennod flaenorol, ac eithrio ei
fod yn dychwelyd y llinyn yn hytrach na'i argraffu.

Gallwch alw'r dull hwn yn y ffordd arferol.

```python
end.__str__()
```

Ond gall Python hefyd ei alw ar eich rhan. Os defnyddiwch y swyddogaeth
gynhenid `str` i drosi gwrthrych `Time` yn llinyn, mae Python yn defnyddio'r
dull `__str__` yn nosbarth `Time`.

```python
str(end)
```

Ac mae'n gwneud yr un peth os argraffwch wrthrych `Time`.

```python
print(end)
```

Gelwir dulliau fel `__str__` yn **dull arbennig**. Gallwch eu
hadnabod am fod eu henwau'n dechrau ac yn gorffen gyda dau danlinell.

## Y Dull init

Y mwyaf arbennig o'r dulliau arbennig yw `__init__`, a elwir felly am ei
fod yn cychwyn priodoleddau gwrthrych newydd. Gallai dull `__init__` ar
gyfer y dosbarth `Time` edrych fel hyn:

```python
%%add_method_to Time

    def __init__(self, hour=0, minute=0, second=0):
        self.hour = hour
        self.minute = minute
        self.second = second
```

Nawr pan enghreifftiwn wrthrych `Time`, mae Python yn galw `__init__`, ac
yn pasio'r dadleuon ymlaen. Felly gallwn greu gwrthrych a chychwyn y
priodoleddau ar yr un pryd.

```python
time = Time(9, 40, 0)
print(time)
```

Yn yr enghraifft hon, mae'r paramedrau'n ddewisol, felly os galwch `Time`
heb ddadleuon, cewch y gwerthoedd rhagosodedig.

```python
time = Time()
print(time)
```

Os darparwch un ddadl, mae'n disodli `hour`:

```python
time = Time(9)
print(time)
```

Os darparwch ddwy ddadl, maent yn disodli `hour` a `minute`.

```python
time = Time(9, 45)
print(time)
```

Ac os darparwch dair dadl, maent yn disodli'r tri gwerth rhagosodedig.

Pan ysgrifennaf ddosbarth newydd, bron bob amser byddaf yn dechrau drwy
ysgrifennu `__init__`, sy'n ei gwneud hi'n haws creu gwrthrychau, ac
`__str__`, sy'n ddefnyddiol ar gyfer dadnamu.

## Gorlwytho Gweithredydd

Drwy ddiffinio dulliau arbennig eraill, gallwch nodi ymddygiad
gweithredyddion ar fathau a ddiffinnir gan raglenwyr. Er enghraifft, os
diffiniwch ddull o'r enw `__add__` ar gyfer y dosbarth `Time`, gallwch
ddefnyddio'r gweithredydd `+` ar wrthrychau Time.

Dyma ddull `__add__`.

```python
%%add_method_to Time

    def __add__(self, other):
        seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(seconds)
```

Gallwn ei defnyddio fel hyn.

```python
duration = Time(1, 32)
end = start + duration
print(end)
```

Mae llawer yn digwydd wrth i ni redeg y tair llinell hyn o god:

* Pan enghreifftiwn wrthrych `Time`, gelwir y dull `__init__`.

* Pan ddefnyddiwn y gweithredydd `+` gyda gwrthrych `Time`, gelwir ei
  ddull `__add__`.

* A phan argraffwn wrthrych `Time`, gelwir ei ddull `__str__`.

Gelwir newid ymddygiad gweithredydd fel ei fod yn gweithio â mathau a
ddiffinnir gan raglenwyr yn **gorlwytho gweithredydd**. Ar gyfer
pob gweithredydd, fel `+`, mae dull arbennig cyfatebol, fel `__add__`.

## Dadnamu

Mae gwrthrych `Time` yn ddilys os yw gwerthoedd `minute` a `second` rhwng
`0` a `60` — gan gynnwys `0` ond nid `60` — ac os yw `hour` yn bositif.
Hefyd, dylai `hour` a `minute` fod yn werthoedd cyfanrif, ond efallai y
caniatawn i `second` gael rhan ffracsiynol.

Gelwir gofynion fel y rhain yn **amod cyson**ion am y dylent fod
bob amser yn wir. I'w ddweud ffordd arall, os nad ydynt yn wir, mae
rhywbeth wedi mynd o'i le.

Gall ysgrifennu cod i wirio amodau cyson helpu i ganfod gwallau a
darganfod eu hachosion. Er enghraifft, efallai y bydd gennych ddull fel
`is_valid` sy'n cymryd gwrthrych Time ac yn dychwelyd `False` os yw'n torri
amod cyson.

```python
%%add_method_to Time

    def is_valid(self):
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute >= 60 or self.second >= 60:
            return False
        if not isinstance(self.hour, int):
            return False
        if not isinstance(self.minute, int):
            return False
        return True
```

Yna, ar ddechrau pob dull gallwch wirio'r dadleuon i wneud yn siŵr eu bod
yn ddilys.

```python
%%add_method_to Time

    def is_after(self, other):
        assert self.is_valid(), 'self is not a valid Time'
        assert other.is_valid(), 'other is not a valid Time'
        return self.time_to_int() > other.time_to_int()
```

Mae'r gosodiad `assert` yn gwerthuso'r mynegiad sy'n ei ddilyn. Os yw'r
canlyniad yn `True`, nid yw'n gwneud dim; os yw'r canlyniad yn `False`, mae'n
achosi `AssertionError`. Dyma enghraifft.

```python
duration = Time(minute=132)
print(duration)
```

```python
%%expect AssertionError

start.is_after(duration)
```

Mae gosodiadau `assert` yn ddefnyddiol am eu bod yn gwahaniaethu rhwng cod
sy'n ymdrin ag amodau normal a chod sy'n gwirio am wallau.

## Rhestr Termau'r Bennod

**iaith wrthrych-gyfeiriadol:**
Iaith sy'n darparu nodweddion i gefnogi rhaglennu gwrthrych-gyfeiriadol, yn
enwedig mathau a ddiffinnir gan ddefnyddwyr.

**dull:**
Swyddogaeth a ddiffinnir y tu mewn i ddiffiniad dosbarth ac a elwir ar
enghreifftiau'r dosbarth hwnnw.

**derbynnydd:**
Y gwrthrych y gelwir dull arno.

**dull statig:**
Dull y gellir ei alw heb wrthrych fel derbynnydd.

**dull enghraifft:**
Dull y mae'n rhaid ei alw gyda gwrthrych fel derbynnydd.

**dull arbennig:**
Dull sy'n newid y ffordd y mae gweithredyddion a rhai swyddogaethau'n
gweithio gyda gwrthrych.

**gorlwytho gweithredydd:**
Y broses o ddefnyddio dulliau arbennig i newid y ffordd y mae
gweithredyddion yn gweithio gyda mathau a ddiffinnir gan ddefnyddwyr.

**amod cyson:**
Amod a ddylai fod bob amser yn wir yn ystod cyflawniad rhaglen.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Am fwy o wybodaeth am ddulliau statig, gofynnwch i gynorthwyydd rhithwir:

* "Beth yw'r gwahaniaeth rhwng dull enghraifft a dull statig?"

* "Pam gelwir dulliau statig yn 'statig'?"

Os gofynnwch i gynorthwyydd rhithwir gynhyrchu dull statig, mae'n debygol y
bydd y canlyniad yn dechrau gyda `@staticmethod`, sef "addurnwr" sy'n nodi
mai dull statig ydyw. Nid yw addurnwyr wedi'u trafod yn y llyfr hwn, ond os
ydych yn chwilfrydig, gallwch ofyn i gynorthwyydd rhithwir am ragor o
wybodaeth.

Yn y bennod hon fe wnaethom ailysgrifennu sawl swyddogaeth fel dulliau. Mae
cynorthwywyr rhithwir yn gyffredinol yn dda am y math hwn o drawsnewidiad
cod. Fel enghraifft, gludwch y swyddogaeth ganlynol i gynorthwyydd rhithwir
a gofynnwch iddo, "Ailysgrifennwch y swyddogaeth hon fel dull o'r dosbarth
`Time`."

```python
def subtract_time(t1, t2):
    return time_to_int(t1) - time_to_int(t2)
```

### Ymarfer

Yn y bennod flaenorol, gofynnodd cyfres o ymarferion i chi ysgrifennu
dosbarth `Date` a sawl swyddogaeth sy'n gweithio gyda gwrthrychau `Date`.
Nawr gadewch i ni ymarfer ailysgrifennu'r swyddogaethau hynny fel dulliau.

1. Ysgrifennwch ddiffiniad ar gyfer dosbarth `Date` sy'n cynrychioli
   dyddiad — hynny yw, blwyddyn, mis, a diwrnod o'r mis.

2. Ysgrifennwch ddull `__init__` sy'n cymryd `year`, `month`, a `day` fel
   paramedrau ac yn neilltuo'r paramedrau i briodoleddau. Crëwch wrthrych
   sy'n cynrychioli Mehefin 22, 1933.

3. Ysgrifennwch ddull `__str__` sy'n defnyddio llinyn-f i fformatio'r
   priodoleddau ac yn dychwelyd y canlyniad. Os profwch ef gyda'r `Date` a
   grëoch, dylai'r canlyniad fod yn `1933-06-22`.

4. Ysgrifennwch ddull o'r enw `is_after` sy'n cymryd dau wrthrych `Date` ac
   yn dychwelyd `True` os yw'r cyntaf yn dod ar ôl yr ail. Crëwch ail
   wrthrych sy'n cynrychioli Medi 17, 1933, a gwiriwch a yw'n dod ar ôl y
   gwrthrych cyntaf.

Awgrym: Efallai y gwelwch hi'n ddefnyddiol ysgrifennu dull o'r enw
`to_tuple` sy'n dychwelyd tŵpl sy'n cynnwys priodoleddau gwrthrych `Date`
yn nhrefn blwyddyn-mis-diwrnod.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich datrysiad.

```python
birthday1 = Date(1933, 6, 22)
print(birthday1)
```

```python
birthday2 = Date(1933, 9, 17)
print(birthday2)
```

```python
birthday1.is_after(birthday2)  # should be False
```

```python
birthday2.is_after(birthday1)  # should be True
```


<a id="pennod-16"></a>

# 16. Dosbarthiadau a Gwrthrychau

Erbyn hyn rydym wedi diffinio dosbarthiadau a chreu gwrthrychau sy'n cynrychioli amser
y dydd a diwrnod y flwyddyn. Ac rydym wedi diffinio dulliau sy'n creu, yn newid, ac yn
perfformio cyfrifiadau â'r gwrthrychau hyn.

Yn y bennod hon byddwn yn parhau â'n taith drwy raglennu gwrthrych-gyfeiriadol (OOP)
drwy ddiffinio dosbarthiadau sy'n cynrychioli gwrthrychau geometrig, gan gynnwys
pwyntiau, llinellau, petryalau, a chylchoedd. Byddwn yn ysgrifennu dulliau sy'n creu
ac yn newid y gwrthrychau hyn, a byddwn yn defnyddio'r modiwl `jupyturtle` i'w tynnu.

Byddaf yn defnyddio'r dosbarthiadau hyn i ddangos pynciau OOP gan gynnwys hunaniaeth
a chyfwerthedd gwrthrychau, copïo bas a dwfn, a pholymorffiaeth.

## Creu Pwynt

Mewn graffeg cyfrifiadurol, mae lleoliad ar y sgrin yn aml yn cael ei gynrychioli
gan ddefnyddio pâr o gyfesurynnau mewn plân `x`-`y`. Yn ôl confensiwn, mae'r pwynt
`(0, 0)` fel arfer yn cynrychioli cornel chwith-uchaf y sgrin, ac mae `(x, y)` yn
cynrychioli'r pwynt `x` uned i'r dde a `y` uned i lawr o'r tarddbwynt. O'i gymharu
â'r system gyfesurynnau Gartesaidd y gallech fod wedi'i gweld mewn dosbarth mathemateg,
mae'r echelin `y` wyneb i waered.

Mae sawl ffordd y gallem gynrychioli pwynt yn Python:

* Gallwn storio'r cyfesurynnau ar wahân mewn dau newidyn, `x` ac `y`.

* Gallwn storio'r cyfesurynnau fel elfennau mewn rhestr neu dŵpl.

* Gallwn greu math newydd i gynrychioli pwyntiau fel gwrthrychau.

Mewn rhaglennu gwrthrych-gyfeiriadol, byddai'n fwyaf idiomatig creu math newydd.
I wneud hynny, byddwn yn dechrau gyda diffiniad dosbarth ar gyfer `Point`.

```python
class Point:
    """Represents a point in 2-D space."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f'Point({self.x}, {self.y})'
```

Mae'r dull `__init__` yn cymryd y cyfesurynnau fel paramedrau ac yn eu neilltuo i'r
priodoleddau `x` ac `y`. Mae'r dull `__str__` yn dychwelyd cynrychiolaeth llinynnol
o'r `Point`.

Nawr gallwn enghreifftio ac arddangos gwrthrych `Point` fel hyn.

```python
start = Point(0, 0)
print(start)
```

Yn gyffredinol, mae mathau a ddiffinnir gan raglenwyr yn newidiadwy, felly gallwn
ysgrifennu dull fel `translate` sy'n cymryd dau rif, `dx` a `dy`, ac yn eu hychwanegu
at y priodoleddau `x` ac `y`.

```python
%%add_method_to Point

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy
```

Mae'r swyddogaeth hon yn trosi'r `Point` o un lleoliad yn y plân i'r llall. Os nad
ydym am newid `Point` sy'n bodoli'n barod, gallwn ddefnyddio `copy` i gopïo'r
gwrthrych gwreiddiol ac yna newid y copi.

```python
from copy import copy

end1 = copy(start)
end1.translate(300, 0)
print(end1)
```

Gallwn amgáu'r camau hynny mewn dull arall o'r enw `translated`.

```python
%%add_method_to Point

    def translated(self, dx=0, dy=0):
        point = copy(self)
        point.translate(dx, dy)
        return point
```

Yn yr un modd ag y mae'r dull `sort` yn newid rhestr a'r swyddogaeth `sorted` yn
creu rhestr newydd, mae gennym nawr ddull `translate` sy'n newid `Point` a dull
`translated` sy'n creu un newydd.

Dyma enghraifft:

```python
end2 = start.translated(0, 150)
print(end2)
```

Yn yr adran nesaf, byddwn yn defnyddio'r pwyntiau hyn i ddiffinio a thynnu llinell.

## Creu Llinell

Nawr gadewch i ni ddiffinio dosbarth sy'n cynrychioli'r llinell segment rhwng dau
bwynt. Fel arfer, byddwn yn dechrau gyda dull `__init__` a dull `__str__`.

```python
class Line:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        
    def __str__(self):
        return f'Line({self.p1}, {self.p2})'
```

Gyda'r ddau ddull hynny, gallwn enghreifftio ac arddangos gwrthrych `Line` y byddwn
yn ei defnyddio i gynrychioli'r echelin `x`.

```python
line1 = Line(start, end1)
print(line1)
```

Pan alwn `print` a phasio `line` fel paramedr, mae `print` yn galw `__str__` ar
`line`. Mae'r dull `__str__` yn defnyddio llinyn-f i greu cynrychiolaeth llinynnol
o'r `line`.

Mae'r llinyn-f yn cynnwys dau fynegiad mewn bachau cyrliog, `self.p1` a `self.p2`.
Pan werthuso'r mynegiadau hynny, gwrthrychau `Point` yw'r canlyniadau. Yna, pan
drosir y rheiny'n llinynnau, caiff y dull `__str__` o ddosbarth `Point` ei alw.

Dyna pam, pan arddangoswn `Line`, mae'r canlyniad yn cynnwys cynrychiolaethau
llinynnol y gwrthrychau `Point`.

Mae cynrychiolaethau llinynnol a diagramau gwrthrych yn ddefnyddiol ar gyfer
dadnamu, ond pwrpas yr enghraifft hon yw cynhyrchu graffeg, nid testun! Felly
byddwn yn defnyddio'r modiwl `jupyturtle` i dynnu llinellau ar y sgrin.

Fel y gwnaethom ym [Mhennod 4](#section_turtle_module), byddwn yn defnyddio
`make_turtle` i greu gwrthrych `Turtle` a chynfas bach lle gall dynnu lluniau.
I dynnu llinellau, byddwn yn defnyddio dwy swyddogaeth newydd o'r modiwl
`jupyturtle`:

* `jumpto`, sy'n cymryd dau gyfesuryn ac yn symud y `Turtle` i'r lleoliad a roddir
  heb dynnu llinell, a

* `moveto`, sy'n symud y `Turtle` o'i leoliad presennol i'r lleoliad a roddir, ac
  yn tynnu segment llinell rhyngddynt.

Dyma sut rydym yn eu mewnforio.

```python
from jupyturtle import make_turtle, jumpto, moveto
```

A dyma ddull sy'n tynnu `Line`.

```python
%%add_method_to Line

    def draw(self):
        jumpto(self.p1.x, self.p1.y)
        moveto(self.p2.x, self.p2.y)
```

I ddangos sut y caiff ei defnyddio, byddaf yn creu ail linell sy'n cynrychioli'r
echelin `y`.

```python
line2 = Line(start, end2)
print(line2)
```

Ac yna tynnu'r echelinau.

```python
make_turtle()
line1.draw()
line2.draw()
```

Wrth i ni ddiffinio a thynnu rhagor o wrthrychau, byddwn yn defnyddio'r llinellau
hyn eto. Ond yn gyntaf gadewch i ni siarad am gyfwerthedd a hunaniaeth gwrthrychau.

## Cyfwerthedd a Hunaniaeth

Tybiwch ein bod yn creu dau bwynt â'r un cyfesurynnau.

```python
p1 = Point(200, 100)
p2 = Point(200, 100)
```

Os defnyddiwn y gweithredydd `==` i'w cymharu, cawn yr ymddygiad rhagosodedig ar
gyfer mathau a ddiffinnir gan raglenwyr — mae'r canlyniad yn `True` dim ond os
ydynt yn un gwrthrych, nad ydynt.

```python
p1 == p2
```

Os ydym am newid yr ymddygiad hwnnw, gallwn ddarparu dull arbennig o'r enw
`__eq__` sy'n diffinio beth mae'n ei olygu i ddau wrthrych `Point` fod yn
gyfwerth.

```python
%%add_method_to Point

def __eq__(self, other):
    return (self.x == other.x) and (self.y == other.y)
```

Mae'r diffiniad hwn yn ystyried dau `Point` yn gyfwerth os yw eu priodoleddau'n
gyfwerth. Nawr pan ddefnyddiwn y gweithredydd `==`, mae'n galw'r dull `__eq__`,
sy'n dynodi bod `p1` a `p2` yn cael eu hystyried yn gyfwerth.

```python
p1 == p2
```

Ond mae'r gweithredydd `is` yn dal i ddynodi eu bod yn wrthrychau gwahanol.

```python
p1 is p2
```

Nid yw'n bosib disodli'r gweithredydd `is` — mae bob amser yn gwirio a yw'r
gwrthrychau'n unfath. Ond ar gyfer mathau a ddiffinnir gan raglenwyr, gallwch
ddisodli'r gweithredydd `==` fel ei fod yn gwirio a yw'r gwrthrychau'n gyfwerth.
A gallwch ddiffinio beth mae cyfwerth yn ei olygu.

## Creu Petryal

Nawr gadewch i ni ddiffinio dosbarth sy'n cynrychioli ac yn tynnu petryalau. I
gadw pethau'n syml, byddwn yn tybio bod y petryalau naill ai'n fertigol neu'n
llorweddol, ddim ar ongl. Pa briodoleddau ydych chi'n meddwl y dylem eu defnyddio
i nodi lleoliad a maint petryal?

Mae o leiaf dau bosibilrwydd:

* Gallech nodi lled a uchder y petryal a lleoliad un gornel.

* Gallech nodi dwy gornel sy'n gwrthwynebu ei gilydd.

Ar hyn o bryd mae'n anodd dweud a yw'r naill yn well na'r llall, felly gadewch
i ni weithredu'r cyntaf. Dyma'r diffiniad dosbarth.

```python
class Rectangle:
    """Represents a rectangle. 

    attributes: width, height, corner.
    """
    def __init__(self, width, height, corner):
        self.width = width
        self.height = height
        self.corner = corner
        
    def __str__(self):
        return f'Rectangle({self.width}, {self.height}, {self.corner})'
```

Fel arfer, mae'r dull `__init__` yn neilltuo'r paramedrau i briodoleddau ac mae'r
`__str__` yn dychwelyd cynrychiolaeth llinynnol o'r gwrthrych. Nawr gallwn
enghreifftio gwrthrych `Rectangle`, gan ddefnyddio `Point` fel lleoliad y gornel
chwith-uchaf.

```python
corner = Point(30, 20)
box1 = Rectangle(100, 50, corner)
print(box1)
```

I dynnu petryal, byddwn yn defnyddio'r dull canlynol i wneud pedwar gwrthrych
`Point` sy'n cynrychioli'r corneli.

```python
%%add_method_to Rectangle

    def make_points(self):
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4
```

Yna byddwn yn gwneud pedwar gwrthrych `Line` i gynrychioli'r ochrau.

```python
%%add_method_to Rectangle

    def make_lines(self):
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)
```

Yna byddwn yn tynnu'r ochrau.

```python
%%add_method_to Rectangle

    def draw(self):
        lines = self.make_lines()
        for line in lines:
            line.draw()
```

Dyma enghraifft.

```python
make_turtle()
line1.draw()
line2.draw()
box1.draw()
```

Mae'r ffigur yn cynnwys dwy linell i gynrychioli'r echelinau.

## Newid Petryalau

Nawr gadewch i ni ystyried dau ddull sy'n newid petryalau, `grow` a `translate`.
Fe welwn fod `grow` yn gweithio fel y disgwyliwyd, ond mae gan `translate` nam
cynnil. Gwelwch a allwch ei ddarganfod cyn i mi egluro.

Mae `grow` yn cymryd dau rif, `dwidth` a `dheight`, ac yn eu hychwanegu at
briodoleddau `width` a `height` y petryal.

```python
%%add_method_to Rectangle

    def grow(self, dwidth, dheight):
        self.width += dwidth
        self.height += dheight
```

Dyma enghraifft sy'n dangos yr effaith drwy wneud copi o `box1` a galw `grow`
ar y copi.

```python
box2 = copy(box1)
box2.grow(60, 40)
print(box2)
```

Os tynnwn `box1` a `box2`, gallwn gadarnhau bod `grow` yn gweithio fel y
disgwyliwyd.

```python
make_turtle()
line1.draw()
line2.draw()
box1.draw()
box2.draw()
```

Nawr gadewch i ni weld am `translate`. Mae'n cymryd dau rif, `dx` a `dy`, ac yn
symud y petryal y pellteroedd a roddir yn y cyfeiriadau `x` ac `y`.

```python
%%add_method_to Rectangle

    def translate(self, dx, dy):
        self.corner.translate(dx, dy)
```

I ddangos yr effaith, byddwn yn trosi `box2` i'r dde ac i lawr.

```python
box2.translate(30, 20)
print(box2)
```

Nawr gadewch i ni weld beth sy'n digwydd os tynnwn `box1` a `box2` eto.

```python
make_turtle()
line1.draw()
line2.draw()
box1.draw()
box2.draw()
```

Mae'n edrych fel bod y ddau betryal wedi symud, nad yw'n yr hyn a fwriadwyd!
Mae'r adran nesaf yn egluro beth aeth o'i le.

## Copi Dwfn

Pan ddefnyddiwn `copy` i ddyblygu `box1`, mae'n copïo'r gwrthrych `Rectangle`
ond nid y gwrthrych `Point` y mae'n ei gynnwys. Felly mae `box1` a `box2` yn
wrthrychau gwahanol, fel y bwriadwyd.

```python
box1 is box2
```

Ond mae eu priodoleddau `corner` yn cyfeirio at yr un gwrthrych.

```python
box1.corner is box2.corner
```

Yr hyn y mae `copy` yn ei wneud a elwir yn **copi bas** am ei fod yn
copïo'r gwrthrych ond nid y gwrthrychau y mae'n eu cynnwys. O ganlyniad, nid
yw newid `width` neu `height` un `Rectangle` yn effeithio ar y llall, ond mae
newid priodoleddau'r `Point` a rennir yn effeithio ar y ddau! Mae'r ymddygiad
hwn yn ddryslyd ac yn dueddol o wallau.

Yn ffodus, mae'r modiwl `copy` yn darparu swyddogaeth arall, o'r enw `deepcopy`,
sy'n copïo nid yn unig y gwrthrych ond hefyd y gwrthrychau y mae'n cyfeirio
atynt, a'r gwrthrychau y *maent hwy* yn cyfeirio atynt, ac yn y blaen. Gelwir y
weithred hon yn **copi dwfn**.

I ddangos, gadewch i ni ddechrau gyda `Rectangle` newydd sy'n cynnwys `Point`
newydd.

```python
corner = Point(20, 20)
box3 = Rectangle(100, 50, corner)
print(box3)
```

A byddwn yn gwneud copi dwfn.

```python
from copy import deepcopy

box4 = deepcopy(box3)
```

Gallwn gadarnhau bod y ddau wrthrych `Rectangle` yn cyfeirio at wrthrychau
`Point` gwahanol.

```python
box3.corner is box4.corner
```

Am fod `box3` a `box4` yn wrthrychau cwbl ar wahân, gallwn newid un heb
effeithio ar y llall. I ddangos, byddwn yn symud `box3` ac yn tyfu `box4`.

```python
box3.translate(50, 30)
box4.grow(100, 60)
```

A gallwn gadarnhau bod yr effaith fel y disgwylir.

```python
make_turtle()
line1.draw()
line2.draw()
box3.draw()
box4.draw()
```

## Polymorffiaeth

Yn yr enghraifft flaenorol, galwom y dull `draw` ar ddau wrthrych `Line` a dau
wrthrych `Rectangle`. Gallwn wneud yr un peth yn fwy cryno drwy wneud rhestr o
wrthrychau.

```python
shapes = [line1, line2, box3, box4]
```

Mae elfennau'r rhestr hon yn fathau gwahanol, ond maent i gyd yn darparu dull
`draw`, felly gallwn ddolennu drwy'r rhestr a galw `draw` ar bob un.

```python
make_turtle()

for shape in shapes:
    shape.draw()
```

Y tro cyntaf a'r ail dro drwy'r ddolen, mae `shape` yn cyfeirio at wrthrych
`Line`, felly pan elwir `draw`, y dull sy'n rhedeg yw'r un a ddiffinnir yn
nosbarth `Line`.

Y trydydd a'r pedwerydd tro drwy'r ddolen, mae `shape` yn cyfeirio at wrthrych
`Rectangle`, felly pan elwir `draw`, y dull sy'n rhedeg yw'r un a ddiffinnir yn
nosbarth `Rectangle`.

Mewn ystyr, mae pob gwrthrych yn gwybod sut i'w dynnu ei hun. Gelwir y nodwedd
hon yn **polymorffiaeth**. Daw'r gair o wreiddiau Groegaidd sy'n golygu
"llawer siâp". Mewn rhaglennu gwrthrych-gyfeiriadol, polymorffiaeth yw'r gallu
i wahanol fathau ddarparu'r un dulliau, sy'n ei gwneud hi'n bosib perfformio
llawer o gyfrifiadau — fel tynnu siapiau — drwy alw'r un dull ar fathau
gwahanol o wrthrychau.

Fel ymarfer ar ddiwedd y bennod hon, byddwch yn diffinio dosbarth newydd sy'n
cynrychioli cylch ac yn darparu dull `draw`. Yna gallwch ddefnyddio
polymorffiaeth i dynnu llinellau, petryalau, a chylchoedd.

## Dadnamu

Yn y bennod hon, fe gawsom nam cynnil a ddigwyddodd am ein bod wedi creu
`Point` a rennid gan ddau wrthrych `Rectangle`, ac yna fe wnaethom newid y
`Point`. Yn gyffredinol, mae dwy ffordd o osgoi problemau fel hyn: gallwch
osgoi rhannu gwrthrychau neu gallwch osgoi eu newid.

I osgoi rhannu gwrthrychau, gallwch ddefnyddio copi dwfn, fel y gwnaethom yn y
bennod hon.

I osgoi newid gwrthrychau, ystyriwch ddisodli swyddogaethau amhur fel
`translate` â swyddogaethau pur fel `translated`. Er enghraifft, dyma fersiwn
o `translated` sy'n creu `Point` newydd ac na fydd byth yn newid ei
briodoleddau.

```python
    def translated(self, dx=0, dy=0):
        x = self.x + dx
        y = self.y + dy
        return Point(x, y)
```

Mae Python yn darparu nodweddion sy'n ei gwneud hi'n haws osgoi newid
gwrthrychau. Maent y tu hwnt i gwmpas y llyfr hwn, ond os ydych yn chwilfrydig,
gofynnwch i gynorthwyydd rhithwir, "Sut rwy'n gwneud gwrthrych Python yn
anghyfnewidiol?"

Mae creu gwrthrych newydd yn cymryd mwy o amser na newid un sy'n bodoli'n
barod, ond anaml y mae'r gwahaniaeth yn bwysig yn ymarferol. Mae rhaglenni
sy'n osgoi gwrthrychau a rennir a swyddogaethau amhur yn aml yn haws eu
datblygu, eu profi, a'u dadnamu — a'r math gorau o ddadnamu yw'r math nad oes
rhaid i chi ei wneud.

## Rhestr Termau'r Bennod

**copi bas:**
Gweithrediad copïo nad yw'n copïo gwrthrychau nythol.

**copi dwfn:**
Gweithrediad copïo sydd hefyd yn copïo gwrthrychau nythol.

**polymorffiaeth:**
Gallu dull neu weithredydd i weithio gyda sawl math o wrthrych.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Ar gyfer yr holl ymarferion canlynol, ystyriwch ofyn i gynorthwyydd rhithwir
am gymorth. Os gwnewch hynny, byddwch am gynnwys y diffiniadau dosbarth ar
gyfer `Point`, `Line`, a `Rectangle` fel rhan o'r cais — fel arall bydd y
cynorthwyydd rhithwir yn dyfalu am eu priodoleddau a'u swyddogaethau, ac ni
fydd y cod y mae'n ei gynhyrchu'n gweithio.

### Ymarfer

Ysgrifennwch ddull `__eq__` ar gyfer dosbarth `Line` sy'n dychwelyd `True` os
yw'r gwrthrychau `Line` yn cyfeirio at wrthrychau `Point` sy'n gyfwerth, mewn
unrhyw drefn.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to Line

def __eq__(self, other):
    return None
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau hyn i brofi eich cod.

```python
start1 = Point(0, 0)
start2 = Point(0, 0)
end = Point(200, 100)
```

Dylai'r enghraifft hon fod yn `True` am fod y gwrthrychau `Line` yn cyfeirio
at wrthrychau `Point` sy'n gyfwerth, yn yr un drefn.

```python
line_a = Line(start1, end)
line_b = Line(start2, end)
line_a == line_b    # should be True
```

Dylai'r enghraifft hon fod yn `True` am fod y gwrthrychau `Line` yn cyfeirio
at wrthrychau `Point` sy'n gyfwerth, mewn trefn wrthdro.

```python
line_c = Line(end, start1)
line_a == line_c     # should be True
```

Dylai cyfwerthedd fod bob amser yn drosglwyddadwy — hynny yw, os yw `line_a`
a `line_b` yn gyfwerth, ac mae `line_a` a `line_c` yn gyfwerth, dylai `line_b`
a `line_c` hefyd fod yn gyfwerth.

```python
line_b == line_c     # should be True
```

Dylai'r enghraifft hon fod yn `False` am nad yw'r gwrthrychau `Line` yn
cyfeirio at wrthrychau `Point` sy'n gyfwerth.

```python
line_d = Line(start1, start2)
line_a == line_d    # should be False
```

### Ymarfer

Ysgrifennwch ddull `Line` o'r enw `midpoint` sy'n cyfrifo canolbwynt segment
llinell ac yn dychwelyd y canlyniad fel gwrthrych `Point`.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to Line

    def midpoint(self):
        return Point(0, 0)
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghreifftiau canlynol i brofi eich cod a thynnu'r
canlyniad.

```python
start = Point(0, 0)
end1 = Point(300, 0)
end2 = Point(0, 150)
line1 = Line(start, end1)
line2 = Line(start, end2)
```

```python
mid1 = line1.midpoint()
print(mid1)
```

```python
mid2 = line2.midpoint()
print(mid2)
```

```python
line3 = Line(mid1, mid2)
```

```python
make_turtle()

for shape in [line1, line2, line3]:
    shape.draw()
```

### Ymarfer

Ysgrifennwch ddull `Rectangle` o'r enw `midpoint` sy'n canfod y pwynt yng
nghanol petryal ac yn dychwelyd y canlyniad fel gwrthrych `Point`.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to Rectangle

    def midpoint(self):
        return Point(0, 0)
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghraifft ganlynol i brofi eich cod.

```python
corner = Point(30, 20)
rectangle = Rectangle(100, 80, corner)
```

```python
mid = rectangle.midpoint()
print(mid)
```

```python
diagonal = Line(corner, mid)
```

```python
make_turtle()

for shape in [line1, line2, rectangle, diagonal]:
    shape.draw()
```

### Ymarfer

Ysgrifennwch ddull `Rectangle` o'r enw `make_cross` sydd:

1. Yn defnyddio `make_lines` i gael rhestr o wrthrychau `Line` sy'n
   cynrychioli pedair ochr y petryal.

2. Yn cyfrifo canolbwyntiau'r pedair llinell.

3. Yn gwneud ac yn dychwelyd rhestr o ddau wrthrych `Line` sy'n cynrychioli
   llinellau sy'n cysylltu canolbwyntiau sy'n gwrthwynebu ei gilydd, gan
   ffurfio croes drwy ganol y petryal.

Gallwch ddefnyddio'r amlinelliad hwn i ddechrau.

```python
%%add_method_to Rectangle

    def make_diagonals(self):
        return []
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghraifft ganlynol i brofi eich cod.

```python
corner = Point(30, 20)
rectangle = Rectangle(100, 80, corner)
```

```python
lines = rectangle.make_cross()
```

```python
make_turtle()

rectangle.draw()
for line in lines:
    line.draw()
```

### Ymarfer

Ysgrifennwch ddiffiniad ar gyfer dosbarth o'r enw `Circle` â phriodoleddau
`center` a `radius`, lle mae `center` yn wrthrych Point ac mae `radius` yn
rif. Cynhwyswch ddulliau arbennig `__init__` a `__str__`, a dull o'r enw
`draw` sy'n defnyddio swyddogaethau `jupyturtle` i dynnu'r cylch.

Gallwch ddefnyddio'r swyddogaeth ganlynol, sy'n fersiwn o'r swyddogaeth
`circle` a ysgrifennom ym Mhennod 4.

```python
from jupyturtle import make_turtle, forward, left, right
import math
    
def draw_circle(radius):
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    angle = 360 / n
    left(angle / 2)
    for i in range(n):
        forward(length)
        left(angle)
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghraifft ganlynol i brofi eich cod. Byddwn yn dechrau
gyda `Rectangle` sgwâr â lled a uchder `100`.

```python
corner = Point(20, 20)
rectangle = Rectangle(100, 100, corner)
```

Dylai'r cod canlynol greu `Circle` sy'n ffitio y tu mewn i'r sgwâr.

```python
center = rectangle.midpoint()
radius = rectangle.height / 2

circle = Circle(center, radius)
print(circle)
```

Os aeth popeth yn iawn, dylai'r cod canlynol dynnu'r cylch y tu mewn i'r
sgwâr (yn cyffwrdd ar bob un o'r pedair ochr).

```python
make_turtle(delay=0.01)

rectangle.draw()
circle.draw()
```


<a id="pennod-17"></a>

# 17. Etifeddiaeth

Y nodwedd iaith sydd amlaf yn gysylltiedig â rhaglennu gwrthrych-gyfeiriadol yw
**etifeddiaeth**. Etifeddiaeth yw'r gallu i ddiffinio dosbarth newydd sy'n
fersiwn wedi'i newid o ddosbarth sy'n bodoli'n barod. Yn y bennod hon rwy'n dangos
etifeddiaeth gan ddefnyddio dosbarthiadau sy'n cynrychioli cardiau chwarae, pacynnau o
gardiau, a dwylo pocer. Os nad ydych yn chwarae pocer, peidiwch â phoeni — fe ddywedaf
wrthych beth sydd angen i chi ei wybod.

## Cynrychioli Cardiau

Mae 52 o gardiau chwarae mewn pac safonol — mae pob un ohonynt yn perthyn i un o bedwar
siwt ac un o dri rheng ar ddeg. Y siwtiau yw Spades, Hearts, Diamonds, a Clubs. Y
rhengoedd yw Ace, 2, 3, 4, 5, 6, 7, 8, 9, 10, Jack, Queen, a King. Yn dibynnu ar ba gêm
rydych yn ei chwarae, gall Ace fod yn uwch na King neu'n is na 2.

Os ydym am ddiffinio gwrthrych newydd i gynrychioli cerdyn chwarae, mae'n amlwg beth
ddylai'r priodoleddau fod: `rank` a `suit`. Mae'n llai amlwg pa fath ddylai'r
priodoleddau fod. Un posibilrwydd yw defnyddio llinynnau fel `'Spade'` ar gyfer siwtiau
a `'Queen'` ar gyfer rhengoedd. Problem gyda'r sylweddoliad hwn fyddai na fyddai'n hawdd
cymharu cardiau i weld p'un oedd â rheng neu siwt uwch.

Dewis arall yw defnyddio cyfanrifau i **amgodio** y rhengoedd a'r siwtiau. Yn y
cyd-destun hwn, mae "amgodio" yn golygu ein bod yn mynd i ddiffinio mapio rhwng rhifau a
siwtiau, neu rhwng rhifau a rhengoedd. Nid yw'r math hwn o amgodio i fod yn gyfrinach
(byddai hynny'n "amgryptio").

Er enghraifft, mae'r tabl hwn yn dangos y siwtiau a'r codau cyfanrif cyfatebol:

| Siwt | Cod |
| --- | --- |
|  Spades     |   3  |
|  Hearts     |   2  |
|  Diamonds   |   1  |
|  Clubs      |   0  |

Gyda'r amgodiad hwn, gallwn gymharu siwtiau drwy gymharu eu codau.

I amgodio'r rhengoedd, byddwn yn defnyddio'r cyfanrif `2` i gynrychioli'r rheng `2`,
`3` i gynrychioli `3`, ac yn y blaen hyd at `10`. Mae'r tabl canlynol yn dangos y codau
ar gyfer y cardiau wyneb.

| Rheng | Cod |
| --- | --- |
|  Jack     |   11  |
|  Queen   |   12  |
|  King      |   13  |

A gallwn ddefnyddio naill ai `1` neu `14` i gynrychioli Ace, yn dibynnu a ydym am iddo
gael ei ystyried yn is neu'n uwch na'r rhengoedd eraill.

I gynrychioli'r amgodiadau hyn, byddwn yn defnyddio dwy restr o linynnau, un â enwau'r
siwtiau a'r llall ag enwau'r rhengoedd.

Dyma ddiffiniad ar gyfer dosbarth sy'n cynrychioli cerdyn chwarae, gyda'r rhestrau
llinynnau hyn fel **newidyn dosbarth**ion, sef newidynnau a ddiffinnir y tu
mewn i ddiffiniad dosbarth, ond nid y tu mewn i ddull.

```python
class Card:
    """Represents a standard playing card."""

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7', 
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
```

Mae elfen gyntaf `rank_names` yn `None` am nad oes cerdyn â rheng sero. Drwy gynnwys
`None` fel lle-gadwydd, cawn restr â'r briodwedd braf bod y mynegai `2` yn mapio i'r
llinyn `'2'`, ac yn y blaen.

Mae newidynnau dosbarth yn gysylltiedig â'r dosbarth, yn hytrach nag ag enghraifft o'r
dosbarth, felly gallwn eu cyrchu fel hyn.

```python
Card.suit_names
```

Gallwn ddefnyddio `suit_names` i chwilio am siwt a chael y llinyn cyfatebol.

```python
Card.suit_names[0]
```

A `rank_names` i chwilio am reng.

```python
Card.rank_names[11]
```

## Priodoleddau Cerdyn

Dyma ddull `__init__` ar gyfer y dosbarth `Card` — mae'n cymryd `suit` a `rank` fel
paramedrau ac yn eu neilltuo i briodoleddau â'r un enwau.

```python
%%add_method_to Card

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
```

Nawr gallwn greu gwrthrych `Card` fel hyn.

```python
queen = Card(1, 12)
```

Gallwn ddefnyddio'r enghraifft newydd i gyrchu'r priodoleddau.

```python
queen.suit, queen.rank
```

Mae hefyd yn gyfreithlon defnyddio'r enghraifft i gyrchu'r newidynnau dosbarth.

```python
queen.suit_names
```

Ond os defnyddiwch y dosbarth, mae'n gliriach mai newidynnau dosbarth ydynt, nid
priodoleddau.

## Argraffu Cardiau

Dyma ddull `__str__` ar gyfer gwrthrychau `Card`.

```python
%%add_method_to Card

    def __str__(self):
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}' 
```

Pan argraffwn `Card`, mae Python yn galw'r dull `__str__` i gael cynrychiolaeth
ddarllenadwy o'r cerdyn.

```python
print(queen)
```

Mae'r canlynol yn ddiagram o wrthrych dosbarth `Card` a'r enghraifft Card. Mae `Card`
yn wrthrych dosbarth, felly `type` yw ei fath. Mae `queen` yn enghraifft o `Card`,
felly `Card` yw ei fath. I arbed lle, ni thynnais gynnwys `suit_names` a `rank_names`.

```python
from diagram import Binding, Value, Frame, Stack

bindings = [Binding(Value(name), draw_value=False)
            for name in ['suit_names', 'rank_names']]
    
frame1 = Frame(bindings, name='type', dy=-0.5, offsetx=0.77)
binding1 = Binding(Value('Card'), frame1)

bindings = [Binding(Value(name), Value(value))
            for name, value in zip(['suit', 'rank'], [1, 11])]
    
frame2 = Frame(bindings, name='Card', dy=-0.3, offsetx=0.33)
binding2 = Binding(Value('queen'), frame2)

stack = Stack([binding1, binding2], dy=-1.2)
```

```python
from diagram import diagram, Bbox, make_list, adjust

width, height, x, y = [2.11, 2.14, 0.35, 1.76]
ax = diagram(width, height)
bbox = stack.draw(ax, x, y)

value = make_list([])
bbox2 = value.draw(ax, x+1.66, y)

value = make_list([])
bbox3 = value.draw(ax, x+1.66, y-0.5)

bbox = Bbox.union([bbox, bbox2, bbox3])
#adjust(x, y, bbox)
```

Mae gan bob enghraifft `Card` ei phriodoleddau `suit` a `rank` ei hun, ond dim ond un
gwrthrych dosbarth `Card` sy'n bodoli, ac dim ond un copi o'r newidynnau dosbarth
`suit_names` a `rank_names`.

## Cymharu Cardiau

Tybiwch ein bod yn creu ail wrthrych `Card` â'r un siwt a rheng.

```python
queen2 = Card(1, 12)
print(queen2)
```

Os defnyddiwn y gweithredydd `==` i'w cymharu, mae'n gwirio a yw `queen` a `queen2` yn
cyfeirio at yr un gwrthrych.

```python
queen == queen2
```

Nid ydynt, felly mae'n dychwelyd `False`. Gallwn newid yr ymddygiad hwn drwy ddiffinio'r
dull arbennig `__eq__`.

```python
%%add_method_to Card

    def __eq__(self, other):
        return self.suit == other.suit and self.rank == other.rank
```

Mae `__eq__` yn cymryd dau wrthrych `Card` fel paramedrau ac yn dychwelyd `True` os
oes ganddynt yr un siwt a rheng, hyd yn oed os nad ydynt yr un gwrthrych. Mewn geiriau
eraill, mae'n gwirio a ydynt yn gyfwerth, hyd yn oed os nad ydynt yn unfath.

Pan ddefnyddiwn y gweithredydd `==` gyda gwrthrychau `Card`, mae Python yn galw'r dull
`__eq__`.

```python
queen == queen2
```

Fel ail brawf, gadewch i ni greu cerdyn â'r un siwt a rheng wahanol.

```python
six = Card(1, 6)
print(six)
```

Gallwn gadarnhau nad yw `queen` a `six` yn gyfwerth.

```python
queen == six
```

Os defnyddiwn y gweithredydd `!=`, mae Python yn galw dull arbennig o'r enw `__ne__`,
os yw'n bodoli. Fel arall mae'n galw `__eq__` ac yn gwrthdroi'r canlyniad — felly os
yw `__eq__` yn dychwelyd `True`, canlyniad y gweithredydd `!=` yw `False`.

```python
queen != queen2
```

```python
queen != six
```

Nawr tybiwch ein bod am gymharu dau gerdyn i weld p'un sy'n fwy. Os defnyddiwn un o'r
gweithredyddion perthynol, cawn `TypeError`.

```python
%%expect TypeError

queen < queen2
```

I newid ymddygiad y gweithredydd `<`, gallwn ddiffinio dull arbennig o'r enw `__lt__`,
sy'n fyrfodd am "less than". Er mwyn yr enghraifft hon, gadewch i ni dybio bod siwt yn
bwysicach na rheng — felly mae pob Spade yn drechu pob Heart, sy'n drechu pob Diamond,
ac yn y blaen. Os oes gan ddau gerdyn yr un siwt, mae'r un â'r reng uwch yn ennill.

I weithredu'r rhesymeg hon, byddwn yn defnyddio'r dull canlynol, sy'n dychwelyd tŵpl
sy'n cynnwys siwt a rheng cerdyn, yn y drefn honno.

```python
%%add_method_to Card

    def to_tuple(self):
        return (self.suit, self.rank)
```

Gallwn ddefnyddio'r dull hwn i ysgrifennu `__lt__`.

```python
%%add_method_to Card

    def __lt__(self, other):
        return self.to_tuple() < other.to_tuple()
```

Mae cymharu tŵplau'n cymharu'r elfennau cyntaf o bob tŵpl, sy'n cynrychioli'r siwtiau.
Os ydynt yr un fath, mae'n cymharu'r ail elfennau, sy'n cynrychioli'r rhengoedd.

Nawr os defnyddiwn y gweithredydd `<`, mae'n galw'r dull `__lt__`.

```python
six < queen
```

Os defnyddiwn y gweithredydd `>`, mae'n galw dull arbennig o'r enw `__gt__`, os yw'n
bodoli. Fel arall mae'n galw `__lt__` gyda'r dadleuon yn y drefn arall.

```python
queen < queen2
```

```python
queen > queen2
```

Yn olaf, os defnyddiwn y gweithredydd `<=`, mae'n galw dull arbennig o'r enw `__le__`.

```python
%%add_method_to Card

    def __le__(self, other):
        return self.to_tuple() <= other.to_tuple()
```

Felly gallwn wirio a yw un cerdyn yn llai na neu'n gyfartal â'r llall.

```python
queen <= queen2
```

```python
queen <= six
```

Os defnyddiwn y gweithredydd `>=`, mae'n defnyddio `__ge__` os yw'n bodoli. Fel arall,
mae'n galw `__le__` gyda'r dadleuon yn y drefn arall.

```python
queen >= six
```

Fel y'u diffiniwyd gennym, mae'r dulliau hyn yn gyflawn yn yr ystyr y gallwn gymharu
unrhyw ddau wrthrych `Card`, ac yn gyson yn yr ystyr nad yw canlyniadau o wahanol
weithredyddion yn gwrthddweud ei gilydd. Gyda'r ddwy briodwedd hyn, gallwn ddweud bod
gwrthrychau `Card` **wedi'u trefnu'n llwyr**. Ac mae hynny'n golygu, fel y
gwelwn yn fuan, y gellir eu trefnu.

## Pacynnau

Nawr ein bod gennym wrthrychau sy'n cynrychioli cardiau, gadewch i ni ddiffinio
gwrthrychau sy'n cynrychioli pacynnau. Dyma ddiffiniad dosbarth ar gyfer `Deck` gyda
dull `__init__` sy'n cymryd rhestr o wrthrychau `Card` fel paramedr ac yn ei neilltuo
i briodoledd o'r enw `cards`.

```python
class Deck:

    def __init__(self, cards):
        self.cards = cards
```

I greu rhestr sy'n cynnwys y 52 cerdyn mewn pac safonol, byddwn yn defnyddio'r dull statig canlynol.

```python
%%add_method_to Deck

    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards
```

Yn `make_cards`, mae'r ddolen allanol yn rhifo'r siwtiau o `0` i `3`. Mae'r ddolen
fewnol yn rhifo'r rhengoedd o `2` i `14` — lle mae `14` yn cynrychioli Ace sy'n drechu
King. Mae pob iteriad yn creu `Card` newydd â'r siwt a'r rheng gyfredol, ac yn ei
atodi i `cards`.

Dyma sut rydym yn gwneud rhestr o gardiau a gwrthrych `Deck` sy'n ei chynnwys.

```python
cards = Deck.make_cards()
deck = Deck(cards)
len(deck.cards)
```

Mae'n cynnwys 52 cerdyn, fel y bwriadwyd.

## Argraffu'r Pac

Dyma ddull `__str__` ar gyfer `Deck`.

```python
%%add_method_to Deck

    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)
```

Mae'r dull hwn yn dangos ffordd effeithlon o gronni llinyn mawr — adeiladu rhestr o
linynnau ac yna defnyddio dull llinyn `join`.

Byddwn yn profi'r dull hwn â phac sy'n cynnwys dim ond dau gerdyn.

```python
small_deck = Deck([queen, six])
```

Os galwn `str`, mae'n galw `__str__`.

```python
str(small_deck)
```

Pan fo Jupyter yn arddangos llinyn, mae'n dangos ffurf "gynrychioliadol" y llinyn, sy'n
cynrychioli llinell newydd gyda'r dilyniant `\n`.

Fodd bynnag, os argraffwn y canlyniad, mae Jupyter yn dangos ffurf "argraffadwy" y
llinyn, sy'n argraffu'r llinell newydd fel gofod gwag.

```python
print(small_deck)
```

Felly mae'r cardiau'n ymddangos ar linellau ar wahân.

## Ychwanegu, Tynnu, Cymysgu a Threfnu

I ddelio cardiau, hoffem ddull sy'n tynnu cerdyn o'r pac ac yn ei ddychwelyd. Mae'r
dull rhestr `pop` yn darparu ffordd gyfleus o wneud hynny.

```python
%%add_method_to Deck

    def take_card(self):
        return self.cards.pop()
```

Dyma sut rydym yn ei defnyddio.

```python
card = deck.take_card()
print(card)
```

Gallwn gadarnhau bod `51` o gardiau ar ôl yn y pac.

```python
len(deck.cards)
```

I ychwanegu cerdyn, gallwn ddefnyddio'r dull rhestr `append`.

```python
%%add_method_to Deck

    def put_card(self, card):
        self.cards.append(card)
```

Fel enghraifft, gallwn roi'r cerdyn a dynnwyd newydd yn ôl.

```python
deck.put_card(card)
len(deck.cards)
```

I gymysgu'r pac, gallwn ddefnyddio'r swyddogaeth `shuffle` o'r modiwl `random`:

```python
import random
```

```python
# This cell initializes the random number generator so we
# always get the same results.

random.seed(3)
```

```python
%%add_method_to Deck
            
    def shuffle(self):
        random.shuffle(self.cards)
```

Os cymysgwn y pac ac argraffu'r ychydig gardiau cyntaf, gallwn weld nad ydynt mewn
unrhyw drefn amlwg.

```python
deck.shuffle()
for card in deck.cards[:4]:
    print(card)
```

I drefnu'r cardiau, gallwn ddefnyddio'r dull rhestr `sort`, sy'n trefnu'r elfennau "yn
eu lle" — hynny yw, mae'n newid y rhestr yn hytrach na chreu rhestr newydd.

```python
%%add_method_to Deck
            
    def sort(self):
        self.cards.sort()
```

Pan alwn `sort`, mae'n defnyddio'r dull `__lt__` i gymharu cardiau.

```python
deck.sort()
```

Os argraffwn yr ychydig gardiau cyntaf, gallwn gadarnhau eu bod mewn trefn gynyddol.

```python
for card in deck.cards[:4]:
    print(card)
```

Yn yr enghraifft hon, nid yw `Deck.sort` yn gwneud dim byd heblaw galw `list.sort`.
Gelwir trosglwyddo cyfrifoldeb fel hyn yn **dirprwyo**.

## Rhieni a Phlant

Etifeddiaeth yw'r gallu i ddiffinio dosbarth newydd sy'n fersiwn wedi'i newid o
ddosbarth sy'n bodoli'n barod. Fel enghraifft, gadewch i ni ddweud ein bod am gael
dosbarth i gynrychioli "llaw", hynny yw, y cardiau sydd gan un chwaraewr.

* Mae llaw yn debyg i bac — mae'r ddau'n cynnwys casgliad o gardiau, ac mae'r ddau'n
  gofyn am weithrediadau fel ychwanegu a thynnu cardiau.

* Mae llaw hefyd yn wahanol i bac — mae gweithrediadau rydym eu heisiau ar gyfer
  dwylo nad ydynt yn gwneud synnwyr ar gyfer pac. Er enghraifft, mewn pocer efallai y
  byddwn yn cymharu dwy law i weld pa un sy'n ennill. Mewn bridge, efallai y byddwn
  yn cyfrifo sgôr ar gyfer llaw er mwyn gwneud cynnig.

Mae'r berthynas hon rhwng dosbarthiadau — lle mae un yn fersiwn arbenigol o'r llall —
yn addas i etifeddiaeth.

I ddiffinio dosbarth newydd sy'n seiliedig ar ddosbarth sy'n bodoli'n barod, rydym yn
rhoi enw'r dosbarth sy'n bodoli'n barod mewn cromfachau.

```python
class Hand(Deck):
    """Represents a hand of playing cards."""
```

Mae'r diffiniad hwn yn dynodi bod `Hand` yn etifeddu o `Deck`, sy'n golygu y gall
gwrthrychau `Hand` gyrchu dulliau a ddiffinnir yn `Deck`, fel `take_card` a `put_card`.

Mae `Hand` hefyd yn etifeddu `__init__` o `Deck`, ond os diffiniwn `__init__` yn
nosbarth `Hand`, mae'n disodli'r un yn nosbarth `Deck`.

```python
%%add_method_to Hand

    def __init__(self, label=''):
        self.label = label
        self.cards = []
```

Mae'r fersiwn hon o `__init__` yn cymryd llinyn dewisol fel paramedr, ac mae bob amser
yn dechrau gyda rhestr wag o gardiau. Pan greawn `Hand`, mae Python yn galw'r dull hwn,
nid yr un yn `Deck` — y gallwn ei gadarnhau drwy wirio bod gan y canlyniad briodoledd
`label`.

```python
hand = Hand('player 1')
hand.label
```

I ddelio cerdyn, gallwn ddefnyddio `take_card` i dynnu cerdyn o `Deck`, a `put_card` i
ychwanegu'r cerdyn at `Hand`.

```python
deck = Deck(cards)
card = deck.take_card()
hand.put_card(card)
print(hand)
```

Gadewch i ni amgáu'r cod hwn mewn dull `Deck` o'r enw `move_cards`.

```python
%%add_method_to Deck

    def move_cards(self, other, num):
        for i in range(num):
            card = self.take_card()
            other.put_card(card)
```

Mae'r dull hwn yn bolymorffig — hynny yw, mae'n gweithio â mwy nag un math: gall
`self` a `other` fod naill ai'n `Hand` neu'n `Deck`. Felly gallwn ddefnyddio'r dull hwn
i ddelio cerdyn o `Deck` i `Hand`, o un `Hand` i'r llall, neu o `Hand` yn ôl i `Deck`.

Pan fo dosbarth newydd yn etifeddu o un sy'n bodoli'n barod, cyfeirir at yr un sy'n
bodoli'n barod fel **dosbarth rhiant**, a chyfeirir at y dosbarth newydd fel
**dosbarth plentyn**. Yn gyffredinol:

* Dylai fod gan enghreifftiau'r dosbarth plentyn holl briodoleddau'r dosbarth rhiant,
  ond gallant gael priodoleddau ychwanegol.

* Dylai fod gan y dosbarth plentyn holl ddulliau'r dosbarth rhiant, ond gall gael
  dulliau ychwanegol.

* Os yw dosbarth plentyn yn disodli dull o'r dosbarth rhiant, dylai'r dull newydd
  gymryd yr un paramedrau a dychwelyd canlyniad cydnaws.

Gelwir y set hon o reolau yn "egwyddor amnewid Liskov" ar ôl y gwyddonydd cyfrifiadurol
Barbara Liskov.

Os dilynwch y rheolau hyn, bydd unrhyw swyddogaeth neu ddull a ddyluniwyd i weithio â
enghraifft o ddosbarth rhiant, fel `Deck`, hefyd yn gweithio ag enghreifftiau o
ddosbarth plentyn, fel `Hand`. Os torrwch y rheolau hyn, bydd eich cod yn cwympo fel
tŷ o gardiau (mae'n ddrwg gennyf).

## Arbenigo

Gadewch i ni wneud dosbarth o'r enw `BridgeHand` sy'n cynrychioli llaw mewn bridge — gêm
gardiau a chwaraeir yn eang. Byddwn yn etifeddu o `Hand` ac yn ychwanegu dull newydd o'r
enw `high_card_point_count` sy'n gwerthuso llaw gan ddefnyddio dull "pwyntiau cerdyn
uchel", sy'n adio pwyntiau ar gyfer y cardiau uchel yn y llaw.

Dyma ddiffiniad dosbarth sy'n cynnwys, fel newidyn dosbarth, eiriadur sy'n mapio o
enwau cardiau i'w gwerthoedd pwynt.

```python
class BridgeHand(Hand):
    """Represents a bridge hand."""

    hcp_dict = {
        'Ace': 4,
        'King': 3,
        'Queen': 2,
        'Jack': 1,
    }
```

O gael rheng cerdyn, fel `12`, gallwn ddefnyddio `Card.rank_names` i gael cynrychiolaeth
llinynnol y rheng, ac yna defnyddio `hcp_dict` i gael ei sgôr.

```python
rank = 12
rank_name = Card.rank_names[rank]
score = BridgeHand.hcp_dict.get(rank_name, 0)
rank_name, score
```

Mae'r dull canlynol yn dolennu drwy'r cardiau mewn `BridgeHand` ac yn adio eu sgorau.

```python
%%add_method_to BridgeHand

    def high_card_point_count(self):
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            count += BridgeHand.hcp_dict.get(rank_name, 0)
        return count
```

```python
# This cell makes a fresh Deck and 
# initializes the random number generator

cards = Deck.make_cards()
deck = Deck(cards)
random.seed(3)
```

I'w brofi, byddwn yn delio llaw â phum cerdyn — mae gan law bridge fel arfer dri ar
ddeg, ond mae'n haws profi cod ag enghreifftiau bach.

```python
hand = BridgeHand('player 2')

deck.shuffle()
deck.move_cards(hand, 5)
print(hand)
```

A dyma'r sgôr cyfanswm ar gyfer y King a'r Queen.

```python
hand.high_card_point_count()
```

Mae `BridgeHand` yn etifeddu newidynnau a dulliau `Hand` ac yn ychwanegu newidyn
dosbarth a dull sy'n benodol i bridge. Gelwir y ffordd hon o ddefnyddio etifeddiaeth yn
**arbenigaeth** am ei bod yn diffinio dosbarth newydd sydd wedi'i arbenigo at
bwrpas penodol, fel chwarae bridge.

## Dadnamu

Mae etifeddiaeth yn nodwedd ddefnyddiol. Gellir ysgrifennu rhai rhaglenni fyddai'n
ailadroddus heb etifeddiaeth yn fwy cryno gyda hi. Hefyd, gall etifeddiaeth hwyluso
ailddefnyddio cod, gan y gallwch addasu ymddygiad dosbarth rhiant heb orfod ei newid.
Mewn rhai achosion, mae strwythur yr etifeddiaeth yn adlewyrchu strwythur naturiol y
broblem, sy'n gwneud y dyluniad yn haws ei ddeall.

Ar y llaw arall, gall etifeddiaeth wneud rhaglenni'n anodd eu darllen. Pan elwir dull,
weithiau nid yw'n glir ble i ddod o hyd i'w ddiffiniad — gall y cod perthnasol fod wedi'i
wasgaru ar draws sawl modiwl.

Unrhyw bryd rydych yn ansicr am lif y cyflawniad drwy eich rhaglen, y datrysiad symlaf
yw ychwanegu gosodiadau argraffu ar ddechrau'r dulliau perthnasol. Os yw `Deck.shuffle`
yn argraffu neges sy'n dweud rhywbeth fel `Running Deck.shuffle`, yna wrth i'r rhaglen
redeg mae'n olrhain llif y cyflawniad.

Fel dewis arall, gallech ddefnyddio'r swyddogaeth ganlynol, sy'n cymryd gwrthrych ac
enw dull (fel llinyn) ac yn dychwelyd y dosbarth sy'n darparu diffiniad y dull.

```python
def find_defining_class(obj, method_name):
    """Find the class where the given method is defined."""
    for typ in type(obj).mro():
        if method_name in vars(typ):
            return typ
    return f'Method {method_name} not found.'
```

Mae `find_defining_class` yn defnyddio'r dull `mro` i gael y rhestr o wrthrychau
dosbarth (mathau) y bydd yn chwilio ynddynt am ddulliau. Mae "MRO" yn sefyll am "method
resolution order", sef y dilyniant o ddosbarthiadau mae Python yn chwilio ynddynt i
"ddatrys" enw dull — hynny yw, i ddod o hyd i'r gwrthrych swyddogaeth y mae'r enw'n
cyfeirio ato.

Fel enghraifft, gadewch i ni enghreifftio `BridgeHand` ac yna dod o hyd i ddosbarth
diffiniol `shuffle`.

```python
hand = BridgeHand('player 3')
find_defining_class(hand, 'shuffle')
```

Y dull `shuffle` ar gyfer y gwrthrych `BridgeHand` yw'r un yn `Deck`.

## Rhestr Termau'r Bennod

**etifeddiaeth:**
Y gallu i ddiffinio dosbarth newydd sy'n fersiwn wedi'i newid o ddosbarth a
ddiffiniwyd o'r blaen.

**amgodio:**
Cynrychioli un set o werthoedd gan ddefnyddio set arall o werthoedd drwy adeiladu
mapio rhyngddynt.

**newidyn dosbarth:**
Newidyn a ddiffinnir y tu mewn i ddiffiniad dosbarth, ond nid y tu mewn i unrhyw ddull.

**wedi'u trefnu'n llwyr:**
Mae set o wrthrychau wedi'u trefnu'n llwyr os gallwn gymharu unrhyw ddwy elfen a bod
y canlyniadau'n gyson.

**dirprwyo:**
Pan fo un dull yn trosglwyddo cyfrifoldeb i ddull arall i wneud y rhan fwyaf neu'r cyfan
o'r gwaith.

**dosbarth rhiant:**
Dosbarth yr etifeddir ohono.

**dosbarth plentyn:**
Dosbarth sy'n etifeddu o ddosbarth arall.

**arbenigaeth:**
Ffordd o ddefnyddio etifeddiaeth i greu dosbarth newydd sy'n fersiwn arbenigol o
ddosbarth sy'n bodoli'n barod.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Pan fo'n mynd yn dda, gall rhaglennu gwrthrych-gyfeiriadol wneud rhaglenni'n fwy
darllenadwy, profadwy, ac ailddefnyddiadwy. Ond gall hefyd wneud rhaglenni'n gymhleth
ac yn anodd eu cynnal. O ganlyniad, mae OOP yn bwnc dadleuol — mae rhai pobl wrth eu
bodd ag ef, ac nid yw eraill.

I ddysgu mwy am y pwnc, gofynnwch i gynorthwyydd rhithwir:

* Beth yw rhai manteision ac anfanteision rhaglennu gwrthrych-gyfeiriadol?

* Beth mae'n ei olygu pan ddywed pobl "ffafrio cyfansoddiad dros etifeddiaeth"?

* Beth yw egwyddor amnewid Liskov?

* A yw Python yn iaith wrthrych-gyfeiriadol?

* Beth yw'r gofynion er mwyn i set fod wedi'i threfnu'n llwyr?

Ac fel bob amser, ystyriwch ddefnyddio cynorthwyydd rhithwir i helpu gyda'r ymarferion
canlynol.

### Ymarfer

Mewn contract bridge, mae "trick" yn rownd o chwarae lle mae pob un o bedwar
chwaraewr yn chwarae un cerdyn. I gynrychioli'r cardiau hynny, byddwn yn diffinio
dosbarth sy'n etifeddu o `Deck`.

```python
class Trick(Deck):
    """Represents a trick in contract bridge."""
```

Fel enghraifft, ystyriwch y trick hwn, lle mae'r chwaraewr cyntaf yn arwain gyda'r 3 o
Diamonds, sy'n golygu mai Diamonds yw'r "siwt arweiniol". Mae'r ail a'r trydydd
chwaraewr yn "dilyn y siwt", sy'n golygu eu bod yn chwarae cerdyn â'r siwt arweiniol.
Mae'r pedwerydd chwaraewr yn chwarae cerdyn o siwt wahanol, sy'n golygu na allant ennill
y trick. Felly enillydd y trick hwn yw'r trydydd chwaraewr, am eu bod wedi chwarae'r
cerdyn uchaf yn y siwt arweiniol.

```python
cards = [Card(1, 3),
         Card(1, 10),
         Card(1, 12),
         Card(2, 13)]
trick = Trick(cards)
print(trick)
```

Ysgrifennwch ddull `Trick` o'r enw `find_winner` sy'n dolennu drwy'r cardiau yn y
`Trick` ac yn dychwelyd mynegai'r cerdyn sy'n ennill. Yn yr enghraifft flaenorol,
mynegai'r cerdyn buddugol yw `2`.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to Trick

    def find_winner(self):
        return 0
```

```python
# Ateb yma
```

Os profwch eich dull â'r enghraifft flaenorol, dylai mynegai'r cerdyn buddugol fod yn
`2`.

```python
trick.find_winner()
```

### Ymarfer

Mae'r ychydig ymarferion nesaf yn gofyn i chi ysgrifennu swyddogaethau sy'n dosbarthu
dwylo pocer. Os nad ydych yn gyfarwydd â pocer, fe egluraf beth sydd angen i chi ei
wybod. Byddwn yn defnyddio'r dosbarth canlynol i gynrychioli dwylo pocer.

```python
class PokerHand(Hand):
    """Represents a poker hand."""

    def get_suit_counts(self):
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key, 0) + 1
        return counter
    
    def get_rank_counts(self):
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key, 0) + 1
        return counter    
```

Mae `PokerHand` yn darparu dau ddull a fydd yn helpu gyda'r ymarferion.

* Mae `get_suit_counts` yn dolennu drwy'r cardiau yn y `PokerHand`, yn cyfrif nifer y
  cardiau ym mhob siwt, ac yn dychwelyd geiriadur sy'n mapio o bob cod siwt i nifer y
  troeon y mae'n ymddangos.

* Mae `get_rank_counts` yn gwneud yr un peth gyda rhengoedd y cardiau, gan ddychwelyd
  geiriadur sy'n mapio o bob cod rheng i nifer y troeon y mae'n ymddangos.

Gellir gwneud pob un o'r ymarferion sy'n dilyn gan ddefnyddio dim ond y nodweddion
Python rydym wedi'u dysgu hyd yn hyn, ond mae rhai ohonynt yn anoddach na'r rhan fwyaf
o'r ymarferion blaenorol. Rwy'n eich annog i ofyn i gynorthwyydd rhithwir am gymorth.

Ar gyfer problemau fel hyn, mae'n aml yn gweithio'n dda i ofyn am gyngor cyffredinol
ynghylch strategaethau ac algorithmau. Yna gallwch naill ai ysgrifennu'r cod eich hun
neu ofyn am god. Os gofynnwch am god, efallai yr hoffech ddarparu'r diffiniadau
dosbarth perthnasol fel rhan o'r cais.

Fel ymarfer cyntaf, byddwn yn ysgrifennu dull o'r enw `has_flush` sy'n gwirio a oes gan
law "flush" — hynny yw, a yw'n cynnwys o leiaf pum cerdyn o'r un siwt.

Yn y rhan fwyaf o fathau o pocer, mae llaw'n cynnwys naill ai pump neu saith cerdyn,
ond ceir rhai amrywiadau egsotig lle mae llaw'n cynnwys niferoedd eraill o gardiau. Ond
waeth faint o gardiau sydd mewn llaw, dim ond y pump sy'n gwneud y llaw orau sy'n cyfrif.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to PokerHand

    def has_flush(self):
        """Checks whether this hand has a flush."""
        return False
```

```python
# Ateb yma
```

I brofi'r dull hwn, byddwn yn adeiladu llaw â phum cerdyn sydd i gyd yn Clubs, fel ei
bod yn cynnwys flush.

```python
good_hand = PokerHand('good_hand')

suit = 0
for rank in range(10, 15):
    card = Card(suit, rank)
    good_hand.put_card(card)
    
print(good_hand)
```

Os galwn `get_suit_counts`, gallwn gadarnhau bod y cod rheng `0` yn ymddangos `5`
gwaith.

```python
good_hand.get_suit_counts()
```

Felly dylai `has_flush` ddychwelyd `True`.

```python
good_hand.has_flush()
```

Fel ail brawf, byddwn yn adeiladu llaw â thri Clubs a dau siwt arall.

```python
cards = [Card(0, 2),
         Card(0, 3),
         Card(2, 4),
         Card(3, 5),
         Card(0, 7),
        ]

bad_hand = PokerHand('bad hand')
for card in cards:
    bad_hand.put_card(card)
    
print(bad_hand)
```

Felly dylai `has_flush` ddychwelyd `False`.

```python
bad_hand.has_flush()
```

### Ymarfer

Ysgrifennwch ddull o'r enw `has_straight` sy'n gwirio a yw llaw'n cynnwys "straight",
sef set o bum cerdyn â rhengoedd olynol. Er enghraifft, os yw llaw'n cynnwys y
rhengoedd `5`, `6`, `7`, `8`, a `9`, mae'n cynnwys straight.

Gall Ace ddod cyn 2 neu ar ôl King, felly mae `Ace`, `2`, `3`, `4`, `5` yn straight ac
felly hefyd `10`, `Jack`, `Queen`, `King`, `Ace`. Ond ni all straight "lapio o gwmpas",
felly nid yw `King`, `Ace`, `2`, `3`, `4` yn straight.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau. Mae'n cynnwys ychydig linellau o
god sy'n cyfrif nifer yr Aceau — a gynrychiolir â'r cod `1` neu `14` — ac yn storio'r
cyfanswm yn y ddau leoliad yn y cownter.

```python
%%add_method_to PokerHand

    def has_straight(self, n=5):
        """Checks whether this hand has a straight with at least `n` cards."""
        counter = self.get_rank_counts()
        aces = counter.get(1, 0) + counter.get(14, 0)
        counter[1] = aces
        counter[14] = aces
        
        return False
```

```python
# Ateb yma
```

Mae `good_hand`, a grëwyd gennym ar gyfer yr ymarfer blaenorol, yn cynnwys straight.
Os defnyddiwn `get_rank_counts`, gallwn gadarnhau bod ganddi o leiaf un cerdyn â phob
un o bum rheng olynol.

```python
good_hand.get_rank_counts()
```

Felly dylai `has_straight` ddychwelyd `True`.

```python
good_hand.has_straight()
```

Nid yw `bad_hand` yn cynnwys straight, felly dylai `has_straight` ddychwelyd `False`.

```python
bad_hand.has_straight()
```

### Ymarfer

Mae gan law straight flush os yw'n cynnwys set o bum cerdyn sy'n straight ac yn flush
— hynny yw, pum cerdyn o'r un siwt â rhengoedd olynol. Ysgrifennwch ddull `PokerHand`
sy'n gwirio a oes gan law straight flush.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to PokerHand

    def has_straightflush(self):
        """Check whether this hand has a straight flush."""
        return False
```

```python
# Ateb yma
```

```python
# Ateb yma
```

Defnyddiwch yr enghreifftiau canlynol i brofi eich dull.

```python
good_hand.has_straightflush()     # should return True
```

```python
bad_hand.has_straightflush()     # should return False
```

Sylwch nad yw'n ddigon gwirio a oes gan law straight a flush. I weld pam, ystyriwch y
llaw ganlynol.

```python
from copy import deepcopy

straight_and_flush = deepcopy(bad_hand)
straight_and_flush.put_card(Card(0, 6))
straight_and_flush.put_card(Card(0, 9))
print(straight_and_flush)
```

Mae'r llaw hon yn cynnwys straight a flush, ond nid ydynt yr un pum cerdyn.

```python
 straight_and_flush.has_straight(), straight_and_flush.has_flush()
```

Felly nid yw'n cynnwys straight flush.

```python
straight_and_flush.has_straightflush()    # should return False
```

### Ymarfer

Mae gan law pocer bâr os yw'n cynnwys dau gerdyn neu fwy â'r un rheng. Ysgrifennwch
ddull `PokerHand` sy'n gwirio a yw llaw'n cynnwys pâr.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to PokerHand

    def has_pair(self):
        return True
```

```python
# Ateb yma
```

```python
# Ateb yma
```

I brofi eich dull, dyma law sydd â phâr.

```python
pair = deepcopy(bad_hand)
pair.put_card(Card(1, 2))
print(pair)
```

```python
pair.has_pair()    # should return True
```

```python
bad_hand.has_pair()    # should return False
```

```python
good_hand.has_pair()   # should return False
```

### Ymarfer

Mae gan law "full house" os yw'n cynnwys tri cherdyn o un rheng a dau gerdyn o reng
arall. Ysgrifennwch ddull `PokerHand` sy'n gwirio a oes gan law full house.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
%%add_method_to PokerHand

    def has_full_house(self):
        return False
```

```python
# Ateb yma
```

Gallwch ddefnyddio'r llaw hon i brofi eich dull.

```python
boat = deepcopy(pair)
boat.put_card(Card(2, 2))
boat.put_card(Card(2, 3))
print(boat)
```

```python
boat.has_full_house()     # should return True
```

```python
pair.has_full_house()     # should return False
```

```python
good_hand.has_full_house()     # should return False
```

### Ymarfer

Mae'r ymarfer hwn yn stori rybuddiol am wall cyffredin a all fod yn anodd ei ddadnamu.
Ystyriwch y diffiniad dosbarth canlynol.

```python
class Kangaroo:
    """A Kangaroo is a marsupial."""
    
    def __init__(self, name, contents=[]):
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents.
        """
        self.name = name
        self.contents = contents

    def __str__(self):
        """Return a string representaion of this Kangaroo.
        """
        t = [ self.name + ' has pouch contents:' ]
        for obj in self.contents:
            s = '    ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        """Adds a new item to the pouch contents.

        item: object to be added
        """
        self.contents.append(item)
```

Mae `__init__` yn cymryd dau baramedr: mae `name` yn ofynnol, ond mae `contents` yn
ddewisol — os na chaiff ei ddarparu, y gwerth rhagosodedig yw rhestr wag.

Mae `__str__` yn dychwelyd cynrychiolaeth llinynnol o'r gwrthrych sy'n cynnwys yr enw
a chynnwys y boced.

Mae `put_in_pouch` yn cymryd unrhyw wrthrych ac yn ei atodi i `contents`.

Nawr gadewch i ni weld sut mae'r dosbarth hwn yn gweithio. Byddwn yn creu dau
wrthrych `Kangaroo` â'r enwau `'Kanga'` a `'Roo'`.

```python
kanga = Kangaroo('Kanga')
roo = Kangaroo('Roo')
```

I boced Kanga byddwn yn ychwanegu dau linyn a Roo.

```python
kanga.put_in_pouch('wallet')
kanga.put_in_pouch('car keys')
kanga.put_in_pouch(roo)
```

Os argraffwn `kanga`, mae'n edrych fel bod popeth wedi gweithio.

```python
print(kanga)
```

Ond beth sy'n digwydd os argraffwn `roo`?

```python
print(roo)
```

Mae poced Roo yn cynnwys yr un cynnwys â phoced Kanga, gan gynnwys cyfeiriad at `roo`
ei hun!

Gwelwch a allwch ddarganfod beth aeth o'i le. Yna gofynnwch i gynorthwyydd rhithwir,
"What's wrong with the following program?" a gludwch ddiffiniad `Kangaroo`.

```python

```


<a id="pennod-18"></a>

# 18. Ychwanegion Python

Dyma fersiynau o'r dosbarthiadau `Card`, `Deck`, a `Hand` o Bennod 17, y byddwn yn eu
defnyddio mewn rhai enghreifftiau yn y bennod hon.

```python
class Card:
    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7', 
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
    
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}' 
```

```python
import random

class Deck:
    def __init__(self, cards):
        self.cards = cards
        
    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)
    
    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards
    
    def shuffle(self):
        random.shuffle(self.cards)
        
    def pop_card(self):
        return self.cards.pop()
    
    def add_card(self, card):
        self.cards.append(card)
```

```python
class Hand(Deck):
    def __init__(self, label=''):
        self.label = label
        self.cards = []
```

Un o fy amcanion ar gyfer y llyfr hwn fu dysgu cyn lleied o Python â phosib i chi.
Pan oedd dwy ffordd o wneud rhywbeth, dewisais un ac osgoi sôn am y llall. Neu weithiau
rhoddais yr ail i mewn i ymarfer.

Nawr rwyf am fynd yn ôl am rai o'r darnau da a adawyd ar ôl. Mae Python yn darparu
nifer o nodweddion nad ydynt yn wirioneddol angenrheidiol — gallwch ysgrifennu cod da
hebddynt — ond gyda hwy gallwch ysgrifennu cod sy'n fwy cryno, darllenadwy, neu
effeithlon, ac weithiau'r tri.

## Setiau

Mae Python yn darparu dosbarth o'r enw `set` sy'n cynrychioli casgliad o elfennau
unigryw. I greu set wag, gallwn ddefnyddio'r gwrthrych dosbarth fel swyddogaeth.

```python
s1 = set()
s1
```

Gallwn ddefnyddio'r dull `add` i ychwanegu elfennau.

```python
s1.add('a')
s1.add('b')
s1
```

Neu gallwn basio unrhyw fath o ddilyniant i `set`.

```python
s2 = set('acd')
s2
```

Gall elfen ymddangos dim ond unwaith mewn `set`. Os ychwanegwch elfen sydd eisoes
yno, nid oes ganddo unrhyw effaith.

```python
s1.add('a')
s1
```

Neu os crëwch set â dilyniant sy'n cynnwys dyblygiadau, mae'r canlyniad yn cynnwys dim
ond elfennau unigryw.

```python
set('banana')
```

Gellir gwneud rhai o'r ymarferion yn y llyfr hwn yn gryno ac yn effeithlon gyda setiau.
Er enghraifft, dyma ddatrysiad i ymarfer ym Mhennod 11 sy'n defnyddio geiriadur i
wirio a oes unrhyw elfennau dyblyg mewn dilyniant.

```python
def has_duplicates(t):
    d = {}
    for x in t:
        d[x] = True
    return len(d) < len(t)
```

Mae'r fersiwn hon yn ychwanegu elfennau `t` fel allweddi mewn geiriadur, ac yna'n
gwirio a oes llai o allweddi nag elfennau. Gan ddefnyddio setiau, gallwn ysgrifennu'r un
swyddogaeth fel hyn.

```python
def has_duplicates(t):
    s = set(t)
    return len(s) < len(t)
```

```python
has_duplicates('abba')
```

Gall elfen ymddangos mewn set dim ond unwaith, felly os yw elfen yn `t` yn ymddangos
fwy nag unwaith, bydd y set yn llai na `t`. Os nad oes dyblygiadau, bydd y set yr un
maint â `t`.

Mae gwrthrychau `set` yn darparu dulliau sy'n perfformio gweithrediadau set. Er
enghraifft, mae `union` yn cyfrifo undeb dwy set, sef set newydd sy'n cynnwys pob
elfen sy'n ymddangos yn y naill set neu'r llall.

```python
s1.union(s2)
```

Mae rhai gweithredyddion rhifyddol yn gweithio â setiau. Er enghraifft, mae'r
gweithredydd `-` yn perfformio tynnu set — y canlyniad yw set newydd sy'n cynnwys pob
elfen o'r set gyntaf nad ydynt yn yr ail set.

```python
s1 - s2
```

Ym Mhennod 12 defnyddiom eiriaduron i ddod o hyd i'r geiriau sy'n ymddangos mewn
dogfen ond nid mewn rhestr eiriau. Defnyddiom y swyddogaeth ganlynol, sy'n cymryd
dau eiriadur ac yn dychwelyd geiriadur newydd sy'n cynnwys dim ond yr allweddi o'r
cyntaf nad ydynt yn ymddangos yn yr ail.

```python
def subtract(d1, d2):
    res = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res
```

Gyda setiau, nid oes rhaid i ni ysgrifennu'r swyddogaeth hon ein hunain. Os yw
`word_counter` yn eiriadur sy'n cynnwys y geiriau unigryw yn y ddogfen ac mae
`word_list` yn rhestr o eiriau dilys, gallwn gyfrifo'r gwahaniaeth set fel hyn.

```python
# this cell creates a small example so we can run the following
# cell without loading the actual data

word_counter = {'word': 1}
word_list = ['word']
```

```python
set(word_counter) - set(word_list)
```

Y canlyniad yw set sy'n cynnwys y geiriau yn y ddogfen nad ydynt yn ymddangos yn y
rhestr eiriau.

Mae'r gweithredyddion perthynol yn gweithio â setiau. Er enghraifft, mae `<=` yn
gwirio a yw un set yn is-set o'r llall, gan gynnwys y posibilrwydd eu bod yn gyfartal.

```python
set('ab') <= set('abc')
```

Gyda'r gweithredyddion hyn, gallwn ddefnyddio setiau i wneud rhai o'r ymarferion ym
Mhennod 7. Er enghraifft, dyma fersiwn o `uses_only` sy'n defnyddio dolen.

```python
def uses_only(word, available):
    for letter in word: 
        if letter not in available:
            return False
    return True
```

Mae `uses_only` yn gwirio a yw'r holl lythrennau yn `word` yn `available`. Gyda
setiau, gallwn ei hailysgrifennu fel hyn.

```python
def uses_only(word, available):
    return set(word) <= set(available)
```

Os yw'r llythrennau yn `word` yn is-set o'r llythrennau yn `available`, mae hynny'n
golygu nad yw `word` yn defnyddio dim ond llythrennau yn `available`.

## Cownteri

Mae `Counter` yn debyg i set, ac eithrio, os yw elfen yn ymddangos fwy nag unwaith,
mae'r `Counter` yn cadw cyfrif o sawl gwaith y mae'n ymddangos. Os ydych yn gyfarwydd
â'r syniad mathemategol o "amlset", mae `Counter` yn ffordd naturiol o gynrychioli
amlset.

Diffinnir y dosbarth `Counter` mewn modiwl o'r enw `collections`, felly mae'n rhaid i
chi ei fewnforio. Yna gallwch ddefnyddio'r gwrthrych dosbarth fel swyddogaeth a phasio
llinyn, rhestr, neu unrhyw fath arall o ddilyniant fel dadl.

```python
from collections import Counter

counter = Counter('banana')
counter
```

Mae gwrthrych `Counter` yn debyg i eiriadur sy'n mapio o bob allwedd i'r nifer o
weithiau y mae'n ymddangos. Fel mewn geiriaduron, mae'n rhaid i'r allweddi fod yn
hashadwy.

Yn wahanol i eiriaduron, nid yw gwrthrychau `Counter` yn achosi eithriad os cyrchwch
elfen nad yw'n ymddangos. Yn lle hynny, maent yn dychwelyd `0`.

```python
counter['d']
```

Gallwn ddefnyddio gwrthrychau `Counter` i ddatrys un o'r ymarferion o Bennod 10, sy'n
gofyn am swyddogaeth sy'n cymryd dau air ac yn gwirio a ydynt yn anagramau — hynny
yw, a ellir aildrefnu llythrennau un i sillafu'r llall.

Dyma ddatrysiad gan ddefnyddio gwrthrychau `Counter`.

```python
def is_anagram(word1, word2):
    return Counter(word1) == Counter(word2)
```

Os yw dau air yn anagramau, maent yn cynnwys yr un llythrennau â'r un cyfrifon, felly
mae eu gwrthrychau `Counter` yn gyfwerth.

Mae `Counter` yn darparu dull o'r enw `most_common` sy'n dychwelyd rhestr o barau
gwerth-amlder, wedi'u trefnu o'r mwyaf cyffredin i'r lleiaf.

```python
counter.most_common()
```

Maent hefyd yn darparu dulliau a gweithredyddion i berfformio gweithrediadau tebyg i
set, gan gynnwys adio, tynnu, undeb, a chroestoriad. Er enghraifft, mae'r gweithredydd
`+` yn cyfuno dau wrthrych `Counter` ac yn creu `Counter` newydd sy'n cynnwys yr
allweddi o'r ddau a chyfansymiau'r cyfrifon.

Gallwn ei brofi drwy wneud `Counter` â'r llythrennau o `'bans'` a'i adio at y
llythrennau o `'banana'`.

```python
counter2 = Counter('bans')
counter + counter2
```

Cewch gyfle i archwilio gweithrediadau `Counter` eraill yn yr ymarferion ar ddiwedd y
bennod hon.

## defaultdict

Mae'r modiwl `collections` hefyd yn darparu `defaultdict`, sy'n debyg i eiriadur ac
eithrio, os cyrchwch allwedd nad yw'n bodoli, mae'n cynhyrchu gwerth newydd yn
awtomatig.

Pan grëwch `defaultdict`, rydych yn darparu swyddogaeth a ddefnyddir i greu gwerthoedd
newydd. Gelwir swyddogaeth sy'n creu gwrthrychau weithiau'n **ffatri**. Gellir
defnyddio'r swyddogaethau cynhenid sy'n creu rhestrau, setiau, a mathau eraill fel
ffatrïoedd.

Er enghraifft, dyma `defaultdict` sy'n creu `list` newydd pan fo angen.

```python
from collections import defaultdict

d = defaultdict(list)
d
```

Sylwch mai `list` yw'r ddadl, sef gwrthrych dosbarth, nid `list()`, sef galwad swyddogaeth sy'n creu rhestr newydd. Nid yw'r swyddogaeth ffatri'n cael ei galw oni
bai ein bod yn cyrchu allwedd nad yw'n bodoli.

```python
t = d['new key']
t
```

Mae'r rhestr newydd, y byddwn yn ei galw'n `t`, hefyd yn cael ei hychwanegu i'r
geiriadur. Felly os newidiwn `t`, mae'r newid yn ymddangos yn `d`:

```python
t.append('new value')
d['new key']
```

Os ydych yn gwneud geiriadur o restrau, gallwch yn aml ysgrifennu cod symlach gan
ddefnyddio `defaultdict`.

Mewn un o'r ymarferion ym Mhennod 11, gwnes eiriadur sy'n mapio o linyn trefnedig o
lythrennau i'r rhestr o eiriau y gellir eu sillafu â'r llythrennau hynny. Er enghraifft,
mae'r llinyn `'opst'` yn mapio i'r rhestr `['opts', 'post', 'pots', 'spot', 'stop',
'tops']`. Dyma'r cod gwreiddiol.

```python
def all_anagrams(filename):
    d = {}
    for line in open(filename):
        word = line.strip().lower()
        t = signature(word)
        if t not in d:
            d[t] = [word]
        else:
            d[t].append(word)
    return d
```

A dyma fersiwn symlach gan ddefnyddio `defaultdict`.

```python
def all_anagrams(filename):
    d = defaultdict(list)
    for line in open(filename):
        word = line.strip().lower()
        t = signature(word)
        d[t].append(word)
    return d
```

Yn yr ymarferion ar ddiwedd y bennod, cewch gyfle i ymarfer defnyddio gwrthrychau
`defaultdict`.

```python
from collections import defaultdict

d = defaultdict(list)
key = ('into', 'the')
d[key].append('woods')
d[key]
```

## Mynegiadau Amodol

Defnyddir gosodiadau amodol yn aml i ddewis un o ddau werth, fel hyn:

```python
import math
x = 5
```

```python
if x > 0:
    y = math.log(x)
else:
    y = float('nan')
```

```python
y
```

Mae'r gosodiad hwn yn gwirio a yw `x` yn bositif. Os felly, mae'n cyfrifo ei
logarithm. Os na, byddai `math.log` yn achosi `ValueError`. Er mwyn osgoi atal y
rhaglen, rydym yn cynhyrchu `NaN`, sef gwerth arnawf arbennig sy'n cynrychioli "Not a
Number".

Gallwn ysgrifennu'r gosodiad hwn yn fwy cryno gan ddefnyddio **mynegiad
amodol**.

```python
y = math.log(x) if x > 0 else float('nan')
```

```python
y
```

Gallwch ddarllen y llinell hon bron fel Saesneg: "mae `y` yn cael log-`x` os yw `x`
yn fwy na 0; fel arall mae'n cael `NaN`".

Weithiau gellir ysgrifennu swyddogaethau dychweliadol yn gryno gan ddefnyddio
mynegiadau amodol. Er enghraifft, dyma fersiwn o `factorial` â gosodiad amodol.

```python
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
```

A dyma fersiwn â mynegiad amodol.

```python
def factorial(n):
    return 1 if n == 0 else n * factorial(n-1)
```

Defnydd arall o fynegiadau amodol yw ymdrin â dadleuon dewisol. Er enghraifft, dyma
ddiffiniad dosbarth â dull `__init__` sy'n defnyddio gosodiad amodol i wirio paramedr
â gwerth rhagosodedig.

```python
class Kangaroo:
    def __init__(self, name, contents=None):
        self.name = name
        if contents is None:
            contents = []
        self.contents = contents
```

Dyma fersiwn sy'n defnyddio mynegiad amodol.

```python
def __init__(self, name, contents=None):
    self.name = name
    self.contents = [] if contents is None else contents 
```

Yn gyffredinol, gallwch ddisodli gosodiad amodol â mynegiad amodol os yw'r ddau gangen
yn cynnwys un mynegiad a dim gosodiadau.

## Dirnadaethau Rhestr

Mewn penodau blaenorol, rydym wedi gweld ambell enghraifft lle rydym yn dechrau â
rhestr wag ac yn ychwanegu elfennau, un ar y tro, gan ddefnyddio'r dull `append`. Er
enghraifft, tybiwch fod gennym linyn sy'n cynnwys teitl ffilm, ac rydym am
briflythrennu'r holl eiriau.

```python
title = 'monty python and the holy grail'
```

Gallwn ei rannu'n rhestr o linynnau, dolennu drwy'r llinynnau, eu priflythrennu, a'u
hatodi i restr.

```python
t = []
for word in title.split():
    t.append(word.capitalize())

' '.join(t)
```

Gallwn wneud yr un peth yn fwy cryno gan ddefnyddio **dirnadaeth rhestr**:

```python
t = [word.capitalize() for word in title.split()]

' '.join(t)
```

Mae'r gweithredyddion cromfachau'n dynodi ein bod yn adeiladu rhestr newydd. Mae'r
mynegiad y tu mewn i'r cromfachau'n nodi elfennau'r rhestr, ac mae'r cymal `for` yn
dynodi pa ddilyniant rydym yn dolennu drwyddo.

Gall cystrawen dirnadaeth rhestr ymddangos yn rhyfedd, am fod y newidyn dolen — `word`
yn yr enghraifft hon — yn ymddangos yn y mynegiad cyn i ni gyrraedd ei ddiffiniad.
Ond rydych yn arfer â hi.

Fel enghraifft arall, ym Mhennod 9 defnyddiom y ddolen hon i ddarllen geiriau o ffeil
a'u hatodi i restr.

```python
download('https://raw.githubusercontent.com/AllenDowney/ThinkPython2/master/code/words.txt');
```

```python
word_list = []

for line in open('words.txt'):
    word = line.strip()
    word_list.append(word)
```

```python
len(word_list)
```

Dyma sut y gallwn ysgrifennu hynny fel dirnadaeth rhestr.

```python
word_list = [line.strip() for line in open('words.txt')]
```

```python
len(word_list)
```

Gall dirnadaeth rhestr hefyd gael cymal `if` sy'n pennu pa elfennau sy'n cael eu
cynnwys yn y rhestr. Er enghraifft, dyma ddolen `for` a ddefnyddiwyd gennym ym Mhennod
10 i wneud rhestr o ddim ond y geiriau yn `word_list` sy'n balindromau.

```python
def is_palindrome(word):
    return list(reversed(word)) == list(word)
```

```python
palindromes = []

for word in word_list:
    if is_palindrome(word):
        palindromes.append(word)
```

```python
palindromes[:10]
```

Dyma sut y gallwn wneud yr un peth â dirnadaeth rhestr.

```python
palindromes = [word for word in word_list if is_palindrome(word)]
```

```python
palindromes[:10]
```

Pan ddefnyddir dirnadaeth rhestr fel dadl i swyddogaeth, gallwn yn aml hepgor y
cromfachau. Er enghraifft, tybiwch ein bod am adio $1 / 2^n$ ar gyfer gwerthoedd $n$
o 0 i 9. Gallwn ddefnyddio dirnadaeth rhestr fel hyn.

```python
sum([1/2**n for n in range(10)])
```

Neu gallwn hepgor y cromfachau fel hyn.

```python
sum(1/2**n for n in range(10))
```

Yn yr enghraifft hon, yn dechnegol **mynegiad cynhyrchydd** yw'r ddadl, nid
dirnadaeth rhestr, ac nid yw byth yn gwneud rhestr mewn gwirionedd. Ond ar wahân i
hynny, mae'r ymddygiad yr un fath.

Mae dirnadaethau rhestr a mynegiadau cynhyrchydd yn gryno ac yn hawdd eu darllen, o
leiaf ar gyfer mynegiadau syml. Ac maent fel arfer yn gyflymach na'r dolenni `for`
cyfatebol, weithiau'n llawer cyflymach. Felly os ydych yn ddig wrthyf am beidio â sôn
amdanynt yn gynharach, rwy'n deall.

Ond, i'm hamddiffyn fy hun, mae dirnadaethau rhestr yn anoddach eu dadnamu am na
allwch roi gosodiad argraffu y tu mewn i'r ddolen. Awgrymaf eich bod yn eu defnyddio
dim ond os yw'r cyfrifiad yn ddigon syml eich bod yn debygol o'i gael yn iawn y tro
cyntaf. Neu ystyriwch ysgrifennu a dadnamu dolen `for` ac yna ei throi'n ddirnadaeth
rhestr.

## `any` ac `all`

Mae Python yn darparu swyddogaeth gynhenid, `any`, sy'n cymryd dilyniant o werthoedd
Boole ac yn dychwelyd `True` os yw unrhyw un o'r gwerthoedd yn `True`.

```python
any([False, False, True])
```

Defnyddir `any` yn aml gyda mynegiadau cynhyrchydd.

```python
any(letter == 't' for letter in 'monty')
```

Nid yw'r enghraifft honno'n ddefnyddiol iawn am ei bod yn gwneud yr un peth â'r
gweithredydd `in`. Ond gallem ddefnyddio `any` i ysgrifennu datrysiadau cryno i rai
o'r ymarferion ym Mhennod 7. Er enghraifft, gallwn ysgrifennu `uses_none` fel hyn.

```python
def uses_none(word, forbidden):
    """Checks whether a word avoids forbidden letters."""
    return not any(letter in forbidden for letter in word)
```

```python
uses_none('banana', 'xyz')
```

```python
uses_none('apple', 'efg')
```

Mae'r swyddogaeth hon yn dolennu drwy'r llythrennau yn `word` ac yn gwirio a yw
unrhyw un ohonynt yn `forbidden`. Mae defnyddio `any` gyda mynegiad cynhyrchydd yn
effeithlon am ei fod yn stopio ar unwaith os daw o hyd i werth `True`, felly nid oes
rhaid iddo ddolennu drwy'r dilyniant cyfan.

Mae Python yn darparu swyddogaeth gynhenid arall, `all`, sy'n dychwelyd `True` os yw
pob elfen yn y dilyniant yn `True`. Gallwn ei defnyddio i ysgrifennu fersiwn gryno o
`uses_all`.

```python
def uses_all(word, required):
    """Check whether a word uses all required letters."""
    return all(letter in word for letter in required)
```

```python
uses_all('banana', 'ban')
```

```python
uses_all('apple', 'api')
```

Gall mynegiadau sy'n defnyddio `any` ac `all` fod yn gryno, effeithlon, a hawdd eu
darllen.

## Tŵplau Enwebog

Mae'r modiwl `collections` yn darparu swyddogaeth o'r enw `namedtuple` y gellir ei
defnyddio i greu dosbarthiadau syml. Er enghraifft, dim ond dau briodoledd sydd gan y
gwrthrych `Point` ym Mhennod 16, `x` ac `y`. Dyma sut y gwnaethom ei ddiffinio.

```python
class Point:
    """Represents a point in 2-D space."""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f'({self.x}, {self.y})'
```

Mae hynny'n lot o god i gyfleu ychydig o wybodaeth. Mae `namedtuple` yn darparu
ffordd fwy cryno o ddiffinio dosbarthiadau fel hyn.

```python
from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
```

Y ddadl gyntaf yw enw'r dosbarth rydych am ei greu. Yr ail yw rhestr o'r priodoleddau
dylai fod gan wrthrychau `Point`. Gwrthrych dosbarth yw'r canlyniad, a dyna pam y'i
neilltuir i newidyn â phriflythyren.

Mae dosbarth a grëwyd â `namedtuple` yn darparu dull `__init__` sy'n neilltuo
gwerthoedd i'r priodoleddau a dull `__str__` sy'n arddangos y gwrthrych mewn ffurf
ddarllenadwy. Felly gallwn greu ac arddangos gwrthrych `Point` fel hyn.

```python
p = Point(1, 2)
p
```

Mae `Point` hefyd yn darparu dull `__eq__` sy'n gwirio a yw dau wrthrych `Point` yn
gyfwerth — hynny yw, a yw eu priodoleddau'r un fath.

```python
p == Point(1, 2)
```

Gallwch gyrchu elfennau tŵpl enwebog yn ôl enw neu yn ôl mynegai.

```python
p.x, p.y
```

```python
p[0], p[1]
```

Gallwch hefyd drin tŵpl enwebog fel tŵpl, fel yn y neilltuad hwn.

```python
x, y = p
x, y
```

Ond mae gwrthrychau `namedtuple` yn anghyfnewidiol. Ar ôl i'r priodoleddau gael eu
cychwyn, ni ellir eu newid.

```python
%%expect TypeError

p[0] = 3
```

```python
%%expect AttributeError

p.x = 3
```

Mae `namedtuple` yn darparu ffordd gyflym o ddiffinio dosbarthiadau syml. Yr
anfantais yw nad yw dosbarthiadau syml bob amser yn aros yn syml. Efallai y byddwch
yn penderfynu'n ddiweddarach eich bod am ychwanegu dulliau at dŵpl enwebog. Yn yr
achos hwnnw, gallwch ddiffinio dosbarth newydd sy'n etifeddu o'r tŵpl enwebog.

```python
class Pointier(Point):
    """This class inherits from Point"""
```

Neu ar y pwynt hwnnw gallech newid i ddiffiniad dosbarth confensiynol.

## Pacio Dadleuon Allweddair

Ym Mhennod 11, ysgrifennom swyddogaeth sy'n pacio ei dadleuon mewn tŵpl.

```python
def mean(*args):
    return sum(args) / len(args)
```

Gallwch alw'r swyddogaeth hon ag unrhyw nifer o ddadleuon.

```python
mean(1, 2, 3)
```

Ond nid yw'r gweithredydd `*` yn pacio dadleuon allweddair. Felly mae galw'r
swyddogaeth hon â dadl allweddair yn achosi gwall.

```python
%%expect TypeError

mean(1, 2, start=3)
```

I bacio dadleuon allweddair, gallwn ddefnyddio'r gweithredydd `**`:

```python
def mean(*args, **kwargs):
    print(kwargs)
    return sum(args) / len(args)
```

Gall y paramedr pacio-allweddair gael unrhyw enw, ond mae `kwargs` yn ddewis cyffredin.
Geiriadur sy'n mapio o allweddeiriau i werthoedd yw'r canlyniad.

```python
mean(1, 2, start=3)
```

Yn yr enghraifft hon, argraffir gwerth `kwargs`, ond fel arall nid oes ganddo unrhyw
effaith.

Ond gellir hefyd defnyddio'r gweithredydd `**` mewn rhestr ddadleuon i ddadbacio
geiriadur. Er enghraifft, dyma fersiwn o `mean` sy'n pacio unrhyw ddadleuon allweddair
y mae'n eu cael ac yna'n eu dadbacio fel dadleuon allweddair ar gyfer `sum`.

```python
def mean(*args, **kwargs):
    return sum(args, **kwargs) / len(args)
```

Nawr os galwn `mean` â `start` fel dadl allweddair, caiff ei phasio ymlaen i `sum`,
sy'n ei defnyddio fel man cychwyn y symiant. Yn yr enghraifft ganlynol mae `start=3`
yn adio `3` at y swm cyn cyfrifo'r cymedr, felly `6` yw'r swm a `3` yw'r canlyniad.

```python
mean(1, 2, start=3)
```

Fel enghraifft arall, os oes gennym eiriadur ag allweddi `x` ac `y`, gallwn ei
ddefnyddio gyda'r gweithredydd dadbacio i greu gwrthrych `Point`.

```python
d = dict(x=1, y=2)
Point(**d)
```

Heb y gweithredydd dadbacio, trinnir `d` fel un ddadl safleol, felly caiff ei neilltuo
i `x`, a chawn `TypeError` am nad oes ail ddadl i'w neilltuo i `y`.

```python
%%expect TypeError

d = dict(x=1, y=2)
Point(d)
```

Pan weithiwch â swyddogaethau sydd â nifer fawr o ddadleuon allweddair, mae'n aml yn
ddefnyddiol creu a phasio geiriaduron sy'n nodi opsiynau a ddefnyddir yn aml.

```python
def pack_and_print(**kwargs):
    print(kwargs)
    
pack_and_print(a=1, b=2)
```

## Dadnamu

Ym mhenodau blaenorol, defnyddiom `doctest` i brofi swyddogaethau. Er enghraifft, dyma
swyddogaeth o'r enw `add` sy'n cymryd dau rif ac yn dychwelyd eu swm. Mae'n cynnwys
doctest sy'n gwirio a yw `2 + 2` yn `4`.

```python
def add(a, b):
    '''Add two numbers.
    
    >>> add(2, 2)
    4
    '''
    return a + b
```

Mae'r swyddogaeth hon yn cymryd gwrthrych swyddogaeth ac yn rhedeg ei doctests.

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)
```

Felly gallwn brofi `add` fel hyn.

```python
run_doctests(add)
```

Nid oes allbwn, sy'n golygu bod yr holl brofion wedi llwyddo.

Mae Python yn darparu teclyn arall ar gyfer rhedeg profion awtomataidd, o'r enw
`unittest`. Mae ychydig yn fwy cymhleth i'w ddefnyddio, ond dyma enghraifft.

```python
from unittest import TestCase

class TestExample(TestCase):

    def test_add(self):
        result = add(2, 2)
        self.assertEqual(result, 4)
```

Yn gyntaf rydym yn mewnforio `TestCase`, sef dosbarth yn y modiwl `unittest`. I'w
ddefnyddio, mae'n rhaid i ni ddiffinio dosbarth newydd sy'n etifeddu o `TestCase` ac
yn darparu o leiaf un dull prawf. Mae'n rhaid i enw'r dull prawf ddechrau â `test` a
dylai ddynodi pa swyddogaeth y mae'n ei phrofi.

Yn yr enghraifft hon, mae `test_add` yn profi'r swyddogaeth `add` drwy ei galw, cadw'r
canlyniad, a galw `assertEqual`, a etifeddir o `TestCase`. Mae `assertEqual` yn cymryd
dwy ddadl ac yn gwirio a ydynt yn gyfartal.

Er mwyn rhedeg y dull prawf hwn, mae'n rhaid i ni redeg swyddogaeth yn `unittest` o'r
enw `main` a darparu sawl dadl allweddair. Mae'r swyddogaeth ganlynol yn dangos y
manylion — os ydych yn chwilfrydig, gallwch ofyn i gynorthwyydd rhithwir egluro sut
mae'n gweithio.

```python
import unittest

def run_unittest():
    unittest.main(argv=[''], verbosity=0, exit=False)
```

Nid yw `run_unittest` yn cymryd `TestExample` fel dadl — yn lle hynny, mae'n chwilio
am ddosbarthiadau sy'n etifeddu o `TestCase`. Yna mae'n chwilio am ddulliau sy'n
dechrau â `test` ac yn eu rhedeg. Enw'r broses hon yw **darganfod profion**.

Dyma beth sy'n digwydd pan alwn `run_unittest`.

```python
run_unittest()
```

Mae `unittest.main` yn adrodd nifer y profion a redodd a'r canlyniadau. Yn yr achos
hwn, mae `OK` yn dynodi bod y profion wedi llwyddo.

I weld beth sy'n digwydd pan fo prawf yn methu, byddwn yn ychwanegu dull prawf
anghywir at `TestExample`.

```python
%%add_method_to TestExample

    def test_add_broken(self):
        result = add(2, 2)
        self.assertEqual(result, 100)
```

Dyma beth sy'n digwydd pan redwn y profion.

```python
run_unittest()
```

Mae'r adroddiad yn cynnwys y dull prawf a fethodd a neges gwall sy'n dangos ble. Mae'r
crynodeb yn dynodi bod dau brawf wedi rhedeg ac un wedi methu.

Yn yr ymarferion isod, awgrymaf rai anogiadau y gallwch eu defnyddio i ofyn i
gynorthwyydd rhithwir am ragor o wybodaeth am `unittest`.

## Rhestr Termau'r Bennod

**ffatri:**
Swyddogaeth a ddefnyddir i greu gwrthrychau, a basir yn aml fel paramedr i
swyddogaeth.

**mynegiad amodol:**
Mynegiad sy'n defnyddio amod i ddewis un o ddau werth.

**dirnadaeth rhestr:**
Ffordd gryno o ddolennu drwy ddilyniant a chreu rhestr.

**mynegiad cynhyrchydd:**
Tebyg i ddirnadaeth rhestr ac eithrio nad yw'n creu rhestr.

**darganfod profion:**
Proses a ddefnyddir i ddod o hyd i brofion a'u rhedeg.

## Ymarferion

### Gofyn i gynorthwyydd rhithwir

Mae ambell bwnc yn y bennod hon y gallech fod am ddysgu rhagor amdano.

* "What are the methods and operators of Python's set class?"

* "What are the methods and operators of Python's Counter class?"

* "What is the difference between a Python list comprehension and a generator
  expression?"

* "When should I use Python's `namedtuple` rather than define a new class?"

* "What are some uses of packing and unpacking keyword arguments?"

* "How does `unittest` do test discovery?"

* "Along with `assertEqual`, what are the most commonly used methods in
  `unittest.TestCase`?"

* "What are the pros and cons of `doctest` and `unittest`?"

Ar gyfer yr ymarferion canlynol, ystyriwch ofyn i gynorthwyydd rhithwir am gymorth, ond
fel bob amser, cofiwch brofi'r canlyniadau.

### Ymarfer

Mae un o'r ymarferion ym Mhennod 7 yn gofyn am swyddogaeth o'r enw `uses_none` sy'n
cymryd gair a llinyn o lythrennau gwaharddedig, ac yn dychwelyd `True` os nad yw'r
gair yn defnyddio unrhyw un o'r llythrennau. Dyma ddatrysiad.

```python
def uses_none(word, forbidden):
    for letter in word.lower():
        if letter in forbidden.lower():
            return False
    return True
```

Ysgrifennwch fersiwn o'r swyddogaeth hon sy'n defnyddio gweithrediadau `set` yn
hytrach na dolen `for`. Awgrym: gofynnwch i gynorthwyydd rhithwir, "How do I compute
the intersection of Python sets?"

Gallwch ddefnyddio'r amlinelliad hwn i ddechrau.

```python
def uses_none(word, forbidden):
    """Checks whether a word avoid forbidden letters.
    
    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return False
```

```python
# Ateb yma
```

```python
from doctest import run_docstring_examples

def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)
```

```python
run_doctests(uses_none)
```

### Ymarfer

Mae Scrabble yn gêm fwrdd lle mai'r amcan yw defnyddio teils llythyren i sillafu
geiriau. Er enghraifft, os oes gennym deils â'r llythrennau `T`, `A`, `B`, `L`, `E`,
gallwn sillafu `BELT` a `LATE` gan ddefnyddio is-set o'r teils — ond ni allwn sillafu
`BEET` am nad oes gennym ddau `E`.

Ysgrifennwch swyddogaeth sy'n cymryd llinyn o lythrennau a gair, ac yn gwirio a all
y llythrennau sillafu'r gair, gan ystyried sawl gwaith y mae pob llythyren yn
ymddangos.

Gallwch ddefnyddio'r amlinelliad canlynol i ddechrau.

```python
def can_spell(letters, word):
    """Check whether the letters can spell the word.
    
    >>> can_spell('table', 'belt')
    True
    >>> can_spell('table', 'late')
    True
    >>> can_spell('table', 'beet')
    False
    """
    return False
```

```python
# Ateb yma
```

```python
run_doctests(can_spell)
```

### Ymarfer

Mewn un o'r ymarferion ym Mhennod 17, mae fy natrysiad i `has_straightflush` yn
defnyddio'r dull canlynol, sy'n rhannu `PokerHand` yn rhestr o bedair llaw, lle mae
pob llaw'n cynnwys cardiau o'r un siwt.

```python
    def partition(self):
        """Make a list of four hands, each containing only one suit."""
        hands = []
        for i in range(4):
            hands.append(PokerHand())
            
        for card in self.cards:
            hands[card.suit].add_card(card)
            
        return hands
```

Ysgrifennwch fersiwn symlach o'r swyddogaeth hon gan ddefnyddio `defaultdict`.

Dyma amlinelliad o'r dosbarth `PokerHand` a'r swyddogaeth `partition_suits` y gallwch
eu defnyddio i ddechrau.

```python
class PokerHand(Hand):
    
    def partition(self):
        return {}
```

```python
# Ateb yma
```

I brofi eich cod, byddwn yn gwneud pac ac yn ei gymysgu.

```python
cards = Deck.make_cards()
deck = Deck(cards)
deck.shuffle()
```

Yna crëwch `PokerHand` ac ychwanegwch saith cerdyn ato.

```python
random_hand = PokerHand('random')

for i in range(7):
    card = deck.pop_card()
    random_hand.add_card(card)
    
print(random_hand)
```

Os galwch `partition` ac argraffu'r canlyniadau, dylai fod gan bob llaw gardiau o un
siwt yn unig.

```python
hand_dict = random_hand.partition()

for hand in hand_dict.values():
    print(hand)
    print()
```

### Ymarfer

Dyma'r swyddogaeth o Bennod 11 sy'n cyfrifo rhifau Fibonacci.

```python
def fibonacci(n):
    if n == 0:
        return 0
    
    if n == 1:
        return 1

    return fibonacci(n-1) + fibonacci(n-2)
```

Ysgrifennwch fersiwn o'r swyddogaeth hon ag un gosodiad dychwelyd sy'n defnyddio dau
fynegiad amodol, un wedi'i nythu y tu mewn i'r llall.

```python
# Ateb yma
```

```python
fibonacci(10)    # should be 55
```

```python
fibonacci(20)    # should be 6765
```

### Ymarfer

Dyma swyddogaeth sy'n cyfrifo'r cyfernod binomaidd yn ddychweliadol.

```python
def binomial_coeff(n, k):
    """Compute the binomial coefficient "n choose k".

    n: number of trials
    k: number of successes

    returns: int
    """
    if k == 0:
        return 1
    
    if n == 0:
        return 0

    return binomial_coeff(n-1, k) + binomial_coeff(n-1, k-1)
```

Ailysgrifennwch gorff y swyddogaeth gan ddefnyddio mynegiadau amodol nythol.

Nid yw'r swyddogaeth hon yn effeithlon iawn am ei bod yn cyfrifo'r un gwerthoedd
drosodd a throsodd. Gwnewch hi'n fwy effeithlon drwy ei nodio, fel y disgrifiwyd ym
Mhennod 10.

```python
# Ateb yma
```

```python
binomial_coeff(10, 4)    # should be 210
```

### Ymarfer

Dyma'r dull `__str__` o'r dosbarth `Deck` ym Mhennod 17.

```python
%%add_method_to Deck

    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)
```

Ysgrifennwch fersiwn fwy cryno o'r dull hwn â dirnadaeth rhestr neu fynegiad
cynhyrchydd.

```python
# Ateb yma
```

Gallwch ddefnyddio'r enghraifft hon i brofi eich datrysiad.

```python
cards = Deck.make_cards()
deck = Deck(cards)
print(deck)
```


<a id="pennod-19"></a>

# 19. Meddyliau Terfynol

Nid yw dysgu rhaglennu'n hawdd, ond os ydych wedi cyrraedd cyn belled â hyn, rydych
wedi dechrau'n dda. Nawr mae gennyf rai awgrymiadau ar gyfer ffyrdd y gallwch barhau
i ddysgu a chymhwyso'r hyn rydych wedi'i ddysgu.

Bwriad y llyfr hwn yw bod yn gyflwyniad cyffredinol i raglennu, felly nid ydym wedi
canolbwyntio ar gymwysiadau penodol. Yn dibynnu ar eich diddordebau, mae unrhyw nifer
o feysydd lle gallwch gymhwyso'ch sgiliau newydd.

Os oes gennych ddiddordeb mewn Gwyddor Data, mae tri llyfr gennyf y gallech eu
mwynhau:

* *Think Stats: Exploratory Data Analysis*, O'Reilly Media, 2014.

* *Think Bayes: Bayesian Statistics in Python*, O'Reilly Media, 2021.

* *Think DSP: Digital Signal Processing in Python*, O'Reilly Media, 2016.

Os oes gennych ddiddordeb mewn modelu ffisegol a systemau cymhleth, efallai yr
hoffech:

* *Modeling and Simulation in Python: An Introduction for Scientists and Engineers*,
  No Starch Press, 2023.

* *Think Complexity: Complexity Science and Computational Modeling*, O'Reilly Media,
  2018.

Mae'r rhain yn defnyddio NumPy, SciPy, pandas, a llyfrgelloedd Python eraill ar gyfer
gwyddor data a chyfrifiadura gwyddonol.

Mae'r llyfr hwn yn ceisio dod o hyd i gydbwysedd rhwng egwyddorion cyffredinol
rhaglennu a manylion Python. O ganlyniad, nid yw'n cynnwys pob nodwedd o'r iaith
Python. Am ragor am Python, a chyngor da ar sut i'w defnyddio, rwy'n argymell *Fluent
Python: Clear, Concise, and Effective Programming*, ail argraffiad gan Luciano
Ramalho, O'Reilly Media, 2022.

Ar ôl cyflwyniad i raglennu, cam nesaf cyffredin yw dysgu am strwythurau data ac
algorithmau. Mae gennyf waith ar y gweill ar y pwnc hwn, o'r enw *Data Structures and
Information Retrieval in Python*. Mae fersiwn electronig am ddim ar gael gan Green
Tea Press yn <https://greenteapress.com>.

Wrth i chi weithio ar raglenni mwy cymhleth, byddwch yn dod ar draws heriau newydd.
Efallai y byddwch yn ei chael hi'n ddefnyddiol adolygu'r adrannau yn y llyfr hwn am
ddadnamu. Yn arbennig, cofiwch Chwe R dadnamu ym Mhennod 12: darllen, rhedeg,
myfyrio, hwyaden-rwberu, cilio, a gorffwys.

Mae'r llyfr hwn yn awgrymu teclynnau i helpu gyda dadnamu, gan gynnwys y swyddogaethau
`print` a `repr`, y swyddogaeth `structshape` ym
[Mhennod 11](#section_debugging_11) — a'r swyddogaethau cynhenid `isinstance`,
`hasattr`, a `vars` ym Mhennod 14.

Mae hefyd yn awgrymu teclynnau ar gyfer profi rhaglenni, gan gynnwys y gosodiad
`assert`, y modiwl `doctest`, a'r modiwl `unittest`. Mae cynnwys profion yn eich
rhaglenni'n un o'r ffyrdd gorau o atal a chanfod gwallau, ac arbed amser dadnamu.

Ond y math gorau o ddadnamu yw'r math nad oes rhaid i chi ei wneud. Os defnyddiwch
broses ddatblygu raddol fel y disgrifiwyd ym Mhennod 6 — a phrofi wrth fynd — byddwch
yn gwneud llai o wallau ac yn dod o hyd iddynt yn gyflymach pan wnewch. Hefyd,
cofiwch amgaead a chyffredinoli o Bennod 4, sy'n arbennig o ddefnyddiol pan fyddwch yn
datblygu cod mewn llyfrau nodiadau Jupyter.

Ar hyd y llyfr hwn, rwyf wedi awgrymu ffyrdd o ddefnyddio cynorthwywyr rhithwir i'ch
helpu i ddysgu, rhaglennu, a dadnamu. Rwy'n gobeithio eich bod yn gweld y teclynnau
hyn yn ddefnyddiol.

Yn ychwanegol at gynorthwywyr rhithwir fel ChatGPT, efallai yr hoffech hefyd ddefnyddio
teclyn fel Copilot sy'n awtogwblhau cod wrth i chi deipio. Ni argymhellais ddefnyddio'r
teclynnau hyn, yn wreiddiol, am y gallant fod yn llethol i ddechreuwyr. Ond efallai yr
hoffech eu harchwilio nawr.

Mae defnyddio teclynnau AI yn effeithiol yn gofyn am rywfaint o arbrofi a myfyrio i
ddod o hyd i lif sy'n gweithio i chi. Os ydych yn meddwl ei bod yn niwsans copïo cod
o ChatGPT i Jupyter, efallai y byddai'n well gennych rywbeth fel Copilot. Ond gall y
gwaith gwybyddol a wnewch i lunio anogiad a dehongli'r ymateb fod mor werthfawr â'r
cod y mae'r teclyn yn ei gynhyrchu, yn yr un modd â dadnamu hwyaden rwber.

Wrth i chi ennill profiad rhaglennu, efallai yr hoffech archwilio amgylcheddau
datblygu eraill. Rwy'n credu bod llyfrau nodiadau Jupyter yn lle da i ddechrau, ond
maent yn gymharol newydd ac nid ydynt mor eang eu defnydd ag amgylcheddau datblygu integredig confensiynol (IDE). Ar gyfer Python, mae'r IDEau mwyaf poblogaidd yn
cynnwys PyCharm a Spyder — a Thonny, sy'n cael ei argymell yn aml ar gyfer
dechreuwyr. Mae IDEau eraill, fel Visual Studio Code ac Eclipse, yn gweithio ag
ieithoedd rhaglennu eraill hefyd. Neu, fel dewis arall symlach, gallwch ysgrifennu
rhaglenni Python gan ddefnyddio unrhyw olygydd testun yr hoffech ei ddefnyddio.

Wrth i chi barhau â'ch taith raglennu, nid oes rhaid i chi fynd ar eich pen eich hun!
Os ydych yn byw mewn neu ger dinas, mae siawns dda bod grŵp defnyddwyr Python y
gallwch ymuno ag ef. Mae'r grwpiau hyn fel arfer yn gyfeillgar i ddechreuwyr, felly
peidiwch â bod ag ofn. Os nad oes grŵp ger eich cartref, efallai y gallwch ymuno â
digwyddiadau o bell. Hefyd, cadwch lygad am gynadleddau Python rhanbarthol.

Un o'r ffyrdd gorau o wella'ch sgiliau rhaglennu yw dysgu iaith arall. Os oes gennych
ddiddordeb mewn ystadegau a gwyddor data, efallai yr hoffech ddysgu R. Ond rwy'n
argymell yn arbennig ddysgu iaith swyddogaethol fel Racket neu Elixir. Mae rhaglennu
swyddogaethol yn gofyn am fath gwahanol o feddwl, sy'n newid y ffordd rydych yn
meddwl am raglenni.

Pob lwc!


<a id="rhestr-termau"></a>

# Rhestr Termau

| Cymraeg | English |
| --- | --- |
| achos sylfaenol | base case |
| Adeiladydd | constructor |
| ailstrwythuro | refactoring |
| algorithm | algorithm |
| allbwn | output (noun) |
| allwedd | key |
| allwedd trefnu | sort key |
| allweddair | keyword |
| amgaead | encapsulation |
| amgáu | encapsulate |
| amgodio | encode |
| amgylchedd datblygu integredig | integrated development environment (IDE) |
| amnewid llinynnau | string substitution |
| amod | condition |
| amod cyson | invariant |
| amodol cadwynol | chained conditional |
| amodol nythol | nested conditional |
| anghyfnewidiol | immutable |
| anodi | annotate / comment (verb) |
| anogiad | prompt |
| arae | array |
| arallenwi | to alias / aliased |
| arbenigaeth | specialization |
| arddull rhaglennu swyddogaethol | functional programming style |
| bloc | block |
| Boole | boolean |
| cangen | branch |
| chwiliad deuaidd | binary search |
| chwiliad llinol | linear search |
| cod marw | dead code |
| copi bas | shallow copy |
| copi dwfn | deep copy |
| corff | body |
| cromfachau | parentheses / brackets |
| cromfachau cyrliog | curly braces |
| cromfachau sgwâr | square brackets |
| cronfa ddata | database |
| cronwr | accumulator |
| crynodeb | digest |
| cychwyn | initialize |
| cydgatenu | concatenation |
| cyfanrif | integer |
| cyfeiriad | reference |
| cyfeiriadur | directory |
| cyfeiriadur gwaith cyfredol | current working directory |
| cyfesurynnau | coordinates |
| cyffredinoli | generalization |
| cyflawniad | execution |
| cyfnewidiol | mutable |
| cyfresu | serialization |
| cyfrif | counter |
| cyfrifiant | computation |
| cyfwerth | equivalent |
| cymal | clause |
| cynfas | canvas |
| cynhenid | built-in |
| cynllun datblygu | development plan |
| cynorthwyydd rhithwir | virtual assistant |
| cynyddu | increment |
| cysonyn | constant |
| dadbacio | unpack |
| dadgyfresu | deserialization |
| dadl | argument |
| dadl allweddair | keyword argument |
| dadnamu | debugging / debug |
| dadnamu hwyaden rwber | rubber duck debugging |
| darfodedig | ephemeral |
| darganfod profion | test discovery |
| data cyfluniad | configuration data |
| datblygiad graddol | incremental development |
| datblygu dylunio-yn-gyntaf | design-first development |
| derbynnydd | receiver |
| detholiad | selection |
| deuair | bigram |
| diagram cyflwr | state diagram |
| diagram gwrthrych | object diagram |
| diagram pentwr | stack diagram |
| diffiniad swyddogaeth | function definition |
| dilyniant | sequence |
| dilysu | validate |
| dilysu mewnbwn | input validation |
| dirnadaeth rhestr | list comprehension |
| dirprwyo | delegation |
| disodli | override |
| diweddariad | update |
| dolen | loop |
| dolennu | loop (verb) |
| dosbarth | class |
| dosbarth plentyn | child class |
| dosbarth rhiant | parent class |
| dull | method |
| dull arbennig | special method |
| dull enghraifft | instance method |
| dull statig | static method |
| dychweliad | recursion |
| dychweliad anfeidrol | infinite recursion |
| dychweliadol | recursive |
| dychwelyd | return |
| dyfynodau | quotation marks |
| dylunio rhyngwyneb | interface design |
| dynodwr hunanddogfennu | self-documenting identifier |
| eitem | item (dictionary) |
| eithriad | exception |
| elfen | element |
| enghraifft | instance |
| enghreifftiad | instantiation |
| enghreifftio | instantiate |
| esbonyddiad | exponentiation |
| etifeddiaeth | inheritance |
| etifeddu | inherit |
| ffatri | factory |
| ffram | frame |
| ffug-hap | pseudorandom |
| ffwythiant | function (mathematical) |
| galwad dull | invocation (method call) |
| galwad swyddogaeth | function call |
| galwr | caller |
| geiriadur | dictionary |
| gorchymyn shell | shell command |
| gorlwytho gweithredydd | operator overloading |
| gosodiad | statement |
| gosodiad amodol | conditional statement |
| gosodiad mewnforio | import statement |
| gosodiad neilltuad | assignment statement |
| graff galwadau | call graph |
| gwalchwerth | sentinel / rogue value |
| gwall cystrawen | syntax error |
| gwall rhedeg | runtime error |
| gwall semantig | semantic error |
| gweithredydd | operator |
| gweithredydd didol | bitwise operator |
| gweithredydd dot | dot operator |
| gweithredydd modwlws | modulus operator |
| gweithredydd neilltuo estynedig | augmented assignment operator |
| gweithredydd perthynol | relational operator |
| gweithredydd rhesymegol | logical operator |
| gweithredydd rhifyddol | arithmetic operator |
| gweithredyn | operand |
| gwerth | value |
| gwerth absoliwt | absolute value |
| gwerth dychwelyd | return value |
| gwerth rhagosodedig | default value |
| gwerthuso | evaluate / evaluation |
| gwireddu | verify |
| gwrthrych | object |
| gwrthrych dosbarth | class object |
| gwrthrych enumerate | enumerate object |
| gwrthrych ffeil | file object |
| gwrthrych swyddogaeth | function object |
| gwrthrych zip | zip object |
| hanes galwadau | traceback |
| hashadwy | hashable |
| hidlo | filtering |
| hunaniaeth | identity |
| iaith ffurfiol | formal language |
| iaith naturiol | natural language |
| iaith wrthrych-gyfeiriadol | object-oriented language |
| is-set | subset |
| isreolwaith | procedure / subroutine |
| iteriad | iteration |
| lleihau | decrement |
| llif cyflawniad | flow of execution |
| llinell newydd | newline |
| llinyn | string |
| llinyn aml-linell | multiline string |
| llinyn dogfennu | docstring |
| llinyn-f | f-string |
| llinyn gwag | empty string |
| llwybr | path |
| llwybr absoliwt | absolute path |
| llwybr cymharol | relative path |
| llwyddo | pass (a test) |
| llyfrgell | library |
| mapio | mapping |
| math | type (kind of value) |
| math data | data type |
| methu | fail (a test) |
| mewnbwn | input (noun) |
| mewnforio | import (verb) |
| mewnoli | indent (verb) |
| mewnoliad | indentation |
| modd deuaidd | binary mode |
| model iaith fawr | large language model (LLM) |
| modiwl | module |
| mynegai | index |
| mynegiad | expression |
| mynegiad amodol | conditional expression |
| mynegiad Boole | boolean expression |
| mynegiad cynhyrchydd | generator expression |
| mynegiad rheolaidd | regular expression |
| n-air | n-gram |
| naid ffydd | leap of faith |
| nam | bug |
| neges wall | error message |
| neilltuad | assignment |
| neilltuo | assign (verb) |
| newidyn | variable |
| newidyn dolen | loop variable |
| newidyn dosbarth | class variable |
| newidyn eang | global variable |
| newidyn lleol | local variable |
| nod | character |
| nodyn | memo |
| ôl-amod | postcondition |
| pacio | pack |
| paramedr | parameter |
| parhaus | persistent |
| patrwm | pattern |
| penderfyniadol | deterministic |
| pennawd | header |
| penodwr fformat | format specifier |
| polymorffiaeth | polymorphism |
| prawf-ddata | test data |
| priodoledd | attribute |
| prototeip a chlwt | prototype and patch |
| pwynt arnawf | floating point |
| real | float / real number |
| rhag-amod | precondition |
| rhaglen | program |
| rhaglennu | programming (verb) |
| Rhaglennu Gwrthrych-gyfeiriadol | object-oriented programming |
| rhaglennydd | programmer |
| rhanadwy | divisible |
| rhaniad cyfanrif | integer division |
| rhestr | list |
| rhestr nythol | nested list |
| rhyngwyneb | interface |
| Rhyngwyneb Defnyddiwr Graffigol (GUI) | graphical user interface (GUI) |
| sgaffaldiau | scaffolding |
| sleisen | slice (noun) |
| sleisio | slicing |
| storfa allwedd-gwerth | key-value store |
| strwythur data | data structure |
| swyddogaeth | function (programming) |
| swyddogaeth amhur | impure function |
| swyddogaeth bur | pure function |
| swyddogaeth hash | hash function |
| sylwad | comment (in code) |
| sylweddoliad | implementation |
| tabl hash | hash table |
| talgrynnu | round (verb) |
| teclyn | widget |
| terfynydd | delimiter |
| trefn y gweithrediadau | order of operations |
| triair | trigram |
| trin ffeiliau | file handling |
| Turing-gyflawn | Turing complete |
| tŵpl | tuple |
| tŵpl enwebog | named tuple |
| unfath | identical |
| wedi'u trefnu'n llwyr | totally ordered |
