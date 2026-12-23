#!/usr/bin/env python3
"""Build the original, bilingual 2027 daily devotional series."""

import json
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "app" / "assets" / "devotionals" / "2027.json"

# Each passage is revisited for a week through seven different devotional
# practices. The final theme begins on the final day of the 2027 calendar.
THEMES = [
    ("Life Begins with God", "Uhai Huanzia kwa Mungu", "Genesis 1:1-5", "Mwanzo 1:1-5",
     "Genesis opens by placing God before everything that exists. Creation is not an accident without meaning; life is received from the One who brings light and order.",
     "Mwanzo huanza kwa kumweka Mungu kabla ya kila kitu kilichopo. Uumbaji si tukio lisilo na maana; uhai unatoka kwa Yeye anayeleta nuru na utaratibu."),
    ("Called to Take a Step", "Kuitwa Kuchukua Hatua", "Genesis 12:1-4", "Mwanzo 12:1-4",
     "Abram's journey begins with a call and a promise, not a complete map. Faith often means taking the next clear step while entrusting the unknown future to God.",
     "Safari ya Abramu inaanza kwa wito na ahadi, si ramani kamili. Imani mara nyingi ni kuchukua hatua inayofuata huku tukimkabidhi Mungu mambo ya baadaye tusiyoyajua."),
    ("Choosing Forgiveness", "Kuchagua Kusamehe", "Genesis 50:15-21", "Mwanzo 50:15-21",
     "Joseph does not deny the harm done to him, yet he refuses to answer it with revenge. Forgiveness makes room for truth, mercy, and a future not controlled by past injury.",
     "Yusufu hakuficha ubaya aliofanyiwa, lakini alikataa kulipiza kisasi. Msamaha huweka nafasi kwa ukweli, rehema, na maisha ya baadaye yasiyotawaliwa na maumivu ya zamani."),
    ("Courage in Uncertainty", "Ujasiri Wakati wa Kutokuwa na Uhakika", "Exodus 14:10-14", "Kutoka 14:10-14",
     "At the sea, fear makes escape seem impossible. Moses calls the people to remember that panic is not the only response; they can become still, seek God's help, and move when led.",
     "Kando ya bahari, hofu ilifanya njia ya kutoroka ionekane haipo. Musa aliwakumbusha watu kuwa hofu si jibu pekee; wangeweza kutulia, kutafuta msaada wa Mungu, na kusonga anapowaongoza."),
    ("Keep Love at the Center", "Weka Upendo Katikati", "Deuteronomy 6:4-9", "Kumbukumbu la Torati 6:4-9",
     "Israel is asked to love God wholeheartedly and to carry that teaching into ordinary routines. Faith grows when what we value shapes our conversations, habits, and care for one another.",
     "Israeli waliitwa kumpenda Mungu kwa moyo wote na kuingiza mafundisho hayo katika shughuli za kawaida. Imani hukua tunapoweka maadili hayo katika mazungumzo, mazoea, na kujali wengine."),
    ("Strength for the Next Step", "Nguvu kwa Hatua Inayofuata", "Joshua 1:6-9", "Yoshua 1:6-9",
     "Joshua faces responsibility after a season of change. Courage is not pretending that a task is easy; it is acting faithfully while remembering God's presence and returning to wise instruction.",
     "Yoshua alikabili wajibu baada ya kipindi cha mabadiliko. Ujasiri si kujifanya kazi ni rahisi; ni kutenda kwa uaminifu huku tukikumbuka uwepo wa Mungu na kufuata mafundisho mema."),
    ("Faithful Friendship", "Urafiki Mwaminifu", "Ruth 1:15-18", "Ruthu 1:15-18",
     "Ruth's promise is costly loyalty expressed through presence and shared hardship. Faithful friendship does not fix every problem, but it refuses to abandon someone who needs companionship.",
     "Ahadi ya Ruthu ni uaminifu wenye gharama unaoonekana katika kuwa pamoja na kushiriki shida. Urafiki mwaminifu hauondoi kila tatizo, lakini humwacha mtu anayehitaji ushirika peke yake."),
    ("Learning to Listen", "Kujifunza Kusikiliza", "1 Samuel 3:1-10", "1 Samueli 3:1-10",
     "Samuel learns to listen with help from Eli. Spiritual attentiveness can grow through patience, Scripture, and the wisdom of trusted people; we do not need to understand everything at once.",
     "Samweli alijifunza kusikiliza kwa msaada wa Eli. Usikivu wa kiroho hukua kwa subira, Maandiko, na hekima ya watu tunaowaamini; si lazima tuelewe kila kitu mara moja."),
    ("God Meets Us in Weariness", "Mungu Hukutana Nasi Katika Uchovu", "1 Kings 19:9-13", "1 Wafalme 19:9-13",
     "Elijah is exhausted and overwhelmed. God meets him without reducing his struggle to a lack of faith; rest, food, honest speech, and a quiet encounter all matter in restoration.",
     "Eliya alikuwa amechoka na kulemewa. Mungu hakupuuza shida yake wala kusema ni ukosefu wa imani; mapumziko, chakula, kusema ukweli, na kukutana na Mungu kwa utulivu vyote ni muhimu."),
    ("Guided and Cared For", "Kuongozwa na Kutunzwa", "Psalms 23:1-6", "Zaburi 23:1-6",
     "The shepherd image describes guidance, provision, and presence through both peaceful and frightening places. Trust does not promise a trouble-free road; it remembers we are not abandoned on it.",
     "Picha ya mchungaji inaonyesha uongozi, riziki, na uwepo katika nyakati za amani na za kutisha. Kumtumaini Mungu hakuahidi njia isiyo na shida; hutukumbusha kuwa hatuko peke yetu."),
    ("A Refuge in Trouble", "Kimbilio Wakati wa Shida", "Psalms 46:1-3", "Zaburi 46:1-3",
     "The psalm names upheaval honestly and still calls God a present refuge. Faith is not denial of danger; it is finding steadiness, community, and help while facing what is real.",
     "Zaburi hii inataja misukosuko waziwazi na bado inamwita Mungu kimbilio lililo karibu. Imani si kukataa hatari; ni kupata uthabiti, ushirika, na msaada tunapokabili hali halisi."),
    ("A Renewed Heart", "Moyo Unaofanywa Upya", "Psalms 51:10-12", "Zaburi 51:10-12",
     "The prayer asks for inner renewal, not a polished appearance. Honest confession opens us to change, restored joy, and a willing spirit that can choose a different way forward.",
     "Ombi hili linatafuta kufanywa upya ndani, si mwonekano mzuri wa nje. Kukiri kwa kweli hufungua nafasi ya mabadiliko, furaha mpya, na moyo unaochagua njia bora mbele."),
    ("Shelter and Trust", "Makao na Tumaini", "Psalms 91:1-4", "Zaburi 91:1-4",
     "The image of shelter offers closeness and security in a dangerous world. It is an invitation to trust God, not a guarantee that faithful people will never face illness, loss, or harm.",
     "Picha ya makao inaonyesha ukaribu na usalama katika dunia yenye hatari. Ni mwaliko wa kumtumaini Mungu, si ahadi kwamba waaminifu hawatakabili ugonjwa, hasara, au madhara."),
    ("Help for the Journey", "Msaada Katika Safari", "Psalms 121:1-8", "Zaburi 121:1-8",
     "The traveler looks beyond the hills for help and remembers the Creator's attentive care. God's keeping is described across ordinary movement, work, rest, departure, and return.",
     "Msafiri hutazama zaidi ya milima kutafuta msaada na kukumbuka utunzaji wa Muumba. Ulinzi wa Mungu unaonekana katika safari, kazi, mapumziko, kuondoka, na kurudi."),
    ("Trust Beyond Your Own View", "Tumaini Linalopita Uelewa Wako", "Proverbs 3:5-6", "Mithali 3:5-6",
     "Wisdom invites trust in God while warning against treating our limited perspective as complete. Seeking God's way includes prayer, humility, counsel, and choices shaped by what is right.",
     "Hekima hualika tumaini kwa Mungu na kutuonya tusidhani uelewa wetu mdogo ni kamili. Kutafuta njia ya Mungu kunahusisha maombi, unyenyekevu, ushauri, na maamuzi ya haki."),
    ("Strength for the Weary", "Nguvu kwa Waliochoka", "Isaiah 40:28-31", "Isaya 40:28-31",
     "Isaiah speaks to people who feel their strength running out. Hope does not shame tiredness; it points toward God's enduring strength and the possibility of receiving enough for today's steps.",
     "Isaya anazungumza na watu wanaohisi nguvu zao zimeisha. Tumaini haliaibishi uchovu; hutuelekeza kwa nguvu za Mungu zisizoisha na msaada wa kutosha kwa hatua za leo."),
    ("Known and Called by Name", "Kujulikana na Kuitwa kwa Jina", "Isaiah 43:1-3", "Isaya 43:1-3",
     "The promise speaks to a people passing through danger, not around it. Their identity rests in being known and valued by God, so hardship does not have the final word about who they are.",
     "Ahadi hii ilitolewa kwa watu waliokuwa wakipitia hatari, si kuikwepa. Utambulisho wao ulitokana na kujulikana na kuthaminiwa na Mungu; kwa hiyo shida hazikuamua thamani yao."),
    ("Hope with Patience", "Tumaini Lenye Subira", "Jeremiah 29:11-13", "Yeremia 29:11-13",
     "These words were addressed to people living through a long exile, not promising instant success. They call the community to seek God faithfully and build hope through patient, shared life.",
     "Maneno haya yaliwaelekezwa watu waliokuwa uhamishoni kwa muda mrefu, si ahadi ya mafanikio ya haraka. Yanaita jumuiya kumtafuta Mungu kwa uaminifu na kujenga tumaini kwa subira."),
    ("A Life of Justice and Mercy", "Maisha ya Haki na Rehema", "Micah 6:6-8", "Mika 6:6-8",
     "Micah turns attention from impressive religious display to justice, mercy, and humble life with God. Worship becomes credible when it shapes how we treat neighbors and people with less power.",
     "Mika anaelekeza fikira kutoka ibada ya kujionyesha kwenda kwenye haki, rehema, na kutembea kwa unyenyekevu na Mungu. Ibada huonekana ya kweli inapoongoza namna tunavyowatendea wengine."),
    ("Joy That Endures", "Furaha Inayodumu", "Habakkuk 3:17-19", "Habakuki 3:17-19",
     "Habakkuk imagines severe loss and still chooses hope in God. This is not a command to hide grief; it is a testimony that sorrow and trust can exist together.",
     "Habakuki anawazia hasara kubwa na bado anachagua kumtumaini Mungu. Hii si amri ya kuficha huzuni; ni ushuhuda kwamba huzuni na tumaini vinaweza kuwepo pamoja."),
    ("The Blessing of the Humble", "Baraka kwa Wanyenyekevu", "Matthew 5:1-12", "Mathayo 5:1-12",
     "Jesus calls blessed people the world may overlook: the grieving, merciful, humble, and peacemaking. God's kingdom measures life differently from status, force, or public applause.",
     "Yesu anawaita wenye baraka watu ambao dunia inaweza kuwapuuza: wanaoomboleza, wenye rehema, wanyenyekevu, na wapatanishi. Ufalme wa Mungu hupima maisha tofauti na cheo au sifa."),
    ("Freedom from Worry", "Uhuru Kutokana na Wasiwasi", "Matthew 6:25-34", "Mathayo 6:25-34",
     "Jesus notices real needs and points to God's care in creation. He does not forbid planning; he invites us not to let tomorrow's fear consume today's attention and faithful action.",
     "Yesu aliona mahitaji halisi na akaelekeza kwenye utunzaji wa Mungu katika uumbaji. Hakukataza kupanga; alitualika tusiruhusu hofu ya kesho itutawale leo."),
    ("Rest for the Burdened", "Pumziko kwa Waliobebeshwa Mizigo", "Matthew 11:28-30", "Mathayo 11:28-30",
     "Jesus offers rest to those carrying heavy loads and describes a gentle way of learning from him. Rest includes receiving help, setting down needless burdens, and walking at a sustainable pace.",
     "Yesu anawapa pumziko waliobeba mizigo mizito na anatualika kujifunza kwake kwa upole. Pumziko linahusisha kupokea msaada, kuacha mizigo isiyo ya lazima, na kutembea kwa mwendo unaowezekana."),
    ("Faith in the Storm", "Imani Katika Dhoruba", "Matthew 14:22-33", "Mathayo 14:22-33",
     "The disciples' fear and Peter's wavering are part of the story. Jesus meets them in danger; faith can include calling for help when courage falters.",
     "Hofu ya wanafunzi na kusitasita kwa Petro ni sehemu ya simulizi. Yesu alikutana nao hatarini; imani inaweza kujumuisha kuomba msaada ujasiri unapopungua."),
    ("Peace in the Storm", "Amani Katika Dhoruba", "Mark 4:35-41", "Marko 4:35-41",
     "The storm exposes the disciples' fear and their questions about Jesus. The passage invites honest prayer amid uncertainty and trust that fear does not have to make every decision.",
     "Dhoruba ilifunua hofu ya wanafunzi na maswali yao kumhusu Yesu. Kifungu hiki hualika maombi ya kweli katikati ya kutokuwa na uhakika na tumaini lisilotawaliwa na hofu."),
    ("Love Becomes a Neighbor", "Upendo Humfanya Mtu Kuwa Jirani", "Luke 10:25-37", "Luka 10:25-37",
     "Jesus shifts the question from identifying who deserves care to becoming a neighbor through action. Compassion crosses social boundaries and makes time for another person's need.",
     "Yesu alibadili swali kutoka kutambua anayestahili msaada kwenda kuwa jirani kwa matendo. Huruma huvuka mipaka ya kijamii na hutenga muda kwa mahitaji ya mwingine."),
    ("Welcomed Home", "Kukaribishwa Nyumbani", "Luke 15:17-24", "Luka 15:17-24",
     "The returning son comes with a prepared confession, but the father moves toward him with welcome. Grace does not call harm good; it opens a way back to relationship and new responsibility.",
     "Mwana aliyerudi alikuwa amejitayarisha kukiri, lakini baba yake alimkaribisha. Neema haisemi ubaya ni mzuri; hufungua njia ya kurejesha uhusiano na kuwajibika upya."),
    ("Light in the Darkness", "Nuru Gizani", "John 1:1-5", "Yohana 1:1-5",
     "John presents Christ as the Word and source of life, with light that darkness cannot overcome. Christian hope is grounded not in denial of darkness but in God's presence within it.",
     "Yohana anamweleza Kristo kama Neno na chanzo cha uzima, ambaye nuru yake giza haliwezi kuishinda. Tumaini la Kikristo halikatai giza bali hutegemea uwepo wa Mungu ndani yake."),
    ("Love That Gives", "Upendo Unaotoa", "John 3:16-17", "Yohana 3:16-17",
     "The passage centers God's action in giving and saving rather than condemning. Receiving this love invites gratitude, humility, and a generous way of treating other people.",
     "Kifungu hiki kinaweka mbele tendo la Mungu la kutoa na kuokoa badala ya kuhukumu. Kupokea upendo huu hutualika kuwa na shukrani, unyenyekevu, na ukarimu kwa wengine."),
    ("The Good Shepherd", "Mchungaji Mwema", "John 10:10-11", "Yohana 10:10-11",
     "Jesus describes leadership through care and self-giving, not exploitation. His example helps us recognize trustworthy guidance and become people who protect rather than use others.",
     "Yesu anaeleza uongozi kwa kujali na kujitoa, si kutumia wengine. Mfano wake hutusaidia kutambua uongozi mwaminifu na kuwa watu wanaolinda badala ya kuwanyonya wengine."),
    ("Remain in Love", "Kukaa Katika Upendo", "John 15:1-8", "Yohana 15:1-8",
     "The vine image describes life nourished through connection with Christ. Fruit grows from continuing relationship, not anxious performance; prayer and love shape the visible result.",
     "Picha ya mzabibu inaeleza maisha yanayopata nguvu kwa kuunganishwa na Kristo. Matunda hukua kutokana na uhusiano unaoendelea, si juhudi za wasiwasi; maombi na upendo huonekana."),
    ("Faith amid Questions", "Imani Katikati ya Maswali", "John 20:24-29", "Yohana 20:24-29",
     "Thomas's questions are included rather than erased from the story. Jesus meets the disciples with peace, showing that honest searching can become part of a deeper faith.",
     "Maswali ya Tomaso hayakufutwa katika simulizi. Yesu aliwakuta wanafunzi kwa amani, akionyesha kuwa kutafuta kwa uaminifu kunaweza kuwa sehemu ya imani inayokua."),
    ("A Community That Shares", "Jumuiya Inayoshirikiana", "Acts 2:42-47", "Matendo ya Mitume 2:42-47",
     "The early believers grow through teaching, prayer, shared meals, and practical generosity. Community is more than gathering; it is a pattern of mutual care and welcome.",
     "Waumini wa kwanza walikua kwa mafundisho, maombi, milo ya pamoja, na ukarimu. Jumuiya si kukutana tu; ni utaratibu wa kujali na kukaribishana."),
    ("Peace with God", "Amani na Mungu", "Romans 5:1-5", "Warumi 5:1-5",
     "Paul connects peace with God to grace, hope, and endurance through difficulty. Suffering is not called good, but it need not destroy hope or separate us from God's love.",
     "Paulo anaunganisha amani na Mungu na neema, tumaini, na uvumilivu katika shida. Mateso si mazuri, lakini hayahitaji kuharibu tumaini au kututenga na upendo wa Mungu."),
    ("Nothing Separates Us", "Hakuna Kinachotutenga", "Romans 8:31-39", "Warumi 8:31-39",
     "Paul names hardship without treating it as proof of abandonment. God's love in Christ is stronger than accusation, danger, and loss; this assurance can steady people in painful seasons.",
     "Paulo anataja shida bila kuziona kuwa ushahidi wa kuachwa. Upendo wa Mungu katika Kristo una nguvu kuliko mashtaka, hatari, na hasara; uhakika huu hututia nguvu."),
    ("A Life Made New", "Maisha Mapya", "Romans 12:1-2", "Warumi 12:1-2",
     "Paul describes worship as a whole-life response and transformation as renewed thinking. Change grows as we question harmful patterns and discern what is good, loving, and faithful.",
     "Paulo anaeleza ibada kama jibu la maisha yote na mabadiliko kama kufanywa upya kwa nia. Mabadiliko hukua tunapohoji mazoea mabaya na kutafuta yaliyo mema na ya upendo."),
    ("Love in Everyday Life", "Upendo Katika Maisha ya Kila Siku", "1 Corinthians 13:4-7", "1 Wakorintho 13:4-7",
     "Paul describes love through patience, kindness, humility, and truth. These are practiced choices, not merely warm feelings, and they matter in ordinary relationships as much as public faith.",
     "Paulo anaeleza upendo kwa subira, wema, unyenyekevu, na ukweli. Haya ni maamuzi ya kutenda, si hisia tu; yana umuhimu katika mahusiano ya kila siku."),
    ("Strength in Fragility", "Nguvu Katikati ya Udhaifu", "2 Corinthians 4:7-10", "2 Wakorintho 4:7-10",
     "Paul acknowledges pressure and weakness while refusing to equate them with defeat. God's treasure is carried by ordinary people; asking for help can be part of faithful endurance.",
     "Paulo anakubali shinikizo na udhaifu lakini hakuziona kuwa kushindwa. Hazina ya Mungu hubebwa na watu wa kawaida; kuomba msaada kunaweza kuwa sehemu ya uvumilivu wa imani."),
    ("The Fruit of the Spirit", "Tunda la Roho", "Galatians 5:22-26", "Wagalatia 5:22-26",
     "Paul contrasts self-centered rivalry with a life shaped by the Spirit. Love, patience, gentleness, and self-control grow in relationships and become visible through repeated choices.",
     "Paulo anatofautisha mashindano ya ubinafsi na maisha yanayoongozwa na Roho. Upendo, subira, upole, na kiasi hukua katika mahusiano na kuonekana kwa maamuzi ya kila siku."),
    ("Grace Makes Room to Serve", "Neema Hufungua Nafasi ya Kutumikia", "Ephesians 2:8-10", "Waefeso 2:8-10",
     "Paul roots salvation in grace, not achievement, and then describes a life prepared for good work. Service is a grateful response to God's gift, not a way to earn worth.",
     "Paulo anaweka wokovu katika neema, si mafanikio, kisha anaeleza maisha yaliyoandaliwa kwa matendo mema. Huduma ni jibu la shukrani kwa zawadi ya Mungu, si njia ya kujipatia thamani."),
    ("Strength for the Inner Struggle", "Nguvu Katika Mapambano ya Ndani", "Ephesians 6:10-18", "Waefeso 6:10-18",
     "The armor imagery calls believers to truth, justice, peace, faith, and prayer. The struggle is not permission to harm people; it is a call to resist evil without becoming evil.",
     "Picha ya silaha inawaita waumini kwenye ukweli, haki, amani, imani, na maombi. Mapambano si ruhusa ya kuwadhuru watu; ni wito wa kupinga uovu bila kuwa waovu."),
    ("Peace in Every Season", "Amani Katika Kila Majira", "Philippians 4:4-9", "Wafilipi 4:4-9",
     "Paul offers practices of prayer, gratitude, and attention to what is true and worthy. This is not a promise that anxiety disappears on command; it gives a faithful path through it.",
     "Paulo anafundisha maombi, shukrani, na kutafakari yaliyo ya kweli na yenye thamani. Hii si ahadi kwamba wasiwasi huisha kwa amri; ni njia ya imani ya kuupitia."),
    ("Put on Compassion", "Jivikeni Huruma", "Colossians 3:12-17", "Wakolosai 3:12-17",
     "Paul pictures community life clothed in compassion, patience, forgiveness, and love. These virtues do not erase boundaries; they help us seek peace while treating each person with dignity.",
     "Paulo anaonyesha maisha ya jumuiya yaliyojaa huruma, subira, msamaha, na upendo. Sifa hizi haziondoi mipaka; hutusaidia kutafuta amani huku tukimheshimu kila mtu."),
    ("Practice Gratitude", "Jizoeze Shukrani", "1 Thessalonians 5:16-24", "1 Wathesalonike 5:16-24",
     "Paul gathers joy, prayer, gratitude, discernment, and care into daily faithfulness. Gratitude does not deny pain; it notices gifts and support even while we work for what needs to change.",
     "Paulo anaunganisha furaha, maombi, shukrani, upambanuzi, na kujali katika uaminifu wa kila siku. Shukrani haikatai maumivu; hutambua zawadi na msaada huku tukitafuta mabadiliko."),
    ("Faith that Keeps Going", "Imani Inayoendelea", "Hebrews 11:1-6", "Waebrania 11:1-6",
     "Hebrews remembers people who trusted God without controlling every outcome. Faith is a relationship of trust that shapes action, even when the full result remains unseen.",
     "Waebrania anakumbuka watu waliomtumaini Mungu bila kudhibiti matokeo yote. Imani ni uhusiano wa tumaini unaoongoza matendo, hata matokeo kamili yasipoonekana bado."),
    ("Run with Perseverance", "Kimbia kwa Uvumilivu", "Hebrews 12:1-3", "Waebrania 12:1-3",
     "The race image encourages endurance and releasing what weighs us down. Looking to Jesus helps us continue with purpose, while rest and companionship keep perseverance from becoming isolation.",
     "Picha ya mbio inahimiza uvumilivu na kuacha vinavyotulemea. Kumtazama Yesu hutusaidia kuendelea kwa kusudi; mapumziko na ushirika huzuia uvumilivu kuwa upweke."),
    ("Wisdom through Trials", "Hekima Kupitia Majaribu", "James 1:2-5", "Yakobo 1:2-5",
     "James does not call suffering pleasant; he points to wisdom and maturity that can grow through tested faith. Asking God for wisdom is a practical response when the next step is unclear.",
     "Yakobo hasemi mateso ni mazuri; anaonyesha hekima na ukomavu unaoweza kukua imani inapojaribiwa. Kumwomba Mungu hekima ni jibu la vitendo wakati hatua inayofuata haieleweki."),
    ("Give Your Worries to God", "Mkabidhi Mungu Wasiwasi Wako", "1 Peter 5:6-10", "1 Petro 5:6-10",
     "Peter joins humility, entrusting anxiety to God, alertness, and solidarity with others. We can seek support rather than face distress alone, trusting that hardship is not the whole story.",
     "Petro anaunganisha unyenyekevu, kumkabidhi Mungu wasiwasi, kukesha, na kushirikiana na wengine. Tunaweza kutafuta msaada badala ya kukabili shida peke yetu, tukitumaini kuwa shida si mwisho."),
    ("Love Comes from God", "Upendo Hutoka kwa Mungu", "1 John 4:7-12", "1 Yohana 4:7-12",
     "John grounds love in God's prior love and makes it visible in relationships. Loving others is not approval of harm; it is seeking another person's good with truth, care, and wise boundaries.",
     "Yohana anaweka upendo katika upendo wa Mungu uliotutangulia na kuufanya uonekane katika mahusiano. Kuwapenda wengine si kukubali madhara; ni kutafuta mema yao kwa ukweli na mipaka yenye hekima."),
    ("A Future Made New", "Wakati Ujao Unaofanywa Upya", "Revelation 21:1-5", "Ufunuo wa Yohana 21:1-5",
     "Revelation offers a vision of God dwelling with people and ending tears and death. This hope comforts those who grieve and motivates care for people who suffer now.",
     "Ufunuo unaonyesha Mungu akikaa pamoja na watu na kukomesha machozi na mauti. Tumaini hili huwafariji wanaoomboleza na kutuchochea kuwajali wanaoteseka sasa."),
    ("The River of Life", "Mto wa Uzima", "Revelation 22:1-5", "Ufunuo wa Yohana 22:1-5",
     "The closing vision portrays life, healing, and God's presence flowing from the throne. Scripture ends not with fear but with a picture of restoration that invites faithful hope today.",
     "Maono ya mwisho yanaonyesha uzima, uponyaji, na uwepo wa Mungu. Maandiko yanaishia kwa picha ya urejesho, si hofu, na kutualika kuishi kwa tumaini leo."),
    ("Give Thanks Together", "Shukuruni Pamoja", "Psalms 100:1-5", "Zaburi 100:1-5",
     "The psalm invites the whole community to worship with joy and gratitude because God's goodness and faithfulness endure. Shared gratitude reminds us that life and belonging are gifts.",
     "Zaburi inaalika jumuiya yote kumwabudu Mungu kwa furaha na shukrani kwa sababu wema na uaminifu wake hudumu. Shukrani ya pamoja hutukumbusha kuwa uhai na ushirika ni zawadi."),
    ("Carry One Another's Burdens", "Chukulianeni Mizigo", "Galatians 6:2-10", "Wagalatia 6:2-10",
     "Paul connects spiritual life with bearing burdens, doing good, and not growing weary. Mutual care respects each person's responsibility while refusing to leave people unsupported.",
     "Paulo anaunganisha maisha ya kiroho na kubebeana mizigo, kutenda mema, na kutokata tamaa. Kujali kwa pamoja huheshimu wajibu wa kila mtu na kukataa kuwaacha wengine bila msaada."),
]

DAILY_FOCUSES = [
    ("Notice", "Angalia", "What word or image in today's reading stays with you, and why?",
     "Ni neno au picha gani katika usomaji wa leo imebaki moyoni mwako, na kwa nini?"),
    ("Understand", "Fahamu", "What does this passage show about God's character and the way people respond?",
     "Kifungu hiki kinaonyesha nini kuhusu tabia ya Mungu na jinsi watu wanavyoitikia?"),
    ("Trust", "Tumaini", "What worry or decision can you bring honestly to God today?",
     "Ni wasiwasi au uamuzi gani unaweza kumweleza Mungu kwa uaminifu leo?"),
    ("Practice", "Tenda", "What small choice today could put this teaching into practice?",
     "Ni uamuzi gani mdogo unaweza kutekeleza fundisho hili leo?"),
    ("Share", "Shiriki", "Who could be encouraged or helped by a kind action from you today?",
     "Ni nani anayeweza kutiwa moyo au kusaidiwa na tendo lako la wema leo?"),
    ("Review", "Tafakari", "Where did you notice grace, growth, or a need for change today?",
     "Umeona neema, ukuaji, au hitaji la mabadiliko wapi leo?"),
    ("Pray", "Omba", "What would you like to entrust to God as this day ends?",
     "Ungependa kumkabidhi Mungu jambo gani siku hii inapoisha?"),
]

PRAYERS = [
    ("God, help me notice your presence and receive the wisdom in today's reading.",
     "Mungu, nisaidie kutambua uwepo wako na kupokea hekima katika usomaji wa leo."),
    ("God, teach me to understand your character and respond with humility.",
     "Mungu, nifundishe kuelewa tabia yako na kuitikia kwa unyenyekevu."),
    ("God, I bring you my concerns. Give me trust for the next faithful step.",
     "Mungu, nakuletea mahangaiko yangu. Nipe tumaini la kuchukua hatua inayofuata kwa uaminifu."),
    ("God, help me turn what I have read into patient and loving action.",
     "Mungu, nisaidie kutekeleza nilichosoma kwa subira na upendo."),
    ("God, show me how to share your care with someone who needs encouragement.",
     "Mungu, nionyeshe jinsi ya kumjali mtu anayehitaji kutiwa moyo."),
    ("God, thank you for the good I have received. Help me grow where change is needed.",
     "Mungu, asante kwa mema niliyopokea. Nisaidie kukua pale panapohitajika mabadiliko."),
    ("God, receive what I cannot carry alone and guide me into tomorrow.",
     "Mungu, pokea nisichoweza kubeba peke yangu na uniongoze kesho."),
]


def build() -> dict:
    start = date(2027, 1, 1)
    days = []
    for day_index in range(365):
        week_index, focus_index = divmod(day_index, 7)
        theme = THEMES[week_index]
        title_en, title_sw, reading_en, reading_sw, explanation_en, explanation_sw = theme
        focus_en, focus_sw, reflection_en, reflection_sw = DAILY_FOCUSES[focus_index]
        prayer_en, prayer_sw = PRAYERS[focus_index]
        current_date = start + timedelta(days=day_index)
        days.append(
            {
                "id": current_date.isoformat(),
                "date": current_date.isoformat(),
                "heading": {
                    "en": f"{title_en}: {focus_en}",
                    "sw": f"{title_sw}: {focus_sw}",
                },
                "reading": {"en": reading_en, "sw": reading_sw},
                "explanation": {
                    "en": (
                        f"{explanation_en} The invitation for today is to let this "
                        "truth shape both your inner life and your treatment of "
                        "others. "
                        f"{reflection_en}"
                    ),
                    "sw": (
                        f"{explanation_sw} Mwaliko wa leo ni kuruhusu ukweli huu "
                        "uongoze maisha yako ya ndani na jinsi unavyowatendea "
                        "wengine. "
                        f"{reflection_sw}"
                    ),
                },
                "reflection": {"en": reflection_en, "sw": reflection_sw},
                "prayer": {"en": prayer_en, "sw": prayer_sw},
            }
        )
    return {
        "year": 2027,
        "title": {
            "en": "Daily Walk with God",
            "sw": "Kutembea na Mungu Kila Siku",
        },
        "days": days,
        "license": "Original devotional explanations by Adventist Booklet contributors; Scripture references only.",
    }


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(build(), ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {OUTPUT.relative_to(ROOT)} with 365 daily readings.")


if __name__ == "__main__":
    main()
