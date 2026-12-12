import json

with open('data/prelims-questions.json', 'r', encoding='utf-8') as f:
    pq = json.load(f)

existing_ids = set(q['id'] for q in pq)

NEW_MCQS = [
    {
        "id": "pdd_anc_001",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 1",
        "question": "Which Neolithic site in Kashmir is uniquely characterized by underground pit-dwellings, an abundance of bone tools, and domestic dogs buried alongside their masters in graves?",
        "options": [
            "Chirand",
            "Burzahom",
            "Mehrgarh",
            "Koldihwa"
        ],
        "correctIndex": 1,
        "explanation": "Burzahom (located near Srinagar, Kashmir) is famous for circular/oval underground pit dwellings dug to survive harsh winters, coarse grey pottery, bone and stone tools, and double burials of humans with domestic dogs.",
        "trap": "Chirand (Bihar) is also famous for bone tools, but pit dwellings + dog-human grave burials uniquely identify Burzahom.",
        "topperTip": "Burzahom = Pit dwellings + Dogs buried with masters in graves (c. 2700 BCE).",
        "periodId": "prehistoric-age",
        "examTag": "upsc"
    },
    {
        "id": "pdd_anc_002",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 2",
        "question": "During the Mature Harappan Phase, from which geographical regions did Harappan merchants import Lapis Lazuli and Tin respectively?",
        "options": [
            "Khetri (Rajasthan) and Kolar (Karnataka)",
            "Badakhshan (Afghanistan) and Central Asia / Afghanistan",
            "Oman (Magan) and Badakhshan",
            "Narmada Valley and Persia"
        ],
        "correctIndex": 1,
        "explanation": "According to Harappan import networks documented by Poonam Dalal Dahiya, Lapis Lazuli (a prized blue semi-precious stone) was imported from Shortughai / Badakhshan in northern Afghanistan, while Tin (essential to alloy with Khetri copper into bronze) came primarily from Afghanistan and Central Asia.",
        "trap": "Copper came from Khetri (Rajasthan) and Oman, whereas Tin and Lapis Lazuli came from Afghanistan/Central Asia.",
        "topperTip": "Lapis Lazuli = Badakhshan (Afghanistan); Copper = Khetri + Oman; Gold = Kolar; Tin = Afghanistan.",
        "periodId": "indus-valley-civilization",
        "examTag": "upsc"
    },
    {
        "id": "pdd_anc_003",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 6",
        "question": "Which officer in the Mauryan administration served as the Chief Collector-General of revenue who also supervised district assessment across the empire?",
        "options": [
            "Sannidhata",
            "Samaharta",
            "Sitadhyaksha",
            "Antapala"
        ],
        "correctIndex": 1,
        "explanation": "In Kautilya's Arthashastra, Samaharta was the Collector-General of revenue responsible for assessment and collection, whereas Sannidhata was the Chief Treasurer / custodian of the royal treasury and storehouses.",
        "trap": "UPSC often swaps Samaharta (Tax Collector) and Sannidhata (Chief Treasurer).",
        "topperTip": "Sama-harta = tax collector ('harta' gathers revenue); Sanni-dhata = keeper of treasury/storehouses.",
        "periodId": "mauryan-empire",
        "examTag": "upsc"
    },
    {
        "id": "pdd_anc_004",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 9",
        "question": "With reference to the Chola Empire's local self-government, the Uttiramerur inscriptions of Parantaka I describe the functioning of which village assembly?",
        "options": [
            "Ur (general peasant assembly)",
            "Sabha (exclusive Brahmana assembly in Brahmadeya villages)",
            "Nagaram (mercantile town guild)",
            "Panchayat of Mandalams"
        ],
        "correctIndex": 1,
        "explanation": "The two Uttiramerur inscriptions (919 and 921 CE) of Parantaka Chola I detail the Kudavolai (pot-ticket) electoral system used by the Sabha—an assembly of Brahmana landholders in agrahara/brahmadeya villages—to elect Variyams (executive committees for gardens, tanks, gold, and justice).",
        "trap": "Ur was the non-Brahmana general village assembly; Sabha was the Brahmana assembly whose committee election rules appear at Uttiramerur.",
        "topperTip": "Uttiramerur (Parantaka I) -> Kudavolai lottery system -> Sabha -> Variyam committees.",
        "periodId": "kingdoms-of-south",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_005",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 11",
        "question": "Who among the following Delhi Sultans established the military recruitment and muster department called Diwan-i-Arz (headed by Ariz-i-Mamalik) and implemented the 'Blood and Iron' policy?",
        "options": [
            "Iltutmish",
            "Ghiyasuddin Balban",
            "Alauddin Khalji",
            "Muhammad bin Tughlaq"
        ],
        "correctIndex": 1,
        "explanation": "Ghiyasuddin Balban separated the military department from finance (Wizarat) by establishing Diwan-i-Arz under Ariz-i-Mamalik to strengthen frontier defense against Mongols and suppress Turkan-i-Chahalgani ('Corps of Forty') nobles using his 'Blood and Iron' policy and Zill-i-Ilahi kingship ideals.",
        "trap": "Balban founded Diwan-i-Arz; Alauddin Khalji later introduced Dagh (branding of horses) and Chehra/Huliya (descriptive roll of soldiers).",
        "topperTip": "Balban = Diwan-i-Arz + Sijda/Paibos + Zill-i-Ilahi + Blood and Iron.",
        "periodId": "mamluk-dynasty",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_006",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 11",
        "question": "Which agricultural department was created by Sultan Muhammad bin Tughlaq to advance state loans (Sondhar / Takkavi) and bring uncultivated land under crops in the Ganga-Yamuna Doab?",
        "options": [
            "Diwan-i-Mustakhraj",
            "Diwan-i-Amir-i-Kohi",
            "Diwan-i-Bandagan",
            "Diwan-i-Khairat"
        ],
        "correctIndex": 1,
        "explanation": "Muhammad bin Tughlaq established Diwan-i-Amir-i-Kohi (Department of Agriculture) and granted Sondhar (agricultural credit loans) to peasants. Diwan-i-Mustakhraj (arrears recovery) was Alauddin Khalji's department, while Bandagan (slaves) and Khairat (charity) were created by Firoz Shah Tughlaq.",
        "trap": "Do not confuse MBT's Amir-i-Kohi with FST's Diwan-i-Khairat or Alauddin's Mustakhraj.",
        "topperTip": "Alauddin = Mustakhraj (arrears) + Riyasat (markets); MBT = Amir-i-Kohi (agriculture); FST = Bandagan, Khairat, Dar-ul-Shifa.",
        "periodId": "tughlaq-dynasty",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_007",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 12",
        "question": "In the Vijayanagara Empire under the Nayankara system, what were 'Amaram' lands?",
        "options": [
            "Tax-free grants given exclusively to Buddhist viharas",
            "Territories assigned by the Raya to military commanders (Amaranayakas) in lieu of pay and military service",
            "Crown lands directly cultivated by royal bonded laborers",
            "Coastal trade ports leased to Arab horse merchants"
        ],
        "correctIndex": 1,
        "explanation": "Under the Nayankara system of Vijayanagara, the king granted revenue-bearing lands called Amaram (or Amara-mahali) to military chiefs known as Amaranayakas, who collected taxes, maintained specified quotas of infantry, cavalry, and elephants for the king, and remitted annual tribute.",
        "trap": "Bhandaravada was crown village land directly held by the state; Manya was tax-free religious land; Amaram was military fiefs.",
        "topperTip": "Amaranayakas (Vijayanagara) held Amaram lands; compare with Iqta (Sultanate) and Jagir (Mughal).",
        "periodId": "vijayanagara-empire",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_008",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 13",
        "question": "Which land revenue system introduced under Emperor Akbar in 1580 CE fixed state demand at one-third of the average produce and prices of the preceding ten years?",
        "options": [
            "Nasaq / Kankut",
            "Ain-i-Dahsala (Todar Mal's Bandobast)",
            "Ghalla-Bakhshi (Batai)",
            "Ijarah (Revenue Farming)"
        ],
        "correctIndex": 1,
        "explanation": "Developed by Raja Todar Mal under Akbar (1580 CE), the Dahsala (Zabti) system surveyed land using bamboo poles with iron rings (Tanab), classified soil into four grades (Polaj, Parauti, Chachar, Banjar), and averaged yields and local prices over 10 years (1571–80) to fix 1/3rd cash demand.",
        "trap": "Ijarah (revenue farming) expanded largely during the Later Mughals (especially under Jahandar Shah and Farrukhsiyar), whereas Akbar banned farming out revenue.",
        "topperTip": "Dahsala 1580 (Todar Mal): 10-year average -> 1/3rd state share in cash (Dastur-ul-Amal).",
        "periodId": "akbar-the-great",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_009",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 14",
        "question": "In Shivaji's Ashtapradhan council of eight ministers, what was the responsibility of the 'Amatya' (Majumdar) and the 'Sumant' (Dabir) respectively?",
        "options": [
            "Commander-in-Chief and Royal Historian",
            "Finance/Accountant General and Foreign Affairs Minister",
            "Prime Minister and Chief Justice",
            "Religious Charities Head and Intelligence Chief"
        ],
        "correctIndex": 1,
        "explanation": "In Shivaji's Ashtapradhan: Peshwa (Mukhya Pradhan - Prime Minister), Amatya/Majumdar (Finance & Public Accounts), Mantri/Waqianavis (Interior, Intelligence & Royal Household), Sachiv/Shurunavis (Royal Correspondence), Sumant/Dabir (Foreign Affairs), Senapati/Sar-i-Naubat (Commander-in-Chief), Pandit Rao (Charities & Religion), and Nyayadhish (Chief Justice).",
        "trap": "Note that except Pandit Rao and Nyayadhish, all other six Ashtapradhan ministers were required to command armies during military campaigns.",
        "topperTip": "Amatya = Finance; Sumant = Foreign Affairs; Sachiv = Royal Letters; Waqianavis = Intelligence.",
        "periodId": "maratha-empire",
        "examTag": "upsc"
    },
    {
        "id": "pdd_med_010",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "Poonam Dalal Dahiya / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "Poonam Dalal Dahiya, Ancient and Medieval India, Ch. 15",
        "question": "Which Sufi order (Silsilah) in India strictly rejected court patronage, refused royal land grants (Inam), embraced Sama (devotional music), and emphasized Fana (spiritual annihilation in God)?",
        "options": [
            "Suhrawardi Silsilah",
            "Naqshbandi Silsilah",
            "Chishti Silsilah",
            "Qadiri Silsilah"
        ],
        "correctIndex": 2,
        "explanation": "The Chishti Silsilah (founded in India by Khwaja Moinuddin Chishti at Ajmer, followed by Baba Farid, Nizamuddin Auliya, and Nasiruddin Chirag-i-Dehli) strictly shunned royal courts, lived on unsolicited charity (Futuh), and celebrated Sama (qawwali), whereas Suhrawardis accepted state offices and Naqshbandis opposed Sama and Wahdat-ul-Wujud.",
        "trap": "Naqshbandi Silsilah (Khwaja Baqi Billah, Shaikh Ahmad Sirhindi) was orthodox and opposed Akbar's Sulh-i-Kul; Suhrawardis accepted royal posts in Multan/Sindh.",
        "topperTip": "Chishtis = Ascetic, no court posts + Sama; Suhrawardis = Accepted state patronage; Naqshbandis = Strict Sharia, opposed Sama.",
        "periodId": "delhi-sultanate",
        "examTag": "upsc"
    },
    {
        "id": "pmf_anc_001",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Prehistory",
        "question": "Which archaeological site in the Belan Valley of Uttar Pradesh provides crucial evidence spanning Lower Palaeolithic, Middle Palaeolithic, Upper Palaeolithic, Mesolithic, and Neolithic occupational strata in sequence?",
        "options": [
            "Bagor",
            "Chopani Mando & Koldihwa (Belan River Valley)",
            "Daimabad",
            "Adamgarh"
        ],
        "correctIndex": 1,
        "explanation": "As highlighted in PMF IAS Ancient History, the Belan Valley (Mirzapur/Prayagraj region, UP) uniquely preserves a continuous prehistoric stratigraphic sequence from Lower Palaeolithic through Neolithic (with Chopani Mando showing transitional Mesolithic-Neolithic huts and handmade pottery, and Koldihwa/Mahagara revealing early rice cultivation).",
        "trap": "Bagor (Rajasthan) and Adamgarh (MP) are specifically famous as the earliest sites for Mesolithic animal domestication (~5000 BCE).",
        "topperTip": "Belan Valley = Complete Palaeolithic-to-Neolithic sequence + Bone Mother Goddess (Lohanda Nala).",
        "periodId": "prehistoric-age",
        "examTag": "upsc"
    },
    {
        "id": "pmf_anc_002",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Vedic Age",
        "question": "In the Later Vedic administrative list of '12 Ratnins' (from the Shatapatha Brahmana), what was the specific duty of the 'Bhagadugha' and the 'Sangrahitri'?",
        "options": [
            "Army commander and Royal messenger",
            "Tax collector and Royal treasurer",
            "Forest keeper and Chariot-maker",
            "Chief priest and Village judge"
        ],
        "correctIndex": 1,
        "explanation": "Among the 12 Ratnins ('Jewels' of the king's court): Bhagadugha collected taxes (Bhaga, typically 1/6th agricultural share), Sangrahitri served as the royal treasurer, Akshavapa supervised dicing/accounts, Govikartana kept forests/games, and Palagala was the royal courier.",
        "trap": "Do not mix up Later Vedic Ratnins (Bhagadugha/Sangrahitri) with Mauryan officers (Samaharta/Sannidhata).",
        "topperTip": "Later Vedic: Bhagadugha (Tax) & Sangrahitri (Treasurer) -> Mauryan: Samaharta (Tax) & Sannidhata (Treasurer).",
        "periodId": "vedic-age",
        "examTag": "upsc"
    },
    {
        "id": "pmf_anc_003",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Ashoka",
        "question": "In which of the following Ashokan inscriptions is the Emperor's personal name 'Ashoka' explicitly inscribed rather than just his royal epithet 'Devanampriya Piyadassi'?",
        "options": [
            "Girnar, Kalsi, and Sarnath",
            "Maski, Gujarra, Nittur, and Udegolam",
            "Lumbini (Rummindei) and Nigali Sagar",
            "Shahbazgarhi and Mansehra"
        ],
        "correctIndex": 1,
        "explanation": "Nearly all Ashokan edicts use the title 'Devanampiya Piyadassi'. Only four Minor Rock Edicts—Maski (Karnataka, discovered 1915), Gujarra (Madhya Pradesh), Nittur, and Udegolam (Karnataka)—explicitly mention his personal name 'Ashoka'.",
        "trap": "The Bhabru (Bairat) edict calls him 'Piyadassi Laja Magadha', whereas Rudradaman's Girnar inscription mentions 'Ashoka Maurya' posthumously.",
        "topperTip": "Personal name 'Ashoka' = M-G-N-U (Maski, Gujarra, Nittur, Udegolam).",
        "periodId": "ashoka-the-great",
        "examTag": "upsc"
    },
    {
        "id": "pmf_anc_004",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Sangam Age",
        "question": "According to Sangam eco-zone (Tinai) classifications, the fertile riverine agricultural plains associated with wet-rice farming and presided over by deity Indra (Vendan) were known as:",
        "options": [
            "Kurinji",
            "Mullai",
            "Marutam",
            "Neital"
        ],
        "correctIndex": 2,
        "explanation": "Sangam poetics divides Tamilakam into five Tinais: Kurinji (hills/Murugan/hunting), Mullai (pastoral forests/Mayon/herding), Marutam (fertile river plains/Indra/wet-rice farming), Neital (coastal/Varunan/fishing & salt), and Palai (arid wasteland/Korravai/highway raids).",
        "trap": "Remember the 5 Tinais carefully: Marutam = agrarian delta plains; Neital = coastal trade & pearl diving.",
        "topperTip": "K-M-M-N-P: Kurinji (Hills), Mullai (Pastoral), Marutam (Agrarian), Neital (Coast), Palai (Arid).",
        "periodId": "post-mauryan-period",
        "examTag": "upsc"
    },
    {
        "id": "pmf_anc_005",
        "category": "ancient",
        "categoryLabel": "Ancient India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Gupta Empire",
        "question": "In Gupta provincial and urban administration, the urban district board (Adhishthana) assisting the Vishayapati included 'Nagarashreshthi', 'Sarthavaha', 'Prathama-Kulika', and 'Prathama-Kayastha'. Who was the 'Sarthavaha'?",
        "options": [
            "Chief guild artisan",
            "Leader of mobile trading caravans",
            "Head of royal scribes",
            "Commander of frontier forts"
        ],
        "correctIndex": 1,
        "explanation": "Damodarpur copper-plate inscriptions of the Gupta era list the 4-member city board (Adhishthana Adhikarana): Nagarashreshthi (chief urban banker/merchant), Sarthavaha (leader of mobile trade caravans), Prathama-Kulika (chief artisan), and Prathama-Kayastha (chief scribe).",
        "trap": "Sreshti = settled city merchant/financier; Sarthavaha = caravan leader moving along trade routes.",
        "topperTip": "Gupta Municipal Board: Shreshthi (Merchant) + Sarthavaha (Caravan) + Kulika (Artisan) + Kayastha (Scribe).",
        "periodId": "gupta-age",
        "examTag": "upsc"
    },
    {
        "id": "pmf_med_006",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Early Medieval",
        "question": "Which ruler of the Rashtrakuta dynasty authored 'Kavirajamarga', the earliest extant work on Kannada poetics and grammar, and patronized Jainism deeply?",
        "options": [
            "Dantidurga",
            "Krishna I",
            "Amoghavarsha I",
            "Govinda III"
        ],
        "correctIndex": 2,
        "explanation": "Amoghavarsha I (reigned 814–878 CE), celebrated for a 64-year reign from Manyakheta, wrote Kavirajamarga (in Kannada) and Prashnottara Ratnamalika (in Sanskrit). Krishna I carved the monolithic Kailasanatha Temple at Ellora, and Dantidurga founded the dynasty.",
        "trap": "Amoghavarsha I = Literature (Kavirajamarga); Krishna I = Kailash Temple at Ellora.",
        "topperTip": "Dantidurga (Founder) -> Krishna I (Ellora Kailash) -> Dhruva/Govinda III (Tripartite victories) -> Amoghavarsha I (Kavirajamarga).",
        "periodId": "early-medieval-period",
        "examTag": "upsc"
    },
    {
        "id": "pmf_med_007",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Delhi Sultanate",
        "question": "To maintain strict price controls in Delhi, Alauddin Khalji appointed a Market Superintendent called 'Shahna-i-Mandi' and regulated three separate markets. Where was the royal proclamation market for manufactured textiles, imported silks, and sugar located?",
        "options": [
            "Sarai-i-Adl",
            "Diwan-i-Riyasat",
            "Hauz-i-Khas",
            "Siri Fort Bazaar"
        ],
        "correctIndex": 0,
        "explanation": "Alauddin Khalji established three distinct regulated markets in Delhi supervised by Diwan-i-Riyasat (Ministry of Commerce) and Shahna-i-Mandi: (1) Mandi for foodgrains, (2) Sarai-i-Adl (inside Badaun Gate) for cloth, sugar, herbs, and dry fruits, and (3) Horse, Slave, and Cattle market.",
        "trap": "Sarai-i-Adl was the cloth/luxury market; Diwan-i-Riyasat was the overarching commerce department; Barids and Munhiyans were intelligence spies checking market compliance.",
        "topperTip": "Alauddin Market Control: Diwan-i-Riyasat -> Shahna-i-Mandi -> 3 Markets (Grain Mandi, Sarai-i-Adl, Horses/Slaves).",
        "periodId": "khilji-dynasty",
        "examTag": "upsc"
    },
    {
        "id": "pmf_med_008",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Sher Shah Suri",
        "question": "Which pure silver standard coin introduced by Sher Shah Suri (weighing 178 grains) became the precursor to the modern Indian Rupee, alongside his copper coin 'Dam'?",
        "options": [
            "Silver Tanka",
            "Silver Rupiya",
            "Gold Mohur (Ashrafi)",
            "Billon Jital"
        ],
        "correctIndex": 1,
        "explanation": "Sher Shah Suri abolished mixed-alloy billon coins and standardized tri-metallic coinage: pure Gold Mohur, pure Silver Rupiya (178 grains), and Copper Dam (380 grains). The Silver Tanka and Copper Jital had been introduced earlier by Delhi Sultan Iltutmish.",
        "trap": "Tanka & Jital = Iltutmish; Rupiya & Dam = Sher Shah Suri.",
        "topperTip": "Iltutmish -> Tanka (Silver) + Jital (Copper); Sher Shah Suri -> Rupiya (Silver) + Dam (Copper).",
        "periodId": "sur-interregnum",
        "examTag": "upsc"
    },
    {
        "id": "pmf_med_009",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Mughals",
        "question": "In Emperor Jahangir's Mansabdari modification, what did the term 'Du-Aspa Sih-Aspa' signify?",
        "options": [
            "Granting double revenue-free Madad-i-Maash land to Sufi saints",
            "Allowing selected nobles to maintain double or triple cavalry horses without raising their personal Zat rank",
            "Splitting a province into two administrative Sarkars",
            "Exempting Rajput princes from the Branding (Dagh) inspection"
        ],
        "correctIndex": 1,
        "explanation": "Jahangir introduced the Du-Aspa (two-horse) and Sih-Aspa (three-horse) system within Sawar ranks, allowing trusted nobles to double their cavalry troop obligation and allowance without inflating their personal Zat rank (salary/protocol status). Shah Jahan later introduced the 'Month-Scale' (Mahwar) deduction system.",
        "trap": "Du-Aspa Sih-Aspa = Jahangir; Month-Scale (Mahwar) & 1/3-1/4 rule = Shah Jahan.",
        "topperTip": "Akbar (Zat & Sawar) -> Jahangir (Du-Aspa Sih-Aspa) -> Shah Jahan (Month Scale / Mahwar).",
        "periodId": "jahangir",
        "examTag": "upsc"
    },
    {
        "id": "pmf_med_010",
        "category": "medieval",
        "categoryLabel": "Medieval India",
        "source": "PMF IAS / UPSC Standard",
        "isPyq": False,
        "year": 2024,
        "bookRef": "PMF IAS Ancient & Medieval Indian History by Dr. Vishwjeet Kawar, Bhakti Movement",
        "question": "Which 15th–16th century Assamese Neo-Vaishnavite reformer founded the 'Ekasarana Nama Dharma', composed 'Borgeets', pioneered 'Ankia Naat' plays, and established monastic prayer halls called 'Sattras' and 'Namghars'?",
        "options": [
            "Chaitanya Mahaprabhu",
            "Srimanta Sankardev",
            "Vallabhacharya",
            "Shankaradeva of Kashmir"
        ],
        "correctIndex": 1,
        "explanation": "Srimanta Sankardev (1449–1568 CE) spearheaded the Ekasarana Nama Dharma (worship of Lord Krishna/Vishnu alone through congregational chanting without idols or caste barriers) across Assam. He instituted community prayer halls (Namghars), monastic Sattras, devotional Borgeet hymns, Ankia Naat dramas, and the Sattriya classical dance.",
        "trap": "Chaitanya Mahaprabhu led Gaudiya Vaishnavism in Bengal/Odisha; Sankardev led Ekasarana Nama Dharma in Assam.",
        "topperTip": "Sankardev (Assam) = Ekasarana Dharma + Sattras + Namghars + Borgeet + Ankia Naat + Sattriya dance.",
        "periodId": "mughal-empire",
        "examTag": "upsc"
    }
]

added = 0
for q in NEW_MCQS:
    if q['id'] not in existing_ids:
        pq.append(q)
        existing_ids.add(q['id'])
        added += 1

with open('data/prelims-questions.json', 'w', encoding='utf-8') as f:
    json.dump(pq, f, ensure_ascii=False, indent=2)

print(f"Added {added} Poonam Dahiya & PMF IAS MCQs. Total Prelims MCQs: {len(pq)}")
