# Meddyliau Terfynol

Nid yw dysgu {term}`rhaglennu`'n hawdd, ond os ydych wedi cyrraedd cyn belled â hyn, rydych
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

Mae'r rhain yn defnyddio NumPy, SciPy, pandas, a {term}`llyfrgelloedd <llyfrgell>` Python eraill ar gyfer
gwyddor data a chyfrifiadura gwyddonol.

Mae'r llyfr hwn yn ceisio dod o hyd i gydbwysedd rhwng egwyddorion cyffredinol
rhaglennu a manylion Python. O ganlyniad, nid yw'n cynnwys pob nodwedd o'r iaith
Python. Am ragor am Python, a chyngor da ar sut i'w defnyddio, rwy'n argymell *Fluent
Python: Clear, Concise, and Effective Programming*, ail argraffiad gan Luciano
Ramalho, O'Reilly Media, 2022.

Ar ôl cyflwyniad i raglennu, cam nesaf cyffredin yw dysgu am {term}`strwythurau data <strwythur data>` ac
algorithmau. Mae gennyf waith ar y gweill ar y pwnc hwn, o'r enw *Data Structures and
Information Retrieval in Python*. Mae fersiwn electronig am ddim ar gael gan Green
Tea Press yn <https://greenteapress.com>.

Wrth i chi weithio ar {term}`raglenni <rhaglen>` mwy cymhleth, byddwch yn dod ar draws heriau newydd.
Efallai y byddwch yn ei chael hi'n ddefnyddiol adolygu'r adrannau yn y llyfr hwn am
{term}`ddadnamu <dadnamu>`. Yn arbennig, cofiwch Chwe R dadnamu ym Mhennod 12: darllen, rhedeg,
myfyrio, hwyaden-rwberu, cilio, a gorffwys.

Mae'r llyfr hwn yn awgrymu teclynnau i helpu gyda dadnamu, gan gynnwys y {term}`swyddogaethau <swyddogaeth>`
`print` a `repr`, y swyddogaeth `structshape` ym
{ref}`Mhennod 11 <section_debugging_11>` — a'r swyddogaethau {term}`cynhenid` `isinstance`,
`hasattr`, a `vars` ym Mhennod 14.

Mae hefyd yn awgrymu teclynnau ar gyfer profi rhaglenni, gan gynnwys y {term}`gosodiad`
`assert`, y {term}`modiwl` `doctest`, a'r modiwl `unittest`. Mae cynnwys profion yn eich
rhaglenni'n un o'r ffyrdd gorau o atal a chanfod gwallau, ac arbed amser dadnamu.

Ond y math gorau o ddadnamu yw'r math nad oes rhaid i chi ei wneud. Os defnyddiwch
broses ddatblygu raddol fel y disgrifiwyd ym Mhennod 6 — a phrofi wrth fynd — byddwch
yn gwneud llai o wallau ac yn dod o hyd iddynt yn gyflymach pan wnewch. Hefyd,
cofiwch {term}`amgaead` a {term}`chyffredinoli <cyffredinoli>` o Bennod 4, sy'n arbennig o ddefnyddiol pan fyddwch yn
datblygu cod mewn llyfrau nodiadau Jupyter.

Ar hyd y llyfr hwn, rwyf wedi awgrymu ffyrdd o ddefnyddio {term}`cynorthwywyr rhithwir <cynorthwyydd rhithwir>` i'ch
helpu i ddysgu, rhaglennu, a dadnamu. Rwy'n gobeithio eich bod yn gweld y teclynnau
hyn yn ddefnyddiol.

Yn ychwanegol at gynorthwywyr rhithwir fel ChatGPT, efallai yr hoffech hefyd ddefnyddio
teclyn fel Copilot sy'n awtogwblhau cod wrth i chi deipio. Ni argymhellais ddefnyddio'r
teclynnau hyn, yn wreiddiol, am y gallant fod yn llethol i ddechreuwyr. Ond efallai yr
hoffech eu harchwilio nawr.

Mae defnyddio teclynnau AI yn effeithiol yn gofyn am rywfaint o arbrofi a myfyrio i
ddod o hyd i lif sy'n gweithio i chi. Os ydych yn meddwl ei bod yn niwsans copïo cod
o ChatGPT i Jupyter, efallai y byddai'n well gennych rywbeth fel Copilot. Ond gall y
gwaith gwybyddol a wnewch i lunio {term}`anogiad` a dehongli'r ymateb fod mor werthfawr â'r
cod y mae'r teclyn yn ei gynhyrchu, yn yr un modd â {term}`dadnamu hwyaden rwber`.

Wrth i chi ennill profiad rhaglennu, efallai yr hoffech archwilio amgylcheddau
datblygu eraill. Rwy'n credu bod llyfrau nodiadau Jupyter yn lle da i ddechrau, ond
maent yn gymharol newydd ac nid ydynt mor eang eu defnydd ag {term}`amgylcheddau datblygu integredig <amgylchedd datblygu integredig>` confensiynol (IDE). Ar gyfer Python, mae'r IDEau mwyaf poblogaidd yn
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

---

[Think Python: 3rd Edition](https://allendowney.github.io/ThinkPython/index.html) gan
Allen B. Downey. Cyfieithiad Cymraeg gan Wayne Aubrey.

Hawlfraint 2024 [Allen B. Downey](https://allendowney.com). Trwydded testun: [Creative
Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/).
