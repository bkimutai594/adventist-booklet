#!/usr/bin/env python3
"""Build original English and Kiswahili Sabbath sermons for 2027."""

import json
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "app" / "assets" / "sermons" / "2027.json"

# title EN/SW, reading EN/SW, explanation EN/SW
SERMONS = [
    ("Sabbath: A Gift of Rest", "Sabato: Zawadi ya Pumziko", "Genesis 2:1-3", "Mwanzo 2:1-3",
     "Creation reaches a holy pause: God blesses time for rest and relationship. Sabbath is received before it is earned, reminding us that our worth is not measured by constant production.",
     "Uumbaji unafikia pumziko takatifu: Mungu anabariki muda wa pumziko na uhusiano. Sabato hupokelewa kabla haijastahiliwa, ikitukumbusha kuwa thamani yetu haipimwi kwa uzalishaji wa daima."),
    ("Sabbath: Freedom from Bondage", "Sabato: Uhuru Kutoka Utumwani", "Deuteronomy 5:12-15", "Kumbukumbu la Torati 5:12-15",
     "The command to rest is grounded in Israel's memory of slavery and deliverance. Sabbath refuses a system that treats people as tools; it gives workers, families, and strangers space to breathe.",
     "Amri ya kupumzika inategemea kumbukumbu ya Israeli ya utumwa na ukombozi. Sabato inakataa mfumo unaowachukulia watu kama vyombo; huwapa wafanyakazi, familia, na wageni nafasi ya kupumua."),
    ("Sabbath Delight and Compassion", "Furaha ya Sabato na Huruma", "Isaiah 58:13-14", "Isaya 58:13-14",
     "Isaiah links Sabbath delight with a life of justice and care. A holy day is not an escape from our neighbors; it renews us to honor God and serve people with generosity.",
     "Isaya anaunganisha furaha ya Sabato na maisha ya haki na kujali. Siku takatifu si kukimbia jirani zetu; hutufanya upya ili tumheshimu Mungu na kuwatumikia watu kwa ukarimu."),
    ("Jesus, Lord of the Sabbath", "Yesu, Bwana wa Sabato", "Mark 2:23-28", "Marko 2:23-28",
     "Jesus challenges Sabbath rules that burden the hungry and hide God's purpose. The day is a gift for human good, and its Lord leads us toward mercy, worship, and restoration.",
     "Yesu anapinga kanuni za Sabato zinazowalemea wenye njaa na kuficha kusudi la Mungu. Siku hii ni zawadi kwa manufaa ya watu, na Bwana wake hutuongoza kwenye rehema na urejesho."),
    ("Worship the Creator", "Mwabuduni Muumba", "Psalms 95:1-7", "Zaburi 95:1-7",
     "Sabbath worship turns our attention from possessions and achievement to the Creator who sustains life. Praise is more than singing; it is choosing to listen and live as God's people.",
     "Ibada ya Sabato huelekeza fikira zetu kutoka mali na mafanikio kwenda kwa Muumba anayehifadhi uhai. Sifa si kuimba tu; ni kuchagua kusikiliza na kuishi kama watu wa Mungu."),
    ("Trust God's Provision", "Tumaini Utoaji wa Mungu", "Exodus 16:22-30", "Kutoka 16:22-30",
     "The manna story teaches Israel to receive enough and trust God through a weekly rhythm. Sabbath practice resists hoarding and anxiety, while making room for gratitude and shared provision.",
     "Simulizi la mana linafundisha Israeli kupokea cha kutosha na kumtumaini Mungu katika mpangilio wa kila juma. Sabato hupinga ubinafsi na wasiwasi, huku ikifungua nafasi ya shukrani na kugawana."),
    ("A Sign of Belonging", "Ishara ya Uhusiano", "Ezekiel 20:19-20", "Ezekieli 20:19-20",
     "Ezekiel describes Sabbath as a sign that points people toward the God who makes them holy. The sign is not a badge for pride; it calls a community into a distinctive relationship with God.",
     "Ezekieli anaeleza Sabato kama ishara inayowaelekeza watu kwa Mungu anayewatakasa. Ishara hii si tuzo ya majivuno; huliita jumuiya kuwa na uhusiano wa pekee na Mungu."),
    ("Mercy Is Sabbath Work", "Rehema ni Kazi ya Sabato", "Mark 3:1-6", "Marko 3:1-6",
     "Jesus restores a man's hand while others watch for a reason to accuse. His question exposes the choice at the heart of Sabbath: do we protect appearances, or actively choose what gives life?",
     "Yesu anamponya mtu mkono huku wengine wakitafuta sababu ya kumshtaki. Swali lake linafunua uchaguzi wa Sabato: tutalinda mwonekano tu, au tutachagua tendo linaloleta uzima?"),
    ("Remember the Sabbath", "Ikumbuke Sabato", "Exodus 20:8-11", "Kutoka 20:8-11",
     "The command reaches beyond private devotion to include household members, workers, and animals. Sabbath rest is a shared practice that honors the Creator and protects the dignity of all.",
     "Amri hii inahusu zaidi ya ibada binafsi; inawahusisha watu wa nyumbani, wafanyakazi, na wanyama. Pumziko la Sabato ni tendo la pamoja linalomheshimu Muumba na kulinda utu wa wote."),
    ("Come to Jesus for Rest", "Njooni kwa Yesu Mpate Pumziko", "Matthew 11:28-30", "Mathayo 11:28-30",
     "Jesus welcomes the weary and offers a way of learning marked by gentleness. Sabbath can help us set down unnecessary burdens, receive care, and return to daily work with renewed compassion.",
     "Yesu anawakaribisha waliochoka na kutoa njia ya kujifunza yenye upole. Sabato hutusaidia kuweka chini mizigo isiyo ya lazima, kupokea utunzaji, na kurudi kazini kwa huruma mpya."),
    ("Healing on the Holy Day", "Uponyaji Katika Siku Takatifu", "John 5:1-9", "Yohana 5:1-9",
     "Jesus notices a man who has waited a long time and acts to restore him. The encounter calls Sabbath communities to see people, listen to their need, and make healing care part of worship.",
     "Yesu anamwona mtu aliyengoja kwa muda mrefu na kuchukua hatua ya kumrejesha. Tukio hili huyaita jumuiya za Sabato kuwaona watu, kusikiliza mahitaji yao, na kuingiza huduma ya uponyaji katika ibada."),
    ("Worship That Seeks Justice", "Ibada Inayotafuta Haki", "Amos 5:21-24", "Amosi 5:21-24",
     "Amos warns that songs and ceremonies cannot substitute for justice. Sabbath worship is truthful when it leads us to repair harm, deal fairly, and protect neighbors who are overlooked.",
     "Amosi anaonya kuwa nyimbo na sherehe haziwezi kuchukua nafasi ya haki. Ibada ya Sabato ni ya kweli inapotuchochea kurekebisha madhara, kutenda kwa haki, na kuwalinda jirani wanaopuuzwa."),
    ("The Rest God Promises", "Pumziko Ambalo Mungu Anaahidi", "Hebrews 4:1-11", "Waebrania 4:1-11",
     "Hebrews uses rest to speak about trusting God's promise and continuing in faith. Sabbath points beyond self-reliance: we receive God's grace today and keep walking toward the fullness God promises.",
     "Waebrania anatumia pumziko kueleza kumtumaini Mungu na kuendelea katika imani. Sabato huelekeza zaidi ya kujitegemea: tunapokea neema ya Mungu leo na kusonga kuelekea utimilifu wake."),
    ("Choose Whom You Will Serve", "Chagueni Mtakayemtumikia", "Joshua 24:14-18", "Yoshua 24:14-18",
     "Joshua asks the people to make their loyalty visible in daily life. Sabbath gives families and communities time to remember God's faithfulness and renew their choice to serve with integrity.",
     "Yoshua anawaomba watu waonyeshe uaminifu wao katika maisha ya kila siku. Sabato huyapa familia na jumuiya muda wa kukumbuka uaminifu wa Mungu na kufanya upya uamuzi wa kumtumikia kwa uadilifu."),
    ("Forgiveness That Frees", "Msamaha Unaoweka Huru", "Matthew 18:21-35", "Mathayo 18:21-35",
     "Jesus' parable contrasts received mercy with a refusal to show mercy. Forgiveness is not permission for continued harm; it is a commitment to release vengeance and seek truth, safety, and repair.",
     "Mfano wa Yesu unatofautisha rehema tuliyopokea na kukataa kuwahurumia wengine. Msamaha si ruhusa ya madhara kuendelea; ni kuachilia kisasi na kutafuta ukweli, usalama, na marekebisho."),
    ("Become a Neighbor", "Kuwa Jirani", "Luke 10:25-37", "Luka 10:25-37",
     "Jesus tells of a neighbor who crosses a boundary and pays attention to an injured stranger. Sabbath love is practical: it interrupts convenience so that another person's need is met.",
     "Yesu anasimulia kuhusu jirani anayevuka mpaka na kumjali mgeni aliyejeruhiwa. Upendo wa Sabato ni wa vitendo: huacha urahisi wetu ili kutimiza hitaji la mtu mwingine."),
    ("Stewards of God's World", "Wasimamizi wa Ulimwengu wa Mungu", "Psalms 24:1-6", "Zaburi 24:1-6",
     "The earth belongs to God, so human authority is stewardship rather than ownership without limits. Sabbath reminds us to receive creation with gratitude and care for the land and life entrusted to us.",
     "Dunia ni mali ya Mungu, kwa hiyo mamlaka ya watu ni uwakili, si umiliki usio na mipaka. Sabato hutukumbusha kupokea uumbaji kwa shukrani na kutunza ardhi na uhai tuliokabidhiwa."),
    ("Prayer That Keeps Asking", "Maombi Yanayoendelea Kuomba", "Luke 11:1-13", "Luka 11:1-13",
     "Jesus teaches his disciples to pray with trust and persistence. Prayer does not control God; it forms us to ask honestly, seek daily needs, forgive, and depend on God's generous care.",
     "Yesu anawafundisha wanafunzi kuomba kwa tumaini na kuendelea. Maombi hayamdhibiti Mungu; hutufundisha kuomba kwa kweli, kutafuta mahitaji ya kila siku, kusamehe, na kumtegemea Mungu."),
    ("Courage to Stand for Faith", "Ujasiri wa Kusimama Katika Imani", "Daniel 3:16-18", "Danieli 3:16-18",
     "The three friends remain faithful without demanding that God rescue them on their terms. Their courage teaches worship without compromise and hope that remains honest even when outcomes are uncertain.",
     "Vijana watatu walibaki waaminifu bila kumlazimisha Mungu awaokoe kwa masharti yao. Ujasiri wao hufundisha ibada isiyokubali kusaliti imani na tumaini la kweli hata matokeo yasipojulikana."),
    ("For Such a Time as This", "Kwa Ajili ya Wakati Kama Huu", "Esther 4:13-16", "Esta 4:13-16",
     "Esther faces risk and uses her position to seek the good of her people. Faithful courage considers both danger and responsibility, then acts with preparation, solidarity, and prayer.",
     "Esta alikabili hatari na kutumia nafasi yake kutafuta mema ya watu wake. Ujasiri wa imani huzingatia hatari na wajibu, kisha hutenda kwa maandalizi, umoja, na maombi."),
    ("God Is Near to the Brokenhearted", "Mungu Yu Karibu na Waliovunjika Moyo", "Psalms 34:17-19", "Zaburi 34:17-19",
     "The psalm does not promise that good people avoid trouble. It offers the assurance of God's nearness to those in pain and calls the faith community to become a compassionate presence too.",
     "Zaburi hii haihaahidi kuwa watu wema huepuka shida. Inatuhakikishia ukaribu wa Mungu kwa wenye maumivu na kuliita jumuiya ya imani kuwa uwepo wenye huruma pia."),
    ("Peace in the Storm", "Amani Katika Dhoruba", "Mark 4:35-41", "Marko 4:35-41",
     "The disciples' fear is real, and their questions are not hidden. Jesus' presence invites us to bring fear into prayer and to support one another instead of pretending that storms do not matter.",
     "Hofu ya wanafunzi ilikuwa halisi, na maswali yao hayakufichwa. Uwepo wa Yesu hutualika kuleta hofu katika maombi na kusaidiana badala ya kujifanya dhoruba hazina maana."),
    ("Resurrection Hope", "Tumaini la Ufufuo", "John 11:25-26", "Yohana 11:25-26",
     "Jesus speaks with Martha in the presence of grief and points her toward resurrection. Christian hope does not dismiss tears; it trusts that death and loss will not have the final word.",
     "Yesu anazungumza na Martha katikati ya maombolezo na kumwelekeza kwenye ufufuo. Tumaini la Kikristo halipuuzi machozi; linaamini kuwa mauti na hasara havitakuwa neno la mwisho."),
    ("Many Gifts, One Body", "Karama Nyingi, Mwili Mmoja", "1 Corinthians 12:4-11", "1 Wakorintho 12:4-11",
     "Paul teaches that different gifts come from one Spirit and are given for the common good. The church is strongest when every person is valued and gifts are used to serve, not compete.",
     "Paulo anafundisha kuwa karama tofauti hutoka kwa Roho mmoja na hutolewa kwa manufaa ya wote. Kanisa huwa imara kila mtu anapothaminiwa na karama kutumiwa kuhudumia, si kushindana."),
    ("The Spirit's Fruit in Us", "Tunda la Roho Ndani Yetu", "Galatians 5:22-26", "Wagalatia 5:22-26",
     "The Spirit forms qualities that make relationships life-giving: love, patience, gentleness, and self-control. These fruits grow through daily choices and are seen most clearly in how we treat others.",
     "Roho huumba sifa zinazofanya mahusiano yalete uzima: upendo, subira, upole, na kiasi. Matunda haya hukua kupitia maamuzi ya kila siku na kuonekana tunavyowatendea wengine."),
    ("Keep the Unity of the Spirit", "Linda Umoja wa Roho", "Ephesians 4:1-6", "Waefeso 4:1-6",
     "Unity is sustained through humility, patience, and truthful love, not by pretending differences do not exist. Sabbath fellowship gives us practice in belonging together while honoring one another.",
     "Umoja hudumishwa kwa unyenyekevu, subira, na upendo wa kweli, si kwa kujifanya tofauti hazipo. Ushirika wa Sabato hutufundisha kuwa pamoja huku tukiheshimiana."),
    ("Generosity That Gives Thanks", "Ukarimu Unaotoa kwa Shukrani", "2 Corinthians 9:6-11", "2 Wakorintho 9:6-11",
     "Paul presents generosity as a willing response, not pressure or a way to buy God's favor. God provides so that people can share freely and meet needs with gratitude.",
     "Paulo anaeleza ukarimu kuwa jibu la hiari, si shinikizo wala njia ya kununua kibali cha Mungu. Mungu hutupatia ili tushiriki kwa hiari na kutimiza mahitaji kwa shukrani."),
    ("Love Is Patient and Kind", "Upendo ni Mvumilivu na Mwema", "1 Corinthians 13:4-7", "1 Wakorintho 13:4-7",
     "Paul describes love by its actions: patience, kindness, truth, and endurance. These qualities challenge selfishness and give families and congregations a practical pattern for faithful relationships.",
     "Paulo anaeleza upendo kwa matendo yake: subira, wema, ukweli, na uvumilivu. Sifa hizi hupinga ubinafsi na kuyapa familia na makanisa mfano wa mahusiano ya uaminifu."),
    ("A Christ-Shaped Home", "Nyumba Inayoongozwa na Kristo", "Colossians 3:12-17", "Wakolosai 3:12-17",
     "Paul's instructions begin with compassion, humility, forgiveness, and love. A Christ-shaped home is not perfect; it is a place where people practice respect, repair harm, and share gratitude.",
     "Maelekezo ya Paulo huanza kwa huruma, unyenyekevu, msamaha, na upendo. Nyumba inayoongozwa na Kristo si kamilifu; ni mahali pa kuheshimiana, kurekebisha makosa, na kushukuru pamoja."),
    ("Sent to Make Disciples", "Tumetumwa Kufanya Wanafunzi", "Matthew 28:18-20", "Mathayo 28:18-20",
     "Jesus' commission joins going, teaching, and his continuing presence. Mission is not coercion; it is sharing good news through service, respectful witness, and a life shaped by Jesus' teaching.",
     "Agizo la Yesu linaunganisha kwenda, kufundisha, na uwepo wake unaoendelea. Utume si kulazimisha; ni kushiriki habari njema kwa huduma, ushuhuda wa heshima, na maisha yanayoongozwa na Yesu."),
    ("The Cost and Joy of Discipleship", "Gharama na Furaha ya Ufuasi", "Luke 9:23-26", "Luka 9:23-26",
     "Jesus describes discipleship as a daily choice to follow his way rather than be ruled by status or self-protection. The cross-shaped life is costly, but it leads toward a deeper, generous purpose.",
     "Yesu anaeleza ufuasi kuwa uchaguzi wa kila siku wa kufuata njia yake badala ya kutawaliwa na cheo au kujilinda. Maisha ya msalaba yana gharama, lakini huleta kusudi la ukarimu."),
    ("Prayer and the Peace of God", "Maombi na Amani ya Mungu", "Philippians 4:4-9", "Wafilipi 4:4-9",
     "Paul encourages prayer, gratitude, and attention to what is true and worthy. This is not a command to hide anxiety; it offers practices that help us seek support and meet distress with faith.",
     "Paulo anahimiza maombi, shukrani, na kutafakari yaliyo ya kweli na yenye thamani. Hii si amri ya kuficha wasiwasi; ni mazoea yanayotusaidia kutafuta msaada na kukabili shida kwa imani."),
    ("Leadership That Serves", "Uongozi Unaotumikia", "John 13:12-17", "Yohana 13:12-17",
     "Jesus takes the role of a servant and tells his disciples to follow his example. Christian leadership is measured by care and humility, not control; every role can become an opportunity to serve.",
     "Yesu alichukua nafasi ya mtumishi na kuwaambia wanafunzi wafuate mfano wake. Uongozi wa Kikristo hupimwa kwa kujali na unyenyekevu, si kutawala; kila jukumu linaweza kuwa huduma."),
    ("Do Justice, Love Mercy", "Tenda Haki, Penda Rehema", "Micah 6:6-8", "Mika 6:6-8",
     "Micah summarizes faithful life as justice, mercy, and humble walk with God. These are not abstract ideals: they shape fair decisions, compassionate relationships, and courage to correct what harms others.",
     "Mika anafupisha maisha ya imani kuwa haki, rehema, na kutembea kwa unyenyekevu na Mungu. Haya si mawazo tu; huongoza maamuzi ya haki, mahusiano ya huruma, na ujasiri wa kurekebisha madhara."),
    ("Held by God's Love", "Kushikiliwa na Upendo wa Mungu", "Romans 8:31-39", "Warumi 8:31-39",
     "Paul names real threats and suffering but insists they cannot separate believers from God's love in Christ. This promise offers courage to endure and compassion toward others in hard seasons.",
     "Paulo anataja hatari na mateso halisi lakini anasisitiza haviwezi kuwatenga waumini na upendo wa Mungu katika Kristo. Ahadi hii hutia ujasiri wa kuvumilia na huruma kwa wanaopitia shida."),
    ("The Bread of Life", "Mkate wa Uzima", "John 6:35-40", "Yohana 6:35-40",
     "Jesus points beyond physical bread to the life and welcome found in him. The church is called to receive this gift and also care about the concrete hunger and needs of its neighbors.",
     "Yesu anaelekeza zaidi ya mkate wa mwili kwenye uzima na karibisho vinavyopatikana kwake. Kanisa limeitwa kupokea zawadi hii na pia kujali njaa na mahitaji halisi ya jirani."),
    ("Faith That Works Through Love", "Imani Itendayo Kazi kwa Upendo", "James 2:14-18", "Yakobo 2:14-18",
     "James challenges faith that offers kind words while ignoring urgent needs. Good works do not purchase salvation; they make living trust visible through practical compassion and justice.",
     "Yakobo anapinga imani inayotoa maneno mazuri huku ikipuuza mahitaji ya haraka. Matendo mema hayanunui wokovu; huonyesha imani hai kupitia huruma na haki ya vitendo."),
    ("A Hope That Does Not Shame", "Tumaini Lisiloleta Aibu", "Romans 5:1-5", "Warumi 5:1-5",
     "Paul connects hope with God's love and the Spirit's presence, even amid trouble. The church can accompany people in suffering without blaming them, offering patient care and shared hope.",
     "Paulo anaunganisha tumaini na upendo wa Mungu na uwepo wa Roho hata katikati ya shida. Kanisa linaweza kuandamana na wanaoteseka bila kuwalaumu, likitoa huduma ya subira na tumaini la pamoja."),
    ("The Good Shepherd Knows Us", "Mchungaji Mwema Anatufahamu", "John 10:10-16", "Yohana 10:10-16",
     "Jesus contrasts caring leadership with voices that exploit and scatter. The Good Shepherd knows his people and gives himself for them; Christian communities should protect the vulnerable and build trust.",
     "Yesu anatofautisha uongozi wa kujali na sauti zinazotumia watu na kuwatawanya. Mchungaji Mwema anawajua watu wake na kujitoa kwao; jumuiya za Kikristo zilinde walio hatarini na kujenga tumaini."),
    ("A Sabbath of Reconciliation", "Sabato ya Upatanisho", "Matthew 5:23-24", "Mathayo 5:23-24",
     "Jesus connects worship with making peace where relationships are broken. Reconciliation may require honesty, accountability, and safety; Sabbath gives us time to seek a faithful next step.",
     "Yesu anaunganisha ibada na kufanya amani pale mahusiano yalipovunjika. Upatanisho unaweza kuhitaji ukweli, kuwajibika, na usalama; Sabato hutupa muda wa kutafuta hatua ya uaminifu."),
    ("The Sabbath and New Creation", "Sabato na Uumbaji Mpya", "Revelation 21:1-5", "Ufunuo wa Yohana 21:1-5",
     "The biblical story moves toward God's renewal of creation and the end of suffering. Sabbath gives a weekly glimpse of that hope and a reason to practice healing, welcome, and care now.",
     "Simulizi la Biblia linaelekea kwenye kufanywa upya kwa uumbaji na mwisho wa mateso. Sabato hutupa taswira ya tumaini hilo kila juma na sababu ya kutenda uponyaji, ukaribisho, na kujali sasa."),
    ("A Light the Darkness Cannot Overcome", "Nuru Isiyoshindwa na Giza", "John 1:1-5", "Yohana 1:1-5",
     "John proclaims Christ as life and light present in a dark world. The church does not deny injustice or sorrow; it bears witness to hope by telling truth and serving people in need.",
     "Yohana anamtangaza Kristo kuwa uzima na nuru iliyopo katika dunia yenye giza. Kanisa halikatai dhuluma au huzuni; hushuhudia tumaini kwa kusema ukweli na kuwahudumia wenye mahitaji."),
    ("Grace at the Cross", "Neema Msalabani", "Luke 23:32-43", "Luka 23:32-43",
     "At the cross, Jesus responds to a condemned man's plea with a promise of belonging. Grace meets people in their need, while the cross also exposes the violence and injustice that must be resisted.",
     "Msalabani, Yesu alimjibu mtu aliyehukumiwa kwa ahadi ya kukaribishwa. Neema hukutana na watu katika mahitaji yao, na msalaba hufunua ukatili na dhuluma zinazopaswa kupingwa."),
    ("Serve the Least of These", "Watumikieni Walio Wadogo", "Matthew 25:31-40", "Mathayo 25:31-40",
     "Jesus identifies himself with people who are hungry, displaced, sick, or imprisoned. Sabbath compassion becomes concrete when congregations notice overlooked neighbors and respond with dignity and practical help.",
     "Yesu anajitambulisha na wenye njaa, waliokimbia makazi, wagonjwa, na wafungwa. Huruma ya Sabato huonekana makanisa yanapowaona jirani waliopuuzwa na kuwasaidia kwa heshima na vitendo."),
    ("Truthfulness in Every Word", "Ukweli Katika Kila Neno", "Matthew 5:33-37", "Mathayo 5:33-37",
     "Jesus calls his followers to speech that can be trusted without elaborate performance. Integrity grows when our yes and no are honest and when we repair harm caused by careless words.",
     "Yesu anawaita wafuasi wake kusema kwa uaminifu bila kujifanya. Uadilifu hukua tunaposema ndiyo na hapana kwa kweli na kurekebisha madhara ya maneno yasiyofikiriwa."),
    ("Caring for Creation", "Kutunza Uumbaji", "Genesis 2:14-15", "Mwanzo 2:14-15",
     "Human beings are placed in the garden to serve and protect it. Sabbath rest can renew our responsibility to care for land, water, animals, and the communities who depend on them.",
     "Wanadamu waliwekwa bustanini ili kuitunza na kuilinda. Pumziko la Sabato linaweza kufanya upya wajibu wetu wa kutunza ardhi, maji, wanyama, na jumuiya zinazovitegemea."),
    ("Cast Your Cares on God", "Mkabidhi Mungu Mahangaiko Yako", "1 Peter 5:6-10", "1 Petro 5:6-10",
     "Peter joins humility with entrusting anxiety to God and standing with one another. Faith includes asking for help and offering it, trusting that hardship is real but not the whole story.",
     "Petro anaunganisha unyenyekevu na kumkabidhi Mungu wasiwasi na kusimama pamoja. Imani inajumuisha kuomba na kutoa msaada, tukijua shida ni halisi lakini si simulizi lote."),
    ("A Table of Welcome", "Meza ya Ukaribisho", "Luke 14:12-14", "Luka 14:12-14",
     "Jesus challenges hospitality that only rewards friends and people who can repay us. Sabbath fellowship reflects God's welcome when we make room for those often left outside our tables.",
     "Yesu anapinga ukarimu unaowazawadia marafiki na watu wanaoweza kulipa. Ushirika wa Sabato huonyesha karibisho la Mungu tunapowapa nafasi waliopuuzwa kwenye meza zetu."),
    ("Give Thanks in All Circumstances", "Shukuruni Katika Hali Zote", "1 Thessalonians 5:16-24", "1 Wathesalonike 5:16-24",
     "Paul's call to gratitude is not a demand to call suffering good. It is a practice of noticing God's gifts, praying honestly, testing what is true, and supporting one another through change.",
     "Wito wa Paulo wa kushukuru si amri ya kusema mateso ni mema. Ni mazoea ya kutambua zawadi za Mungu, kuomba kwa kweli, kupima yaliyo sahihi, na kusaidiana wakati wa mabadiliko."),
    ("Love That Makes Disciples", "Upendo Unaofanya Wanafunzi", "John 13:34-35", "Yohana 13:34-35",
     "Jesus makes love the recognizable mark of his disciples. Sabbath worship is credible when the congregation practices patient care, welcomes difference, and treats each person as worthy of dignity.",
     "Yesu anafanya upendo kuwa alama inayotambulisha wanafunzi wake. Ibada ya Sabato huaminika kanisa linapojali kwa subira, kukaribisha tofauti, na kumheshimu kila mtu."),
    ("God's Word Guides Our Steps", "Neno la Mungu Huongoza Hatua Zetu", "Psalms 119:105-112", "Zaburi 119:105-112",
     "The psalm portrays God's word as light for the next step, not a shortcut that removes every hard choice. Scripture shapes discernment as we pray, seek counsel, and act with integrity.",
     "Zaburi inaonyesha neno la Mungu kuwa nuru ya hatua inayofuata, si njia ya mkato inayoondoa maamuzi magumu. Maandiko huongoza upambanuzi tunapoomba, kutafuta ushauri, na kutenda kwa uadilifu."),
    ("The Promise of God's Presence", "Ahadi ya Uwepo wa Mungu", "Matthew 28:18-20", "Mathayo 28:18-20",
     "Jesus' final promise is presence with his followers as they teach and serve. Sabbath sends worshipers back into the week with courage to live his way and accompany others.",
     "Ahadi ya mwisho ya Yesu ni kuwa pamoja na wafuasi wake wanapofundisha na kutumikia. Sabato huwatuma waabudu waingie wiki mpya kwa ujasiri wa kuishi njia yake na kuandamana na wengine."),
]


def build() -> dict:
    first_sabbath = date(2027, 1, 2)
    sermons = []
    for index, (title_en, title_sw, reading_en, reading_sw, body_en, body_sw) in enumerate(SERMONS):
        sabbath = first_sabbath + timedelta(days=index * 7)
        sermons.append(
            {
                "id": f"sabbath-{sabbath.isoformat()}",
                "date": sabbath.isoformat(),
                "title": {"en": title_en, "sw": title_sw},
                "readings": {"en": reading_en, "sw": reading_sw},
                "explanation": {
                    "en": (
                        f"{body_en} Let this Sabbath message shape time for worship, "
                        "rest, and practical care for others. Choose one way to carry "
                        "its teaching into the coming week."
                    ),
                    "sw": (
                        f"{body_sw} Ujumbe huu wa Sabato uongoze muda wa ibada, "
                        "pumziko, na kuwajali wengine kwa vitendo. Chagua njia moja "
                        "ya kuishi fundisho hili katika wiki ijayo."
                    ),
                },
            }
        )
    return {
        "year": 2027,
        "title": {
            "en": "Sabbath Sermons for the Year",
            "sw": "Mahubiri ya Sabato kwa Mwaka",
        },
        "sermons": sermons,
        "license": "Original sermon outlines and explanations by Adventist Booklet contributors; Scripture references only.",
    }


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(build(), ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {OUTPUT.relative_to(ROOT)} with {len(SERMONS)} sermons.")


if __name__ == "__main__":
    main()
