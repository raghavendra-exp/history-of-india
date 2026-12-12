import json
import os

with open('data/revision-notes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Filter out any existing medieval/modern topics if re-running cleanly
ancient_topics = [t for t in data['topics'] if t.get('slNo', 0) <= 80 and t.get('era', 'ancient') == 'ancient']
ancient_tables = [tb for tb in data['comparisonTables'] if tb.get('topicSl', 0) <= 80 and tb.get('era', 'ancient') == 'ancient']

for t in ancient_topics:
    t['era'] = 'ancient'
    t['sourceBook'] = "R.S. Sharma (India's Ancient Past) • Poonam Dalal Dahiya • PMF IAS"
    # Verify any image paths
    for img in t.get('images', []):
        assert os.path.exists(img['path']), f"Missing image: {img['path']}"

for tb in ancient_tables:
    tb['era'] = 'ancient'

MEDIEVAL_TOPICS = [
    {
        "id": "topic_83_med_tripartite",
        "slNo": 83,
        "title": "Tripartite Struggle & Early Medieval Powers (c. 750–1000 CE)",
        "era": "medieval",
        "category": "Early Medieval India",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 9) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Objective of Tripartite Struggle:</strong> Century-long war among Gurjara-Pratiharas, Palas, and Rashtrakutas for supremacy over <strong>Kannauj</strong> and the fertile Upper Gangetic trade corridor.",
            "<strong>Palas of Bengal (c. 750–1150 CE):</strong> Founded by <strong>Gopala</strong> (elected to end Matsyanyaya chaos); <strong>Dharmapala</strong> founded Vikramashila & revived Nalanda; <strong>Devapala</strong> patronized Sailendra king Balaputradeva.",
            "<strong>Gurjara-Pratiharas (Avanti/Kannauj):</strong> Founded by <strong>Harichandra / Nagabhata I</strong>; <strong>Mihira Bhoja (Adivaraha)</strong> checked Arab expansion eastward; noted by Arab traveler Al-Masudi.",
            "<strong>Rashtrakutas (Manyakheta):</strong> Founded by <strong>Dantidurga</strong> (Hiranyagarbha sacrifice); <strong>Krishna I</strong> built Kailasa Temple at Ellora; <strong>Amoghavarsha I</strong> authored Kannada <em>Kavirajamarga</em>.",
            "<strong>Final Winner:</strong> Despite initial Pala and Rashtrakuta victories (Dhruva & Govinda III crossed the Vindhyas), the <strong>Gurjara-Pratiharas</strong> retained long-term control over Kannauj."
        ],
        "fullNotes": "Following Harshavardhana's death, Kannauj became the symbol of North Indian sovereignty. Between the late 8th and 9th centuries CE, three imperial powers—the Gurjara-Pratiharas of Malwa/Rajasthan, the Palas of Bengal/Bihar, and the Rashtrakutas of the Deccan—waged the Tripartite Struggle.\n\nPala Dynasty Achievements: Gopala revived Magadha-Bengal order and built Odantapuri Mahavihara. Dharmapala convened the Kannauj assembly and founded Vikramashila (Bhagalpur) and Somapura (Paharpur). Buddhist scholar Atisha Dipankara later carried Vajrayana Buddhism from Vikramashila to Tibet.\n\nRashtrakuta Cosmopolitanism: Arab merchant Sulaiman ranked the Rashtrakuta king (Amoghavarsha I) among the four greatest sovereigns of the world alongside the Caliphs of Baghdad and Emperors of China and Byzantium. Rashtrakutas welcomed Arab traders on the Konkan coast and permitted mosques in their coastal towns.",
        "tables": [
            {
                "headers": ["Dynasty", "Capital & Founder", "Greatest Rulers", "Architectural & Literary Landmarks"],
                "rows": [
                    ["Palas (East)", "Munger / Pataliputra • Gopala (750 CE)", "Dharmapala, Devapala, Mahipala I", "Vikramashila & Somapura Mahaviharas; Pala black basalt sculpture; Sandhyakar Nandi's Ramacharita."],
                    ["Gurjara-Pratiharas (West/North)", "Ujjain -> Kannauj • Nagabhata I", "Vatsaraja, Mihira Bhoja (Adivaraha), Mahendrapala I", "Rajashekhara authored Karpuramanjari & Kavyamimamsa; Teli ka Mandir (Gwalior); checked Arab expansion."],
                    ["Rashtrakutas (Deccan)", "Manyakheta (Malkhed) • Dantidurga (753 CE)", "Krishna I, Dhruva, Govinda III, Amoghavarsha I, Krishna III", "Kailasanatha monolith (Ellora Cave 16); Elephanta Trimurti; Kavirajamarga (first Kannada poetics)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/early_mediaval_period.png", "caption": "Early Medieval India: Tripartite Struggle & Regional Powers (750–1200 CE)", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Tripartite Struggle", "Kannauj", "Dharmapala", "Mihira Bhoja", "Amoghavarsha", "Kavirajamarga"]
    },
    {
        "id": "topic_84_med_cholas",
        "slNo": 84,
        "title": "The Imperial Cholas & Village Autonomy (c. 850–1279 CE)",
        "era": "medieval",
        "category": "Early Medieval India",
        "sourceBook": "PMF IAS • Poonam Dalal Dahiya (Ch. 9) • Satish Chandra",
        "pointers": [
            "<strong>Revival & Foundation:</strong> <strong>Vijayalaya Chola</strong> (c. 850 CE) captured Thanjavur from Muttaraiyars (Pallava feudatories); <strong>Aditya I</strong> ended Pallava rule permanently.",
            "<strong>Parantaka I & Takkolam:</strong> Defeated Pandyas (<em>Maduraikonda</em>) and issued <strong>Uttiramerur Inscriptions (919/921 CE)</strong>; later defeated at Battle of Takkolam (949 CE) by Rashtrakuta Krishna III.",
            "<strong>Rajaraja I (985–1014 CE):</strong> Built <strong>Brihadeshwara Temple</strong> at Thanjavur (1010 CE); destroyed Chera navy at Kandalur Salai; annexed northern Sri Lanka & Maldives.",
            "<strong>Rajendra I (1014–1044 CE):</strong> Conquered all of Sri Lanka; marched to the Ganga river (<em>Gangaikondacholapuram</em>); launched 1025 CE naval raid across Bay of Bengal against <strong>Shrivijaya</strong>.",
            "<strong>Chola Village Assemblies:</strong> Divided into <strong>Ur</strong> (common villagers), <strong>Sabha</strong> (Brahmana landholders electing <em>Variyams</em> via <em>Kudavolai</em> lottery), and <strong>Nagaram</strong> (merchants).",
            "<strong>Land Classifications:</strong> <em>Vellanvagai</em> (non-Brahmana peasants), <em>Brahmadeya</em> (to Brahmanas), <em>Shalabhoga</em> (schools), <em>Devadana/Tirunamattukkani</em> (temples), <em>Pallichchhandam</em> (Jain institutions)."
        ],
        "fullNotes": "The Imperial Cholas built South India's strongest maritime empire and most sophisticated local self-government network. Administratively, the empire was divided into Mandalams (Provinces) -> Valanadus -> Nadus (districts) -> Kurrams/Kottams (village unions).\n\nKudavolai System (Uttiramerur Inscriptions): Candidates for executive Variyams (Tank, Garden, Gold, Justice committees) had to own taxable land, be aged 35–70, know Vedic mantras, hold a clean record, and had not served in the past 3 years. Names were written on palm-leaf tickets and drawn out of an earthen pot by a young boy.\n\nMaritime Guilds & Art: Merchant guilds like Manigramam, Ayyavole (500 Swamis of Aihole), and Nanadesis traded silk, spices, and horses from Arabia to Tang/Song China. Chola bronzes (lost-wax Nataraja sculpture) represent the sculptural climax of India.",
        "tables": [
            {
                "headers": ["Chola Term / Tax", "Exact Meaning / Administrative Function"],
                "rows": [
                    ["Mandalam -> Valanadu -> Nadu -> Kurram", "Descending Chola territorial hierarchy from imperial province down to village cluster."],
                    ["Ur / Sabha / Nagaram", "General peasant assembly / Brahmana agrahara assembly / Urban merchant guild assembly."],
                    ["Kudavolai & Variyams", "Palm-leaf lottery system for electing specialized executive village committees (35–70 yrs eligibility)."],
                    ["Vellanvagai vs. Brahmadeya vs. Devadana", "Peasant proprietary land vs. tax-free Brahmana grant vs. temple endowment land."],
                    ["Vetti & Kadamai", "Forced labor service (corvee) and basic land revenue tax in Chola inscriptions."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/kindon_of_shouth.png", "caption": "Kingdoms of the South: Imperial Cholas, Chalukyas & Pandyas", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Rajaraja", "Rajendra", "Brihadeshwara", "Uttiramerur", "Kudavolai", "Shrivijaya", "Nataraja"]
    },
    {
        "id": "topic_85_med_rajputs_invasions",
        "slNo": 85,
        "title": "Rajput States, Kashmir & Early Turko-Afghan Invasions (1000–1206 CE)",
        "era": "medieval",
        "category": "Early Medieval India",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 10) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Agnikula Rajput Clans (Chand Bardai's Prithviraj Raso):</strong> Pratiharas, Chauhans (Chahamanas of Ajmer/Delhi), Paramaras (Malwa - King Bhoja), and Solankis/Chaulukyas (Gujarat).",
            "<strong>Other Key North Powers:</strong> Chandelas of Jejakabhukti (Khajuraho temples), Gahadavalas of Kannauj (Jayachandra), Tomaras of Delhi (Anangpal), and Senas of Bengal (Lakshmana Sena, Gita Govinda by Jayadeva).",
            "<strong>Kashmir Dynasties (Kalhana's Rajatarangini):</strong> Karkota (<strong>Lalitaditya Muktapida</strong> built Martand Sun Temple), Utpala (Avantivarman), Yashaskara, and Lohara dynasties (Queen Didda).",
            "<strong>Mahmud of Ghazni (1000–1027 CE):</strong> Launched 17 raids into India (defeated Hindu Shahi rulers Jayapala & Anandapala; sacked <strong>Somnath Temple in 1025 CE</strong>); accompanied by scholar <strong>Al-Biruni</strong> (<em>Kitab-ul-Hind</em>) & poet Firdausi (<em>Shahnameh</em>).",
            "<strong>Muhammad Ghori (1175–1206 CE):</strong> Aimed for permanent Indian empire; lost First Battle of Tarain (1191) to Prithviraj Chauhan, won <strong>Second Battle of Tarain (1192)</strong> & <strong>Battle of Chandawar (1194)</strong> against Jayachandra."
        ],
        "fullNotes": "Between 1000 and 1200 CE, northern India was fractured among rival Rajput clans tied by chivalric codes and feudal Samanta armies lacking unified central command.\n\nWhy Turks Succeeded: Turkish cavalry armies possessed superior mobility (iron stirrups, horse-shoes, composite bows), unified tribal military ethos (Ghori fought for territorial consolidation rather than mere plunder), and dynamic iqta-based military mobilization compared to static Indian infantry-elephant armies.\n\nCultural Landmarks of this Era: Paramara King Bhoja of Dhar authored Samarangana Sutradhara (architecture) and founded Bhojpur; Solanki Bhima I built Modhera Sun Temple (and queen Udayamati built Rani ki Vav); Ghori's general Bakhtiyar Khalji destroyed Odantapuri, Nalanda, and Vikramashila universities around 1193–1202 CE.",
        "tables": [
            {
                "headers": ["Rajput Dynasty / Power", "Region & Capital", "Celebrated Ruler & Literary/Monumental Legacy"],
                "rows": [
                    ["Chahamanas (Chauhans)", "Ajmer & Delhi", "Vigraharaja IV (Harikeli drama); Prithviraj III (Tarain 1191–92; Prithviraj Raso)."],
                    ["Paramaras", "Malwa (Dhar)", "King Bhoja (Title Kaviraja, Bhojeshwar Temple, Samarangana Sutradhara)."],
                    ["Chandelas", "Bundelkhand (Khajuraho / Mahoba)", "Yashovarman, Dhanga, Vidyadhara (Kandariya Mahadeva Temple)."],
                    ["Solankis (Chaulukyas)", "Gujarat (Anhilwara)", "Bhima I (Modhera Sun Temple, Rani ki Vav); Siddharaja Jayasimha (Hemachandra)."],
                    ["Senas", "Bengal (Nadia)", "Ballala Sena (Dan-sagara), Lakshmana Sena (court poets Jayadeva & Dhoyi)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/kindom_of_north.png", "caption": "North Indian Regional Kingdoms & Rajput Polities (1000–1200 CE)", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Tarain", "Mahmud Ghazni", "Muhammad Ghori", "Al-Biruni", "Rajatarangini", "Khajuraho"]
    },
    {
        "id": "topic_86_med_mamluk",
        "slNo": 86,
        "title": "Delhi Sultanate I: Mamluk / Ilbari Slave Dynasty (1206–1290 CE)",
        "era": "medieval",
        "category": "Delhi Sultanate",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Qutb-ud-din Aibak (1206–1210 CE):</strong> Founder (title <em>Lakh Baksh</em>); ruled from Lahore; built <strong>Quwwat-ul-Islam</strong> mosque (Delhi), <strong>Adhai Din Ka Jhonpra</strong> (Ajmer), and started Qutb Minar; died playing <em>Chaugan</em> (polo).",
            "<strong>Shamsuddin Iltutmish (1211–1236 CE):</strong> Real consolidator of Delhi Sultanate (capital Lahore -> Delhi); formed elite Turkic nobles <strong>Turkan-i-Chahalgani (Group of 40)</strong>; organized <strong>Iqta system</strong> & pure Arabic coinage (<strong>Silver Tanka & Copper Jital</strong>); repelled Genghis Khan diplomatically (1221).",
            "<strong>Raziya Sultan (1236–1240 CE):</strong> First and only female Muslim Sultan of Delhi; discarded <em>purdah</em>, wore male tunic (<em>Kaba</em>) and cap (<em>Kulah</em>), appointed Abyssinian Malik Yaqut as Amir-i-Akhur; opposed by Chahalgani.",
            "<strong>Ghiyasuddin Balban (1266–1287 CE):</strong> Crushed the Chahalgani; declared king as <strong>Zill-i-Ilahi (Shadow of God)</strong> & <em>Niyabat-i-Khudai</em>; introduced Persian <strong>Sijda & Paibos</strong> and Nauroz; created <strong>Diwan-i-Arz</strong> (military) and pursued 'Blood and Iron' policy."
        ],
        "fullNotes": "The Mamluk (or Ilbari) dynasty established the political and institutional bedrock of Islamic rule in North India. Aibak (Qutbi), Iltutmish (Shamsi), and Balban (Balbani) belonged to three distinct Turkic lineages.\n\nIltutmish secured recognition (Mansur / Letter of Investiture) from the Abbasid Caliph of Baghdad in 1229 CE, giving legal legitimacy to Delhi. He built Gandhak-ki-Baoli and Hauz-i-Shamsi and patronized historian Minhaj-us-Siraj (author of Tabaqat-i-Nasiri).\n\nBalban reorganized the frontier marches against Mongols (posting his eldest son Prince Muhammad at Multan and Bughra Khan at Samana), ruthlessly pacified Mewatis and Doab rebels, and built a spy network (Barids) independent of nobles.",
        "tables": [],
        "images": [
            {"path": "assets/images/mamluk_dynasty.png", "caption": "Mamluk (Slave) Dynasty: Aibak, Iltutmish, Raziya & Balban", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Qutb-ud-din Aibak", "Iltutmish", "Raziya", "Balban", "Chahalgani", "Silver Tanka"]
    },
    {
        "id": "topic_87_med_khalji",
        "slNo": 87,
        "title": "Delhi Sultanate II: Khalji Imperialism & Alauddin's Reforms (1290–1320 CE)",
        "era": "medieval",
        "category": "Delhi Sultanate",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Khalji Revolution (1290 CE):</strong> Jalaluddin Khalji broke the ethnic monopoly of Ilbari Turks, proving state power belonged to whoever had sword strength.",
            "<strong>Alauddin Khalji (1296–1316 CE):</strong> Adopted title <em>Sikandar-i-Sani</em>; conquered Gujarat, Ranthambore, Chittor (Padmini legend), Malwa; sent general <strong>Malik Kafur</strong> across Deccan (Devagiri, Warangal, Dwarasamudra, Madurai).",
            "<strong>Military & Agrarian Reforms:</strong> Maintained first permanent standing army paid in cash; introduced <strong>Dagh</strong> (horse branding) & <strong>Chehra/Huliya</strong> (soldier rolls); measured land (<strong>Masahat</strong> by <em>Biswa</em> unit) & fixed 50% land tax (<em>Kharaj</em>) + Charai/Ghari; created <strong>Diwan-i-Mustakhraj</strong>.",
            "<strong>Price Control (Market Reforms):</strong> Set up 3 fixed-price markets—Foodgrains (Mandi), Cloth/Luxuries (<strong>Sarai-i-Adl</strong>), and Horses/Slaves—under <strong>Shahna-i-Mandi</strong> & <strong>Diwan-i-Riyasat</strong>.",
            "<strong>Four Ordinances Against Rebellions:</strong> Confiscated religious grants (Inam/Waqf), set up spy network (Barids/Munhiyans), banned wine/gambling, forbade social gatherings/marriages among nobles without royal permission."
        ],
        "fullNotes": "Alauddin Khalji transformed the Delhi Sultanate from a fragile frontier state into an aggressive pan-Indian empire through rigid centralization and agrarian restructuring.\n\nUnlike previous Sultans who left land revenue collection to traditional Hindu hereditary intermediaries (Khuts, Muqaddams, Chaudharis), Alauddin curtailed their tax exemptions so 'the strong could not burden the weak'. Peasants paid revenue in grain across the Doab to fill state granaries for famine control and army rations.\n\nAmir Khusrau ('Tuti-i-Hind' / Parrot of India) flourished at his court, authoring Khazain-ul-Futuh (Alauddin's Deccan victories) and Nuh Sipihr while innovating Sitar, Tabla, and Khayal music.",
        "tables": [],
        "images": [
            {"path": "assets/images/khilji_dynasty.png", "caption": "Khalji Dynasty: Alauddin Khalji Market Reforms & Deccan Campaigns", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Alauddin Khalji", "Malik Kafur", "Shahna-i-Mandi", "Dagh", "Chehra", "Amir Khusrau"]
    },
    {
        "id": "topic_88_med_tughlaq",
        "slNo": 88,
        "title": "Delhi Sultanate III: Tughlaqs — MBT's Experiments & FST's Welfare (1320–1414 CE)",
        "era": "medieval",
        "category": "Delhi Sultanate",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Ghiyasuddin Tughlaq (1320–1325 CE):</strong> Founded Tughlaqabad fort; launched earliest state canal irrigation; moderated Alauddin's harsh 50% assessment.",
            "<strong>Muhammad bin Tughlaq (1325–1351 CE):</strong> Scholar-king (called <em>Mix of Opposites</em>; Moroccan traveler <strong>Ibn Battuta</strong> visited his court, wrote <em>Rihla</em>). Five Failed Experiments: Doab Taxation during famine, Capital Shift to <strong>Daulatabad (Devagiri)</strong>, Token Brass/Copper Currency, Khurasan plan, Qarachil expedition.",
            "<strong>Agrarian Innovation by MBT:</strong> Created <strong>Diwan-i-Amir-i-Kohi</strong> (Agriculture dept) issuing cheap <strong>Sondhar / Takkavi</strong> crop loans to peasants.",
            "<strong>Firoz Shah Tughlaq (1351–1388 CE):</strong> Made <strong>Iqta system hereditary</strong>; imposed separate <strong>Jizyah</strong> on Brahmanas; collected only 4 Sharia taxes (Kharaj, Khums, Jizyah, Zakat) + irrigation tax <strong>Haqq-i-Sharb</strong> (1/10th); built 5 major canals & towns (Hisar, Firozabad, Jaunpur).",
            "<strong>FST Welfare & Cultural Works:</strong> Created <strong>Diwan-i-Bandagan</strong> (slaves), <strong>Diwan-i-Khairat</strong> (charity/marriages), <strong>Dar-ul-Shifa</strong> (free hospital); shifted Ashokan Pillars from Topra & Meerut to Delhi; wrote <em>Futuhat-i-Firoz Shahi</em>.",
            "<strong>Timur's Invasion (1398 CE):</strong> Devastated Delhi under Nasiruddin Mahmud Tughlaq, breaking Sultanate power."
        ],
        "fullNotes": "The Tughlaq era witnessed both the maximum territorial expanse of the Delhi Sultanate (spanning Madurai in the south to Bengal in the east under MBT) and its irreversible imperial fragmentation.\n\nMBT's rationalism—appointing officers regardless of birth (even Hindu/artisan origins), celebrating Holi, debating Jain monk Jinaprabha Suri—alienated orthodox Ulema and Chahalgani elites. Consequently, Vijayanagara (1336) and Bahmani (1347) broke away during his reign.\n\nFiroz Shah Tughlaq appeased Ulema and nobles by banning torture, making Iqta hereditary, and promoting massive public works (1,200 gardens, 300 towns, 5 canals), but weakened army discipline.",
        "tables": [
            {
                "headers": ["Policy Dimension", "Alauddin Khalji (1296–1316 CE)", "Muhammad bin Tughlaq (1325–1351 CE)", "Firoz Shah Tughlaq (1351–1388 CE)"],
                "rows": [
                    ["Religion & Politics", "Secular statecraft; separated religion from state administration (refused Qazi Mughisuddin).", "Rationalist; conversed with Jains/Jogis; appointed Hindus; still respected Caliph later.", "Theocratic appeasement of Ulema; imposed Jizyah strictly (even on Brahmanas)."],
                    ["Army & Iqta Policy", "Paid in cash; banned land grants; Dagh & Chehra muster strictness.", "Standing salaried army; paid cash for Qarachil & Khurasan expeditions.", "Made Iqta & army posts hereditary; paid soldiers via Wajh/Jagirs instead of cash."],
                    ["Agrarian Initiatives", "Measurement (Masahat) & 50% Kharaj; suppressed Khuts/Muqaddams.", "Diwan-i-Amir-i-Kohi + Sondhar loans; failed Doab tax hike during drought.", "Dug 5 major canals; charged 1/10th Haqq-i-Sharb irrigation tax; 4 Quranic taxes only."],
                    ["New Departments", "Diwan-i-Mustakhraj (Arrears), Diwan-i-Riyasat (Markets).", "Diwan-i-Amir-i-Kohi (Agriculture Department).", "Diwan-i-Bandagan (Slaves), Diwan-i-Khairat (Charity), Dar-ul-Shifa (Hospitals)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/tughlaq_dynasty.png", "caption": "Tughlaq Dynasty: MBT's Five Experiments & Firoz Shah's Public Works", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Muhammad bin Tughlaq", "Firoz Shah Tughlaq", "Ibn Battuta", "Daulatabad", "Amir-i-Kohi", "Timur 1398"]
    },
    {
        "id": "topic_89_med_sayyid_lodi",
        "slNo": 89,
        "title": "Sayyid & Lodi Dynasties (1414–1526 CE) & Sultanate Architecture",
        "era": "medieval",
        "category": "Delhi Sultanate",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Sayyid Dynasty (1414–1451 CE):</strong> Founded by <strong>Khizr Khan</strong> (Timur's nominee; called himself <em>Rayat-i-Ala</em> rather than Sultan); Yahya bin Ahmad Sirhindi wrote <em>Tarikh-i-Mubarak Shahi</em>.",
            "<strong>Lodi Dynasty (1451–1526 CE):</strong> First <strong>Afghan dynasty</strong> of Delhi founded by <strong>Bahlol Lodi</strong> (regarded peers as equals—Afghan tribal kingship).",
            "<strong>Sikandar Lodi (1489–1517 CE):</strong> Greatest Lodi Sultan; founded <strong>Agra (1504 CE)</strong> & shifted capital there; introduced <strong>Gaj-i-Sikandari</strong> (30-inch land measurement yard); wrote Persian verses under pen-name <em>Gulrukhi</em>; compiled medical treatise <em>Tibbe-i-Sikandari</em>.",
            "<strong>Ibrahim Lodi (1517–1526 CE):</strong> Defeated by Rana Sanga at Battle of Khatoli (1517); humiliated Afghan nobles (Daulat Khan Lodi & Alam Khan), who invited <strong>Babur</strong>; killed in <strong>First Battle of Panipat (1526)</strong>.",
            "<strong>Indo-Islamic Arcuate Features:</strong> Introduced true arch (voussoir), true dome on squinches/pendentives, minars, Arabesque & geometric calligraphy (eschewing human idols), and <strong>Double Dome</strong> (fully formed in Sikandar Lodi's Tomb)."
        ],
        "fullNotes": "The Sayyids and Lodis ruled during a fractured era when regional Sultanates (Jaunpur, Bengal, Malwa, Gujarat) flourished autonomously. Unlike Turkic autocracy (Balban/Alauddin), Lodi Afghan polity rested on clan confederacy ('first among equals').\n\nSikandar Lodi annexed Jaunpur Sharqi Sultanate, regulated grain tariffs, abolished Zakat on foodgrains, and promoted translation of Sanskrit works into Persian.\n\nLodi Garden Tombs introduced the octagonal tomb plan and Double Dome—an outer shell providing lofty skyline grandeur and an inner dome creating proportionate interior ceiling height—paving the way for Humayun's Tomb and the Taj Mahal.",
        "tables": [
            {
                "headers": ["Sultanate Style", "Representative Monuments & Structural Breakthrough"],
                "rows": [
                    ["Mamluk Phase (1206–1290)", "Quwwat-ul-Islam Mosque, Qutb Minar (Aibak/Iltutmish), Tomb of Iltutmish (squinches), Tomb of Balban (first true arch)."],
                    ["Khalji Phase (1290–1320)", "Alai Darwaza (earliest true dome + horseshoe/keel arch + red sandstone & white marble); Siri Fort & Hauz Khas."],
                    ["Tughlaq Phase (1320–1414)", "Ghiyasuddin Tomb & Tughlaqabad (sloping 'batter' walls in grey stone for strength); Begumpuri Masjid; Khirki Masjid."],
                    ["Sayyid & Lodi Phase (1414–1526)", "Bara Gumbad & Shish Gumbad; Sikandar Lodi's Tomb (earliest full Double Dome + octagonal tomb set inside walled garden—precursor to Charbagh)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/lodi_dynasty.png", "caption": "Lodi Dynasty: Afghan Tribal Kingship, Agra Founding & Double Dome", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Khizr Khan", "Bahlol Lodi", "Sikandar Lodi", "Gaj-i-Sikandari", "Agra 1504", "Double Dome"]
    },
    {
        "id": "topic_90_med_sultanate_admin",
        "slNo": 90,
        "title": "Delhi Sultanate Administration, Iqta System & Socio-Economy",
        "era": "medieval",
        "category": "Delhi Sultanate",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Four Central Pillars (Ministers):</strong> <strong>Diwan-i-Wizarat</strong> (Finance under Wazir), <strong>Diwan-i-Arz</strong> (Military under Ariz-i-Mamalik), <strong>Diwan-i-Insha</strong> (Royal Correspondence under Dabir-i-Khas), <strong>Diwan-i-Risalat</strong> (Foreign Affairs / Religious Matters under Sadr-us-Sudur).",
            "<strong>Territorial Tiers:</strong> Empire -> <strong>Iqtas/Provinces</strong> (<em>Muqti / Wali</em>) -> <strong>Shiqs/Districts</strong> (<em>Shiqdar</em>) -> <strong>Parganas</strong> (<em>Amil</em> & <em>Mushrif</em>) -> <strong>Villages</strong> (<em>Khut, Muqaddam, Patwari</em>).",
            "<strong>Iqta System Mechanics:</strong> Territorial revenue assignments granted to commanders (<em>Muqtis / Iqtadars</em>) who maintained troops and sent excess revenue (<strong>Fawazil</strong>) to Delhi treasury.",
            "<strong>Technological Breakthroughs (13th–14th CE):</strong> Spinning wheel (<strong>Charkha</strong> with crank-handle), <strong>Saqiya / Rahat</strong> (Persian geared water-wheel), Paper industry, Lime mortar concrete, Magnetic compass & Iron stirrup.",
            "<strong>Four Major Taxes:</strong> <em>Kharaj</em> (land tax 1/3–1/2), <em>Khums</em> (1/5th war booty), <em>Zakat</em> (2.5% religious tax on Muslims), and <em>Jizyah</em> (poll tax on non-Muslims/Zimmis)."
        ],
        "fullNotes": "Politically, the Delhi Sultanate combined Islamic jurisprudence (Sharia) with pragmatic secular decrees (Zawabit) framed by the Sultan to address Indian agrarian realities.\n\nProfessor Mohammad Habib termed the Sultanate's urban transformation an 'Urban Revolution': loosening strict hereditary craft barriers enabled artisans to cluster in cities like Delhi, Daulatabad, Lahore, Multan, and Sonargaon.\n\nCoinage & Trade: Iltutmish standardized silver Tanka (175 grains) and copper Jital. Multani Hindu merchants and Muslim Bohra/Khoja traders dominated overland caravans via Multan-Qandahar and maritime ports like Cambay (Khambhat), Calicut, and Satgaon.",
        "tables": [
            {
                "headers": ["Department / Officer", "Central Function in Delhi Sultanate"],
                "rows": [
                    ["Diwan-i-Wizarat (Wazir)", "Prime Minister & Head of Finance, revenue audit, and expenditure."],
                    ["Diwan-i-Arz (Ariz-i-Mamalik)", "Military recruitment, inspection (Dagh & Chehra), and salary muster (NOT commander-in-chief; Sultan was C-in-C)."],
                    ["Diwan-i-Insha (Dabir-i-Khas)", "Drafting imperial farmans and confidential diplomatic correspondence."],
                    ["Diwan-i-Risalat (Sadr-us-Sudur / Qazi)", "Religious endowments (Madad-i-Maash/Waqf), stipends, and Sharia justice (Qazi-ul-Quzat)."],
                    ["Barid-i-Mamalik / Vakil-i-Dar", "Head of Intelligence/Postal News / Controller of the Royal Household."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/delhi_sultanate.png", "caption": "Delhi Sultanate: Administrative Organs, Iqta Network & Urban Economy", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Diwan-i-Wizarat", "Iqta", "Muqti", "Fawazil", "Charkha", "Saqiya", "Tanka"]
    },
    {
        "id": "topic_91_med_vijayanagara",
        "slNo": 91,
        "title": "Vijayanagara Empire (1336–1646 CE): Sangama to Aravidu",
        "era": "medieval",
        "category": "Provincial & Deccan Kingdoms",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 12) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Four Successive Dynasties (Mnemonic: Sa-Sa-Tu-A):</strong> Sangama (Harihara I & Bukka I, 1336 CE, guided by sage Vidyaranya), Saluva (Narasimha), Tuluva (Narasimha, Krishnadeva Raya), and Aravidu (Tirumala).",
            "<strong>Krishnadeva Raya (1509–1529 CE):</strong> Tuluva zenith ('Andhra Bhoja'); defeated Gajapatis & Bijapur (Battle of Raichur 1520); built Vittalaswami & Hazara Rama temples; wrote <strong>Amuktamalyada</strong> (Telugu) & <em>Jambavati Kalyanam</em> (Sanskrit); patronized <strong>Ashtadiggajas</strong> (led by Allasani Peddana).",
            "<strong>Battle of Talikota / Rakshasi-Tangadi (1565 CE):</strong> Deccan Sultanates confederacy (Bijapur, Ahmadnagar, Golconda, Bidar; Berar absent) crushed Rama Raya.",
            "<strong>Nayankara & Ayagar Systems:</strong> <strong>Amaranayakas</strong> held military lands (<em>Amaram</em>) for army maintenance; rural villages governed by 12 hereditary functionaries (<strong>Ayagars</strong>).",
            "<strong>Foreign Travelers at Hampi:</strong> Nicolo Conti (Italy, Deva Raya I), Abdur Razzaq (Persia, Deva Raya II), Domingo Paes & Duarte Barbosa (Portugal, KDR), Fernao Nuniz (Achyuta Raya)."
        ],
        "fullNotes": "Located along the Tungabhadra river with its fortified capital at Hampi (Vijayanagara), the empire defended South Indian Hindu institutions while actively adopting West Asian military tactics (Turkish archers, gunpowder artillery, Arab warhorses).\n\nArchitecture Signatures: Vijayanagara temples evolved the 'Provida' Dravida style featuring towering Raya Gopurams, elaborate Kalyana Mandapas (marriage halls), monolithic pillars carved with rearing Yalis (mythical lions), and musical pillars (Vittala Temple's Stone Chariot). Secular royal palaces (Lotus Mahal, Elephant Stables) blended Islamic arches and domes with South Indian roofs.\n\nEconomy & Currency: Famous for high-purity gold coin Varaha / Pagoda; coastal ports like Bhatkal, Honavar, and Pulicat prospered in diamond, spice, and horse trade.",
        "tables": [
            {
                "headers": ["Feature", "Vijayanagara Empire (1336–1646 CE)", "Bahmani Kingdom (1347–1527 CE)"],
                "rows": [
                    ["Founder & Core Capital", "Harihara I & Bukka I (1336) • Hampi (Tungabhadra)", "Alauddin Hasan Bahman Shah (1347) • Gulbarga -> Bidar"],
                    ["Peak Rulers / Statesmen", "Deva Raya II, Krishnadeva Raya (Tuluva)", "Firoz Shah Bahmani, Prime Minister Mahmud Gawan (Madrasa at Bidar)"],
                    ["Military-Land Tenure", "Nayankara System: Amaranayakas held Amaram estates", "Tarafs (Provinces ruled by Tarafdars/Amirs); Gawan curtailed Tarafdars via Khalisa"],
                    ["Monumental Heritage", "Virupaksha, Vittala (Stone Chariot), Hazara Rama, Mahanavami Dibba", "Gol Gumbaz (Bijapur Adil Shahis), Charminar (Golconda Qutb Shahis), Chand Minar"],
                    ["Points of Conflict", "3 Perennial Zones: Raichur Doab, Krishna-Godavari Delta, Marathwada Konkan coast", "Broke after 1481 into 5 Deccan Sultanates (Bijapur, Golconda, Ahmadnagar, Bidar, Berar)"]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/vijayanagara_empire.png", "caption": "Vijayanagara Empire: Dynasties, Nayankara System & Hampi Monuments", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Krishnadeva Raya", "Amuktamalyada", "Ashtadiggajas", "Amaranayakas", "Talikota", "Mahmud Gawan"]
    },
    {
        "id": "topic_92_med_provincial",
        "slNo": 92,
        "title": "Regional Kingdoms: Jaunpur, Bengal, Gujarat, Malwa, Mewar & Kashmir",
        "era": "medieval",
        "category": "Provincial & Deccan Kingdoms",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 12) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Jaunpur (Sharqi Dynasty):</strong> Founded by Malik Sarwar (1394); reached cultural peak under <strong>Ibrahim Shah Sharqi</strong>—earning the title <strong>'Shiraz of the East'</strong> (built Atala Masjid with sloping propylon towers, sans minarets).",
            "<strong>Gujarat Sultanate:</strong> Founded by Zafar Khan (Muzaffar Shah); <strong>Ahmad Shah I</strong> founded Ahmedabad (1411); <strong>Mahmud Begada</strong> (greatest ruler) built Mustafabad & Champaner, fought Portuguese at Battle of Diu (1509).",
            "<strong>Malwa (Mandu):</strong> Founded by Dilawar Khan Ghuri; Hoshang Shah & Mahmud Khalji built Jahaz Mahal & Hindola Mahal at Mandu ('City of Joy'); Baz Bahadur & Rani Roopmati romanticized.",
            "<strong>Mewar (Rajputana):</strong> <strong>Rana Kumbha</strong> built the 9-storey <strong>Vijay Stambha (Victory Tower)</strong> at Chittor & Kumbhalgarh Fort; <strong>Rana Sanga</strong> defeated Malwa & Lodis before falling to Babur at Khanwa (1527).",
            "<strong>Kashmir (Shah Mir Dynasty):</strong> <strong>Zain-ul-Abidin (1420–1470 CE)</strong> revered as <strong>'Bud Shah' (Akbar of Kashmir)</strong>—abolished Jizyah, banned cow slaughter, invited exiled Hindus back, promoted shawls & paper-making, and built Zaina Lanka on Wular Lake."
        ],
        "fullNotes": "During the 15th century, regional kingdoms fostered magnificent vernacular literature and syncretic provincial architecture blending Delhi Sultanate forms with local Hindu-Jain craftsmanship.\n\nBengal (Iliyas Shahi & Husain Shahi): Alauddin Husain Shah (1493–1519) was celebrated as 'Krishna's incarnation' by Bengali Vaishnavas (patronized Chaitanya Mahaprabhu and Maladhar Basu's translation of Bhagavata Purana into Bengali).\n\nAssam (Ahom Kingdom): Sukapha founded the Ahom state (1228 CE); resisted Mughal expansion repeatedly under Lachit Borphukan (Battle of Saraighat 1671) and preserved chronicles called Buranjis.\n\nOdisha (Gajapatis): Kapilendra Deva founded the Gajapati dynasty; Sarala Dasa composed the first Odia Mahabharata.",
        "tables": [],
        "images": [
            {"path": "assets/images/up_jaunpur_saltante.png", "caption": "Jaunpur Sharqi Sultanate: 'Shiraz of the East' & Regional Architecture", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Shiraz of the East", "Atala Masjid", "Zain-ul-Abidin", "Mahmud Begada", "Rana Kumbha", "Ahom"]
    },
    {
        "id": "topic_93_med_babur_humayun",
        "slNo": 93,
        "title": "Early Mughals: Babur & Humayun (1526–1556 CE)",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 13) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Babur's Ancestry & Panipat (1526):</strong> Descendant of Timur (paternal) & Genghis Khan (maternal); invited by Daulat Khan Lodi & Alam Khan; defeated Ibrahim Lodi at <strong>First Battle of Panipat (April 21, 1526)</strong> using <strong>Tulughma</strong> flanking tactics & <strong>Araba</strong> cart-gunpowder defense (masters Ustad Ali & Mustafa).",
            "<strong>Babur's 4 Consecutive Indian Battles (Mnemonic: Pa-Kha-Cha-Gha):</strong> 1526 Panipat (Ibrahim Lodi), 1527 <strong>Khanwa</strong> (Rana Sanga—Babur declared Jihad & assumed <em>Ghazi</em>), 1528 <strong>Chanderi</strong> (Medini Rai), 1529 <strong>Ghagra</strong> (Mahmud Lodi & Nusrat Shah Afghans).",
            "<strong>Literary Legacy:</strong> Authored autobiography <strong>Tuzuk-i-Baburi (Baburnama)</strong> in Chagatai Turkish (later translated into Persian by Abdur Rahim Khan-i-Khanan); introduced Charbagh Persian gardens in India.",
            "<strong>Humayun (1530–40 & 1555–56):</strong> Built <em>Dinpanah</em> library at Delhi; defeated Bahadur Shah of Gujarat; lost battles of <strong>Chausa (1539)</strong> & <strong>Kannauj/Bilgram (1540)</strong> to Sher Khan (Sher Shah Suri).",
            "<strong>Exile & Restoration:</strong> Took refuge with Safavid Shah Tahmasp in Persia; recaptured Delhi in 1555 (Battle of Sirhind) bringing Persian miniature painters <strong>Mir Sayyid Ali & Abdus Samad</strong>; died tumbling down library stairs in 1556; biography <em>Humayunama</em> written by sister <strong>Gulbadan Begum</strong>."
        ],
        "fullNotes": "Babur's victory at Panipat and Khanwa broke the Rajput-Afghan confederacies and introduced central Asian artillery (bronze cannons + matchlock musketeers) alongside mobile mounted archers into North Indian warfare.\n\nBabur was deeply observant of Indian flora, seasons, artisans, and irrigation (remarking on lack of ice, running water gardens, and India's vast skilled craft population).\n\nHumayun divided his inheritance generously among his disloyal brothers (Kamran, Askari, Hindal)—costing him Kabul and Kandahar reserves when Sher Shah surged from Bihar. His wife Hamida Banu Begum gave birth to Akbar at Amarkot (1542) during their arduous desert exile.",
        "tables": [],
        "images": [
            {"path": "assets/images/babur_1_.png", "caption": "Babur & Foundation of the Mughal Empire (1526–1530)", "type": "Visual Sheet"},
            {"path": "assets/images/humayun.png", "caption": "Humayun: Struggle with Suris & Safavid Artistic Legacy", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Panipat 1526", "Tulughma", "Khanwa", "Baburnama", "Chausa 1539", "Gulbadan Begum"]
    },
    {
        "id": "topic_94_med_sher_shah",
        "slNo": 94,
        "title": "The Afghan Interlude: Sher Shah Suri's Reforms (1540–1555 CE)",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 13) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Rise of Farid Khan (Sher Khan):</strong> Son of Hasan Khan (Sasaram jagirdar); earned title 'Sher Khan' from Bihar ruler Bahar Khan Lohani; crushed Humayun at Chausa (1539) & Bilgram (1540) to found Sur Empire.",
            "<strong>Revenue & Agrarian Pioneers:</strong> Measured arable land uniformly using Sikandari Gaz (32 digits/inches); introduced <strong>Patta</strong> (written title deed for tenant) and <strong>Qabuliyat</strong> (deed of agreement), fixing 1/3rd state share in crop rates (<em>Ray</em>); directly inspired Akbar's Todar Mal settlement.",
            "<strong>Currency Standardization:</strong> Abolished debased billon alloys; introduced standard <strong>Silver Rupiya (178 grains)</strong>, Gold Ashrafi, and Copper <strong>Dam (380 grains)</strong>.",
            "<strong>Highways & Postal Dak-Chowkis:</strong> Built 4 major highways, notably the <strong>Sadak-i-Azam (Grand Trunk Road)</strong> from Sonargaon (Bengal) to Attock/Indus, lined with 1,700 fortified inns (<strong>Sarais</strong>) doubling as postal relay stations.",
            "<strong>Local Law & Policing:</strong> Held village headmen (<em>Muqaddams</em>) collectively liable for highway robberies in their jurisdiction; maintained <strong>Dagh & Chehra</strong> army discipline; died at Kalinjar Fort explosion (1545); buried in iconic octagonal lake-tomb at <strong>Sasaram (Bihar)</strong>."
        ],
        "fullNotes": "During a brief 5-year reign (1540–1545), Sher Shah Suri laid the entire fiscal, administrative, and commercial blueprint upon which Akbar later constructed the Mughal Empire.\n\nAdministrative Units: Empire -> 47 Sarkars (Shiqdar-i-Shiqdaran for law/order, Munsif-i-Munsifan for civil/revenue justice) -> Parganas (Shiqdar, Amin/Munsif, Fotedar treasurer, and two Karkuns keeping Persian & Hindi records) -> Villages.\n\nAbbas Khan Sarwani documented his administrative genius in Tarikh-i-Sher Shahi, commissioned by Emperor Akbar.",
        "tables": [],
        "images": [
            {"path": "assets/images/sher_shah_suri.png", "caption": "Sher Shah Suri: Silver Rupiya, Patta-Qabuliyat & Grand Trunk Road", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Sher Shah Suri", "Patta", "Qabuliyat", "Silver Rupiya", "Grand Trunk Road", "Sasaram"]
    },
    {
        "id": "topic_95_med_akbar",
        "slNo": 95,
        "title": "Akbar the Great (1556–1605 CE): Statecraft, Mansabdari & Sulh-i-Kul",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 13) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Consolidation & Second Battle of Panipat (1556):</strong> Crowned at Kalanaur under regent Bairam Khan; defeated Hemu (Vikramaditya) in 1556; ended 'Petticoat Government' (1560–62); won Battle of Haldighati (1576) against Maharana Pratap.",
            "<strong>Rajput Policy & Expansion:</strong> Forged matrimonial alliances (Amer's Bharmal/Harkha Bai), inducted Rajputs (Man Singh, Bhagwant Das, Todar Mal) as high Mansabdars, and abolished Pilgrim Tax (1563) & <strong>Jizyah (1564)</strong>.",
            "<strong>Land Revenue — Ain-i-Dahsala (1580):</strong> Surveyed land by <em>Tanab</em> bamboo-iron chain; categorized soil into <strong>Polaj, Parauti, Chachar, Banjar</strong>; fixed 1/3rd cash demand based on 10-year average prices (Todar Mal).",
            "<strong>Mansabdari System (1571–95):</strong> Dual numerical ranks—<strong>Zat</strong> (personal rank, status & salary) and <strong>Sawar</strong> (cavalry horsemen quota); grades from 10 to 5,000+ (7,000 for Mirza Aziz Koka & Raja Man Singh); paid via cash (<em>Naqdi</em>) or revenue assignments (<em>Jagirs</em>).",
            "<strong>Religious Evolution (Sulh-i-Kul):</strong> Built <strong>Ibadat Khana</strong> at Fatehpur Sikri (1575) for multi-faith debates; issued <strong>Mahzar Nama (1579)</strong> (Infallibility Decree); promulgated <strong>Tauhid-i-Ilahi / Din-i-Ilahi (1582)</strong> ethical order joined by Birbal."
        ],
        "fullNotes": "Akbar transformed a precarious conquest state into a deeply rooted Indian empire through institutional inclusion, cultural synthesis, and centralized bureaucracy.\n\nCentral Ministries: Vakil (ceremonial deputy), Wazir/Diwan-i-Kul (finance head), Mir Bakshi (military & intelligence head who signed Sarkhat salary papers), Mir Saman (imperial household/karkhanas), and Sadr-us-Sudur (religious charities/Madad-i-Maash).\n\nAkbar's Navratnas (Nine Gems): Abul Fazl (Akbarnama/Ain-i-Akbari), Faizi (poet laureate/translation head), Miyan Tansen (Gwalior music legend), Raja Birbal (wit/Mahesh Das), Raja Todar Mal (revenue genius), Raja Man Singh (general), Abdul Rahim Khan-i-Khanan (Hindi Dohas & Baburnama translator), Fakir Aziao-Din, and Mulla Do-Piyaza.",
        "tables": [
            {
                "headers": ["Land Classification (Dahsala)", "Cultivation Cycle", "Mughal Soil Tax Rule"],
                "rows": [
                    ["Polaj", "Cultivated annually without ever lying fallow", "Full 1/3rd annual revenue collected every harvest."],
                    ["Parauti", "Left fallow temporarily for 1–2 years to regain fertility", "Taxed at full rate only when actually cultivated."],
                    ["Chachar", "Left fallow for 3–4 years", "Concessional progressive tax climbing to full rate by Year 5."],
                    ["Banjar", "Uncultivated wasteland for 5+ years", "Heavily subsidized nominal rates initially to incentivize clearing."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/akbar_the_great.png", "caption": "Akbar the Great: Mansabdari, Ain-i-Dahsala, Fatehpur Sikri & Sulh-i-Kul", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Panipat 1556", "Mansabdari", "Zat and Sawar", "Dahsala", "Ibadat Khana", "Din-i-Ilahi", "Sulh-i-Kul"]
    },
    {
        "id": "topic_96_med_jahangir_shahjahan",
        "slNo": 96,
        "title": "Jahangir (1605–27) & Shah Jahan (1628–58): Zenith of Mughal Art",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 13) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Jahangir (Salim, 1605–27):</strong> Set up <em>Zanjir-i-Adl</em> (Golden Chain of Justice) at Agra; executed Guru Arjan Dev (1606) for aiding rebel Khusrau; subdued Mewar (Amar Singh, 1615); lost Kandahar to Persia; wrote Persian <strong>Tuzuk-i-Jahangiri</strong>.",
            "<strong>Nur Jahan Junta & Art Zenith:</strong> Empress Nur Jahan's father Itimad-ud-Daulah received India's first full white marble monument using <strong>Pietra Dura</strong> inlay; Mughal miniature painting peaked under <strong>Ustad Mansur</strong> (fauna/flora) & <strong>Abul Hasan</strong>.",
            "<strong>European Envoys at Jahangir's Court:</strong> Captain William Hawkins (1608) & <strong>Sir Thomas Roe (1615–19)</strong> won permission to set up English East India Company factories at Surat.",
            "<strong>Shah Jahan (Khurram, 1628–58):</strong> Annexed Ahmadnagar (1636), made Golconda & Bijapur tributaries; introduced <strong>Month-Scale (Mahwar)</strong> rule in Mansabdari; suffered Kandahar losses & 1657–58 War of Succession.",
            "<strong>Golden Age of Mughal Architecture:</strong> Replaced red sandstone with Shahjahani white marble: <strong>Taj Mahal</strong> (Ustad Ahmad Lahori), <strong>Red Fort & Jama Masjid</strong> in Shahjahanabad (Delhi), Moti Masjid (Agra), Peacock Throne; chronicled by Abdul Hamid Lahori (<em>Padshahnama</em>)."
        ],
        "fullNotes": "Jahangir perfected naturalism in Mughal painting, advancing individual portraiture, botanical studies (e.g., Turkey cock, Siberian crane), and European chiaroscuro halo symbolism, while introducing Du-Aspa Sih-Aspa in cavalry ranks.\n\nShah Jahan shifted the imperial capital from Agra to Shahjahanabad (Old Delhi, 1638) and Patronized Prince Dara Shikoh (philosopher-scholar who translated 52 Upanishads into Persian as Sirr-i-Akbar and wrote Majma-ul-Bahrain, 'Mingling of Two Oceans').\n\nBattle of Samugarh (1658): Aurangzeb defeated Dara Shikoh and imprisoned Shah Jahan in Agra Fort until 1666.",
        "tables": [],
        "images": [
            {"path": "assets/images/jahangir.png", "caption": "Jahangir: Golden Chain of Justice, Nur Jahan & Painting Zenith", "type": "Visual Sheet"},
            {"path": "assets/images/shah_jahan.png", "caption": "Shah Jahan: Taj Mahal, Shahjahanabad & Mughal Architectural Climax", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Zanjir-i-Adl", "Thomas Roe", "Pietra Dura", "Du-Aspa Sih-Aspa", "Shahjahanabad", "Dara Shikoh"]
    },
    {
        "id": "topic_97_med_aurangzeb",
        "slNo": 97,
        "title": "Aurangzeb Alamgir (1658–1707 CE): Deccan Ulcer & Mughal Decline",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 13–14) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Orthodox Religious Shift:</strong> Styled <em>Alamgir</em> & <em>Zinda Pir</em>; banned Kalima on coins, Nauroz, court music (though largest Persian books on Indian classical music were written then!), Jharokha Darshan & Tuladan; re-imposed <strong>Jizyah (1679)</strong>; compiled <strong>Fatawa-i-Alamgiri</strong>.",
            "<strong>Northern Rebellions:</strong> Faced agrarian-religious uprisings by <strong>Jats</strong> (Gokla, Rajaram, Churaman), <strong>Satnamis (1672)</strong>, Bundelas (Chhatrasal), <strong>Sikhs</strong> (execution of Guru Tegh Bahadur in 1675 -> creation of Khalsa by Guru Gobind Singh in 1699), and <strong>Rajputs</strong> (Durgadas Rathore of Marwar).",
            "<strong>Treaty of Purandar (1665) & Maratha Wars:</strong> Mirza Raja Jai Singh forced Shivaji to sign Purandar Treaty (surrendered 23 forts); Shivaji escaped Agra detention (1666) & later crowned Chhatrapati (1674).",
            "<strong>'Deccan Ulcer' (1681–1707):</strong> Spent his final 26 years campaigning south of the Narmada—annexed <strong>Bijapur (1686)</strong> & <strong>Golconda (1687)</strong>, executed Sambhaji (1689), yet failed to crush Maratha guerrilla war.",
            "<strong>Jagirdari Crisis (Be-Jagiri):</strong> Annexing Deccan overwhelmed available fertile Jagirs (<em>Paibaqi</em> scarcity), creating intense noble factionalism and peasant over-taxation."
        ],
        "fullNotes": "Under Aurangzeb, the Mughal Empire reached its largest geographical boundaries—from Kashmir to Jinji in Tamil Nadu—yet suffered structural internal exhaustion.\n\nHistoriographical Causes of Decline: Satish Chandra traced decline to the 'Jagirdari Crisis' (too many Mansabdars chasing too few revenue-yielding Paibaqi lands), while Irfan Habib identified the 'Agrarian Crisis' (high Zamindar/Jagirdar exactions sparking Jat, Satnami, and Sikh peasant revolts). M. Athar Ali noted military obsolescence and the absence of a fixed law of succession.",
        "tables": [],
        "images": [
            {"path": "assets/images/auranzeb.png", "caption": "Aurangzeb Alamgir: Deccan Campaigns, Rebellions & Jagirdari Crisis", "type": "Visual Sheet"},
            {"path": "assets/images/later_mughal_empire.png", "caption": "Later Mughals (1707–1857): Sayyid Brothers, Nadir Shah & Regional Breakup", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Jizyah 1679", "Fatawa-i-Alamgiri", "Treaty of Purandar", "Bijapur 1686", "Jagirdari Crisis"]
    },
    {
        "id": "topic_98_med_later_mughals",
        "slNo": 98,
        "title": "Later Mughals (1707–1857 CE) & Rise of Autonomous States",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 14) • Spectrum (Ch. 4) • Satish Chandra",
        "pointers": [
            "<strong>Factionalism & Kingmakers:</strong> Nobles split into Turani, Irani, Hindustani & Afghan factions; Sayyid Brothers (Abdullah Khan & Husain Ali) served as Kingmakers placing/deposing Jahandar Shah, Farrukhsiyar & Muhammad Shah.",
            "<strong>Three Destructive Trends:</strong> Jahandar Shah introduced <strong>Ijarah (revenue farming)</strong>; Farrukhsiyar granted the fateful <strong>1717 Golden Farman (Dastaks)</strong> to the English East India Company.",
            "<strong>Foreign Invasions:</strong> Persian ruler <strong>Nadir Shah (1739, Battle of Karnal)</strong> looted Peacock Throne & Koh-i-Noor; Afghan <strong>Ahmad Shah Abdali</strong> invaded 7 times, crushing the Marathas at <strong>Third Battle of Panipat (1761)</strong>.",
            "<strong>Three Categories of 18th-Century Successor States:</strong><br>1. <em>Successor States:</em> Bengal (Murshid Quli Khan), Awadh (Saadat Khan), Hyderabad (Nizam-ul-Mulk Asaf Jah).<br>2. <em>Independent Kingdoms:</em> Mysore (Haidar Ali & Tipu Sultan), Kerala/Travancore (Martanda Varma), Rajputs (Sawai Jai Singh).<br>3. <em>Rebel / New States:</em> Marathas, Sikhs (Ranjit Singh), Jats (Suraj Mal), Rohillas & Bangash."
        ],
        "fullNotes": "18th-century India was NOT a dark age of total anarchy, as older colonial historians argued; rather, it witnessed vibrant regional state formation, banking hubs (Jagat Seths of Bengal), and agricultural commercialization alongside declining Delhi central power.\n\nSawai Jai Singh of Amber (Rajputana) founded the planned city of Jaipur and built 5 astronomical observatories (Jantar Mantar) at Delhi, Jaipur, Ujjain, Mathura, and Varanasi.\n\nMaharaja Ranjit Singh united the 12 Sikh Misls (Sukerchakia Misl), built the modern 'Fauj-i-Khas' westernized army with European generals (Ventura, Allard), and signed the Treaty of Amritsar (1809) with the British.",
        "tables": [
            {
                "headers": ["Autonomous State", "Founder / Capital", "Landmark Policy / Event"],
                "rows": [
                    ["Hyderabad (1724)", "Kilich Khan (Nizam-ul-Mulk Asaf Jah) • Hyderabad", "Battle of Shakar-Kheda (1724); retained nominal Mughal allegiance; Subsided to British Subsidiary Alliance (1798)."],
                    ["Bengal (1717)", "Murshid Quli Khan • Murshidabad", "Converted Jagir lands into Khalisa; Mal-zamini revenue system; toppled at Plassey (1757)."],
                    ["Awadh (1722)", "Saadat Khan Burhan-ul-Mulk • Faizabad -> Lucknow", "Protected revenue autonomy; Shuja-ud-Daula defeated at Buxar (1764)."],
                    ["Mysore", "Haidar Ali & Tipu Sultan • Srirangapatna", "Tree of Liberty, Jacobin Club, modern rockets, state trade houses, 4 Anglo-Mysore Wars."],
                    ["Punjab (Sikh)", "Maharaja Ranjit Singh • Lahore", "12 Misls united; Fauj-i-Khas army; Treaty of Amritsar (1809) with Lord Minto."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/sikh_empire.png", "caption": "Sikh Empire & Rise of 18th-Century Regional Powers", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Ijarah", "1717 Farman", "Nadir Shah 1739", "Successor States", "Murshid Quli Khan", "Ranjit Singh"]
    },
    {
        "id": "topic_99_med_marathas",
        "slNo": 99,
        "title": "Maratha Empire: Shivaji's Swarajya, Ashtapradhan & Peshwa Confederacy",
        "era": "medieval",
        "category": "Marathas & Regional States",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 14) • Spectrum • Satish Chandra",
        "pointers": [
            "<strong>Chhatrapati Shivaji Maharaj (1627–1680 CE):</strong> Born at Shivneri; mentored by Dadoji Konddeo & saint Ramdas; killed Bijapur general Afzal Khan (1659); signed <strong>Treaty of Purandar (1665)</strong> with Jai Singh; crowned at <strong>Raigad (1674)</strong> by Pandit Gaga Bhatta.",
            "<strong>Shivaji's Revenue & Military:</strong> Measured land using <em>Kathi</em> rod (fixed 33%->40% share); collected <strong>Chauth (25%)</strong> (protection fee outside Swarajya against raids) and <strong>Sardeshmukhi (10%)</strong> (hereditary claim over Deccan); built coastal navy & light cavalry (<em>Bargirs</em> & <em>Silahdars</em>).",
            "<strong>Ashtapradhan Council:</strong> Eight ministers directly responsible to Shivaji—Peshwa (PM), Amatya (Finance), Mantri (Intelligence), Sachiv (Correspondence), Sumant (Foreign), Senapati (Army), Pandit Rao (Religion), Nyayadhish (Justice).",
            "<strong>Peshwa Era (1713–1818 CE):</strong> <strong>Balaji Vishwanath</strong> made Peshwaship hereditary & secured Mughal Chauth rights (1719); <strong>Baji Rao I</strong> expanded North ('Strike at the trunk', 40+ undefeated battles); <strong>Balaji Baji Rao (Nana Saheb)</strong> saw zenith until defeat at <strong>Third Battle of Panipat (1761)</strong>.",
            "<strong>Five Maratha Confederacy Houses:</strong> Peshwas (Poona), <strong>Gaekwads</strong> (Baroda), <strong>Scindias</strong> (Gwalior), <strong>Holkars</strong> (Indore), and <strong>Bhonsles</strong> (Nagpur)."
        ],
        "fullNotes": "Inspired by Maharashtra Dharma (Bhakti equality preached by Tukaram, Eknath, and Ramdas), Shivaji forged mobile Mavli peasant infantry and hill-fort garrisons (commanded by balanced triads: Havaldar, Sabnis, Karkhanis to check treason).\n\nRoyal House Split: After Shahu returned from Mughal captivity (1707, aided by Zulfiqar Khan), he defeated Tarabai at the Battle of Khed (1707)—establishing the Satara throne while Tarabai's line became the Royal House of Kolhapur (formalized by Treaty of Warna 1731).\n\nMahadji Scindia & Nana Phadnavis briefly revived Maratha power across Delhi after 1771, holding the British back in the First Anglo-Maratha War (Treaty of Salbai, 1782).",
        "tables": [
            {
                "headers": ["Ashtapradhan Portfolio", "Official Title & Core Responsibility under Shivaji"],
                "rows": [
                    ["Peshwa (Mukhya Pradhan)", "Prime Minister; general administration & affixing royal seal."],
                    ["Amatya (Majumdar)", "Finance Minister & Auditor of public income/expenditure."],
                    ["Waqianavis (Mantri)", "Interior Minister; royal household, daily diaries & intelligence."],
                    ["Sachiv (Shurunavis)", "Royal Correspondence & checking accuracy of Pargana accounts."],
                    ["Sumant (Dabir)", "Foreign Secretary; diplomacy, envoys & war/peace negotiations."],
                    ["Sar-i-Naubat (Senapati)", "Commander-in-Chief; recruitment, training & army discipline."],
                    ["Pandit Rao / Nyayadhish", "Religious grants/morality & Chief Justice (exempt from army duty)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/indipendence_of_india.png", "caption": "Maratha & Regional Resistance Heritage Leading into Modern Struggle", "type": "Archive"}
        ],
        "examKeywords": ["Shivaji", "Ashtapradhan", "Chauth", "Sardeshmukhi", "Baji Rao I", "Third Battle of Panipat"]
    },
    {
        "id": "topic_100_med_bhakti_sufi",
        "slNo": 100,
        "title": "Bhakti & Sufi Syncretic Movements + Women Saints",
        "era": "medieval",
        "category": "Bhakti & Sufi Movements",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 15) • PMF IAS • Satish Chandra",
        "pointers": [
            "<strong>Southern Genesis (6th–9th CE):</strong> Tamil <strong>Alvars</strong> (12 Vaishnava saints, inc. <strong>Andal</strong>) and <strong>Nayanars</strong> (63 Shaiva saints—Appar, Sambandar, Sundarar, Manikkavachakar); Karnataka Lingayat/Virashaiva movement founded by <strong>Basavanna</strong> (12th c., opposed caste & idols via <em>Vachanas</em>).",
            "<strong>Philosophical Acharyas:</strong> Shankara (Advaita/Non-dualism), <strong>Ramanuja</strong> (Vishishtadvaita/Qualified non-dualism), Madhava (Dvaita/Dualism), Nimbarka (Dvaitadvaita), Vallabhacharya (Shuddhadvaita / Pushtimarg).",
            "<strong>Nirguna vs. Saguna Bhakti:</strong> <em>Nirguna</em> (formless God—<strong>Kabir</strong>'s Bijak, <strong>Guru Nanak</strong>'s Ik Onkar, Ravidas, Dadu Dayal) vs. <em>Saguna</em> (attributeful avatar—<strong>Tulsidas</strong>'s Ramcharitmanas, Surdas's Sursagar, Chaitanya, Mirabai).",
            "<strong>Maharashtra Dharma (Varkari Panth):</strong> Centered at Pandharpur (Vithoba)—<strong>Jnaneswar</strong> (Jnaneswari), Namdev, Eknath, <strong>Tukaram</strong> (Abhangas), and Samarth Ramdas (Dasbodh).",
            "<strong>Major Women Bhakti Saints:</strong> <strong>Andal</strong> (Tamil, 'Goda'), <strong>Karaikkal Ammaiyar</strong> (Shaiva Nayanar), <strong>Akka Mahadevi</strong> (Karnataka Virashaiva), <strong>Lal Ded</strong> (Kashmir Vakhs), <strong>Mirabai</strong> (Mewar Krishna devotion), Janabai & Bahinabai.",
            "<strong>Four Sufi Silsilahs:</strong> <strong>Chishti</strong> (Moinuddin, Baba Farid, Nizamuddin Auliya—renounced state/loved Sama), <strong>Suhrawardi</strong> (Bahauddin Zakariya—accepted wealth/posts), <strong>Qadiri</strong> (Miyam Mir, Dara Shikoh), <strong>Naqshbandi</strong> (Baqi Billah, Ahmad Sirhindi—orthodox Sharia, opposed Sama)."
        ],
        "fullNotes": "The Bhakti and Sufi movements served as medieval India's most powerful democratic socio-religious revolution—breaking Sanskrit/Persian clerical monopolies by elevating regional vernaculars (Hindi/Awadhi/Braj, Marathi, Bengali, Assamese, Punjabi, Tamil, Kannada).\n\nSikhism Evolution: Founded by Guru Nanak Dev (1469–1539, Talwandi), institutionalized through Guru Angad (Gurmukhi script), Guru Amar Das (Langar & Manji system), Guru Ram Das (Amritsar), Guru Arjan Dev (compiled Adi Granth & built Harmandir Sahib), Guru Hargobind (Miri-Piri & Akal Takht), Guru Tegh Bahadur (martyred 1675), and Guru Gobind Singh (Khalsa 1699 & 5 Ks).",
        "tables": [
            {
                "headers": ["Tradition / Silsilah", "Key Exponents & Text", "Attitude Toward State, Caste & Music"],
                "rows": [
                    ["Nirguna Bhakti", "Kabir (Bijak), Guru Nanak (Japji), Ravidas, Dadu Dayal", "Formless God; fierce rejection of caste, idol worship & priestly rituals."],
                    ["Saguna Bhakti", "Tulsidas, Surdas, Mirabai, Chaitanya, Sankardev", "Personal devotion to Rama/Krishna; rich vernacular poetry, kirtans & temple festivals."],
                    ["Chishti Sufis (Ajmer/Delhi)", "Moinuddin Chishti, Qutbuddin Bakhtiyar Kaki, Baba Farid, Nizamuddin Auliya", "Shunned royal courts & land grants; embraced poverty (Futuh) & Sama musical assemblies."],
                    ["Suhrawardi & Naqshbandi", "Bahauddin Zakariya (Multan) / Shaikh Ahmad Sirhindi (Mujaddid)", "Suhrawardi accepted royal titles & wealth; Naqshbandi insisted on orthodox Sharia & opposed Wahdat-ul-Wujud."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/up_socio_religious_movement.png", "caption": "Bhakti & Sufi Syncretism: Saints, Vernaculars & Sikh Heritage", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Basavanna", "Kabir", "Guru Nanak", "Tukaram", "Mirabai", "Nizamuddin Auliya", "Sama"]
    },
    # Expanding Medieval to 22 clean distinct modules by breaking high-weight areas cleanly (83..104)
    {
        "id": "topic_101_med_early_kashmir_east",
        "slNo": 101,
        "title": "Eastern & Himalayan Medieval Dynasties: Assam, Odisha & Kashmir",
        "era": "medieval",
        "category": "Early Medieval India",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 9–12) • PMF IAS",
        "pointers": [
            "<strong>Eastern Gangas of Kalinga (Odisha):</strong> Anantavarman Chodaganga built <strong>Jagannath Temple (Puri)</strong>; Narasimhadeva I constructed <strong>Sun Temple at Konark (Black Pagoda)</strong>.",
            "<strong>Somavamshis of Odisha:</strong> Built towering Rekha Deul masterpieces including <strong>Lingaraja Temple</strong> (Bhubaneswar) and Rajarani Temple.",
            "<strong>Ahom Dynasty (Assam, 1228–1826 CE):</strong> Founded by Tai-Shan prince <strong>Sukapha</strong>; implemented Paik forced-corvee labor system; kept royal prose chronicles (<strong>Buranjis</strong>); heroically defeated Mughals at <strong>Battle of Saraighat (1671)</strong> under Lachit Borphukan.",
            "<strong>Kashmir Architecture & Syncretism:</strong> Lalitaditya Muktapida (Karkota) built Gandhara-Gupta-Roman synthesis <strong>Martand Sun Temple</strong>; Queen Didda ruled effectively as de facto sovereign; Zain-ul-Abidin abolished cow slaughter and translated Mahabharata & Rajatarangini into Persian."
        ],
        "fullNotes": "Beyond the Indo-Gangetic heartland, early and late medieval frontiers forged resilient indigenous kingdoms that repelled central invasions and produced distinctive cultural syntheses—particularly Odishan Kalinga architecture, Assam's Paik military-agrarian mobilization, and Kashmir's Sanskrit-Persian cultural bridge.",
        "tables": [],
        "images": [],
        "examKeywords": ["Konark", "Jagannath Puri", "Ahom", "Buranjis", "Saraighat", "Martand Sun Temple"]
    },
    {
        "id": "topic_102_med_mughal_economy_society",
        "slNo": 102,
        "title": "Mughal Economy, Agrarian Society, Urban Crafts & Global Trade",
        "era": "medieval",
        "category": "Mughal Empire",
        "sourceBook": "Satish Chandra • Poonam Dalal Dahiya (Ch. 13) • PMF IAS",
        "pointers": [
            "<strong>Peasant Strata:</strong> <em>Khud-kasht</em> (resident hereditary cultivators with own ploughs), <em>Pahi-kasht</em> (non-resident seasonal migrants paying lower rates), and <em>Muzarian</em> (tenant sharecroppers).",
            "<strong>Zamindars' Dual Role:</strong> Hereditary rural elite holding <em>Milkiyat</em> (personal land) and collecting state revenue for a commission (<em>Nankar / Malikana</em> ~10%), maintaining private armed retainers.",
            "<strong>New World Crops (Columbian Exchange):</strong> Tobacco, Maize, Potato, Chilli, Tomato, Pineapple, and Cashew entered India via Portuguese links in the 16th–17th centuries.",
            "<strong>Commercial Finance & Hundis:</strong> Sarrafs (moneychangers/bankers) facilitated inland remittances via <strong>Hundis</strong> (bills of exchange) and maritime insurance (<em>Bima</em>), turning India into a global bullion sink ('abyss of gold and silver')."
        ],
        "fullNotes": "Sixteenth- and seventeenth-century Mughal India accounted for nearly 24% of global GDP, exporting high-grade Bengal muslin (Dhaka), Coromandel chintz/calicoes, Gujarat indigo (Sarkhej/Bayana), saltpeter (Bihar gunpowder), and raw silk via Surat, Masulipatnam, and Hooghly.",
        "tables": [
            {
                "headers": ["Mughal Rural/Commercial Term", "Exact Economic Meaning"],
                "rows": [
                    ["Khud-kasht vs. Pahi-kasht", "Resident peasant cultivator vs. migratory cultivator farming outside own village."],
                    ["Khalisa vs. Jagir vs. Madad-i-Maash", "Crown reserve land vs. noble salary land vs. tax-free religious/scholarly grant (Suyurghal)."],
                    ["Bigha-i-Ilahi & Polaj", "Standardized Akbar survey area (~0.6 acre) & top fertile annually cropped soil."],
                    ["Hundi & Sarraf", "Indigenous credit bill of exchange & banker/assayer controlling silver inflows."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/muhgal_empire.png", "caption": "Mughal Empire Economy, Zabt Revenue & Karkhana Crafts", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Khud-kasht", "Pahi-kasht", "Zamindar", "Hundi", "Sarraf", "Madad-i-Maash"]
    },
    {
        "id": "topic_103_med_music_literature_painting",
        "slNo": 103,
        "title": "Medieval Painting, Persian/Vernacular Literature & Hindustani Music",
        "era": "medieval",
        "category": "Medieval Culture",
        "sourceBook": "Poonam Dalal Dahiya (Ch. 11–13) • Nitin Singhania • Ishani Pandya",
        "pointers": [
            "<strong>Mughal Miniature School:</strong> Founded by Mir Sayyid Ali & Abdus Samad (Humayun); Akbar's <em>Hamzanama</em> (1,400 cloth paintings) by <strong>Daswant & Basawan</strong>; Jahangir's zenith (<strong>Ustad Mansur, Bichitr, Abul Hasan</strong>); Aurangzeb dispersed artists to Rajasthan & Pahari hills.",
            "<strong>Rajasthani & Pahari Sub-Schools:</strong> Kishangarh (Nihal Chand's iconic <em>Bani Thani</em>), Bundi-Kotah (hunting/nature), Mewar (Ragamala), and Kangra/Basohli (Samsar Chand, Radha-Krishna Gita Govinda lyricism).",
            "<strong>Persian Histories (Sultanate & Mughals):</strong> Ziauddin Barani (<em>Tarikh-i-Firoz Shahi</em>, <em>Fatwa-i-Jahandari</em>), Abul Fazl (<em>Akbarnama / Ain-i-Akbari</em>), Badauni (<em>Muntakhab-ut-Tawarikh</em>—critical of Akbar), Khafi Khan (<em>Muntakhab-ul-Lubab</em>).",
            "<strong>Music Synthesis:</strong> Amir Khusrau blended Persian & Indian ragas (invented Qawwali, Khayal & Tarana); Raja Man Singh Tomar compiled <em>Man Kautuhal</em> promoting Dhrupad; Tansen served at Akbar's court (Raga Deepak & Miyan ki Malhar); Muhammad Shah 'Rangila' patronized Sitar/Khayal."
        ],
        "fullNotes": "Unlike rigid stereotypes, Persian chroniclers translated major Sanskrit classics (Mahabharata as Razmnama, Lilavati by Faizi, Atharva Veda, Panchatantra as Anwar-i-Suhaili) inside Akbar's Maktab Khana (Translation Bureau), cementing deep Indo-Persian literary dialogue.",
        "tables": [],
        "images": [],
        "examKeywords": ["Daswant", "Ustad Mansur", "Bani Thani", "Ain-i-Akbari", "Razmnama", "Tansen"]
    },
    {
        "id": "topic_104_med_travellers_chronology",
        "slNo": 104,
        "title": "Medieval Foreign Travellers: Accounts & Master Chronology",
        "era": "medieval",
        "category": "Sources & Travellers",
        "sourceBook": "PMF IAS • Poonam Dalal Dahiya • Satish Chandra",
        "pointers": [
            "<strong>Al-Biruni (Khwarizm, c. 1020s):</strong> Accompanied Mahmud Ghazni; mastered Sanskrit; wrote <strong>Kitab-ul-Hind</strong> detailing caste, Indian astronomy (Aryabhata/Brahmagupta), festivals, and science.",
            "<strong>Marco Polo (Venice, 1288–93):</strong> Visited Pandyan kingdom (Kayal port) and Kakatiya queen <strong>Rudrama Devi</strong>; described pearl trade & textiles.",
            "<strong>Ibn Battuta (Morocco, 1333–47):</strong> Served as Qazi of Delhi under Muhammad bin Tughlaq; wrote <strong>Rihla</strong> detailing Sultanate postal relay (<em>Uluq & Dawa</em>), Delhi, Sati, and Vijayanagara/Malabar.",
            "<strong>Vijayanagara Chroniclers:</strong> Nicolo Conti (1420), Abdur Razzaq (1443—heralded Hampi as unmatched city), Afanasy Nikitin (Russia—Bahmani 1470), Domingo Paes & Duarte Barbosa (KDR's golden age).",
            "<strong>Mughal European Observers:</strong> Ralph Fitch, William Hawkins, Sir Thomas Roe, Francisco Pelsaert (Dutch—poverty & indigo), Francois Bernier (French doctor—argued absence of private land ownership stifled progress), Jean-Baptiste Tavernier (French jeweler—Koh-i-Noor & mines), Niccolao Manucci (Italian—<em>Storia do Mogor</em>)."
        ],
        "fullNotes": "Foreign accounts provide vivid economic prices, port statistics, gender norms, and urban topography often omitted by court-centric Persian panegyrists.",
        "tables": [
            {
                "headers": ["Foreign Traveller & Country", "Indian Reign Visited", "Notable Book / Primary Observation"],
                "rows": [
                    ["Al-Biruni (Uzbekistan/Persia)", "Mahmud Ghazni raids (11th c.)", "Kitab-ul-Hind (Tahqiq-i-Hind): Caste rigidity, Indian science & philosophy."],
                    ["Marco Polo (Venice, Italy)", "Pandya & Kakatiya Rudrama Devi (1292)", "The Travels: Pandyan pearl fishing, Rudrama Devi's wise female rule."],
                    ["Ibn Battuta (Morocco)", "Muhammad bin Tughlaq (1333–47)", "Rihla: Postal courier Uluq (horse) & Dawa (foot), Delhi ramparts & Sati."],
                    ["Abdur Razzaq (Persia)", "Deva Raya II of Vijayanagara (1443)", "Matla-us-Sadain: Seven concentric fort walls of Hampi & prosperous bazaars."],
                    ["Francois Bernier (France)", "Shah Jahan / Aurangzeb (1656–68)", "Travels in the Mogul Empire: Crown land ownership critique & Karkhana workshops."],
                    ["Jean-Baptiste Tavernier (France)", "Shah Jahan / Aurangzeb", "Six Voyages: Golconda diamond mines (Kollur) & Indian currency valuation."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Al-Biruni", "Marco Polo", "Ibn Battuta", "Abdur Razzaq", "Francois Bernier", "Tavernier"]
    }
]

MODERN_TOPICS = [
    {
        "id": "topic_105_mod_europeans",
        "slNo": 105,
        "title": "Advent of Europeans & Anglo-French Carnatic Wars (1498–1763)",
        "era": "modern",
        "category": "Advent of Europeans",
        "sourceBook": "Spectrum (Rajiv Ahir Ch. 3) • Poonam Dalal Dahiya (Ch. 16)",
        "pointers": [
            "<strong>Order of Arrival (Mnemonic: P-D-E-Da-F):</strong> Portuguese (1498) -> Dutch (1602) -> English (1600/08) -> Danes (1616) -> French (1664).",
            "<strong>Portuguese Monopoly:</strong> Vasco da Gama (Calicut, 1498); Francisco de Almeida (<strong>Blue Water Policy</strong>); <strong>Alfonso de Albuquerque</strong> (captured Goa 1510 from Bijapur; banned Sati); <strong>Cartaze system</strong> (sea-pass monopoly); Nino da Cunha shifted capital Cochin -> Goa.",
            "<strong>English Early Milestones:</strong> Royal Charter (1600); Surat factory (1613, Thomas Aldworth/Roe); <strong>Golden Farman</strong> of Golconda (1632); Madras (1639, Fort St. George); Bombay dowry (1662); Calcutta (1690, Job Charnock); 1717 Farrukhsiyar's <strong>Magna Carta</strong>.",
            "<strong>Three Carnatic Wars (1746–63):</strong><br>1st (1746–48, Austrian Succession): Battle of St. Thome; Treaty of Aix-la-Chapelle.<br>2nd (1749–54): Dupleix vs. Robert Clive (Arcot Siege 1751); Treaty of Pondicherry.<br>3rd (1758–63, Seven Years War): Sir Eyre Coote defeated Count de Lally at <strong>Battle of Wandiwash (1760)</strong>; Treaty of Paris (1763) ended French political power."
        ],
        "fullNotes": "Driven by Ottoman disruption of Levant spice routes and Mercantilism, European companies competed fiercely along India's coasts. While the Dutch (VOC) prioritized Indonesian spices after losing the Battle of Bedara/Chinsurah (1759) to the English, the English East India Company won global supremacy over France thanks to private joint-stock autonomy, stronger Royal Navy command, superior Bengal finances after 1757, and Dupleix's premature recall.",
        "tables": [
            {
                "headers": ["European Power", "Year Arrived & First Factory", "Key Governor / Turning Battle"],
                "rows": [
                    ["Portuguese (Estado da India)", "1498 • Cochin (1503) & Cannanore", "Almeida (Blue Water); Albuquerque (Goa 1510); Cartaze sea permit."],
                    ["Dutch (VOC)", "1602 • Masulipatnam (1605), Pulicat", "Lost Amboyna spice rivalry -> crushed by English at Battle of Bedara (1759)."],
                    ["English EIC", "1600 Charter • Surat (1613), Masulipatnam (1611)", "Clive (Arcot 1751, Plassey 1757); Coote (Wandiwash 1760)."],
                    ["French EIC", "1664 (Colbert) • Surat (1668), Pondicherry (1673)", "Dupleix (originated Subsidiary Alliance); defeated at Wandiwash (1760)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/birtish_establishment.png", "caption": "Advent of Europeans & British Territorial Expansion in India", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Vasco da Gama", "Blue Water Policy", "Albuquerque", "Wandiwash 1760", "Battle of Bedara"]
    },
    {
        "id": "topic_106_mod_british_conquest",
        "slNo": 106,
        "title": "British Conquest: Bengal, Mysore, Marathas, Sindh & Punjab (1757–1849)",
        "era": "modern",
        "category": "British Conquest & Consolidation",
        "sourceBook": "Spectrum (Ch. 5) • Poonam Dalal Dahiya (Ch. 16) • B.L. Grover",
        "pointers": [
            "<strong>Bengal Turning Points:</strong> <strong>Battle of Plassey (1757)</strong>—Clive betrayed Siraj-ud-Daulah via Mir Jafar & Jagat Seths; <strong>Battle of Buxar (1764)</strong>—Hector Munro defeated allied forces of Mir Qasim, Shuja-ud-Daula (Awadh) & Shah Alam II -> <strong>Treaty of Allahabad (1765)</strong> granted EIC <strong>Diwani rights</strong> & launched Dual Government (1765–72).",
            "<strong>Four Anglo-Mysore Wars (1767–99):</strong> 1st (Haider Ali victorious -> Madras Treaty 1769); 2nd (Portonovo defeat -> Mangalore Treaty 1784); 3rd (Tipu ceded half kingdom -> Seringapatam 1792); 4th (1799—Wellesley killed Tipu Sultan).",
            "<strong>Three Anglo-Maratha Wars (1775–1818):</strong> 1st (Treaty of Salbai 1782); 2nd (Wellesley imposed Subsidiary Alliance—Treaty of Bassein 1802); 3rd (Hastings abolished Peshwaship in 1818 after Kirkee/Ashti).",
            "<strong>Sindh & Punjab Annexation:</strong> Charles Napier annexed Sindh (1843, 'Peccavi'); two Anglo-Sikh Wars (Treaty of Lahore 1846 -> Dalhousie annexed Punjab in 1849 after Battle of Gujarat).",
            "<strong>Imperial Annexation Policies:</strong> Warren Hastings' <em>Ring-Fence Policy</em> -> Wellesley's <strong>Subsidiary Alliance</strong> (1798, first Hyderabad) -> Dalhousie's <strong>Doctrine of Lapse</strong> (Satara 1848, Sambalpur, Udaipur, Jhansi 1853, Nagpur 1854; Awadh 1856 on misgovernance)."
        ],
        "fullNotes": "Between 1757 and 1856, the English East India Company methodically absorbed the entire Indian subcontinent using divide-and-rule diplomacy, superior Bengal revenue mobilization, and modern flintlock-artillery armies.\n\nCrucial Distinction: Plassey (1757) was a diplomatic conspiracy yielding political leverage in Bengal, whereas Buxar (1764) was an outright military triumph over northern India's three chief sovereigns, transforming the EIC into India's supreme territorial ruler under Warren Hastings (first Governor-General of Bengal, 1773).",
        "tables": [
            {
                "headers": ["War Series", "Timeline & Key Indian Rulers", "Decisive Treaty & Territorial Outcome"],
                "rows": [
                    ["Bengal Wars (Plassey & Buxar)", "1757 (Siraj) & 1764 (Mir Qasim, Awadh, Shah Alam II)", "Treaty of Allahabad (1765): EIC won Diwani of Bengal, Bihar & Orissa."],
                    ["Anglo-Mysore (4 Wars)", "1767–1799 • Haidar Ali & Tipu Sultan", "Madras (1769), Mangalore (1784), Seringapatam (1792), Fall of Tipu (1799)."],
                    ["Anglo-Maratha (3 Wars)", "1775–1818 • Nana Phadnavis, Scindia, Bajirao II", "Salbai (1782), Bassein (1802), Abolition of Peshwa & Satara creation (1818)."],
                    ["Anglo-Sikh (2 Wars)", "1845–1849 • Rani Jindan, Lal Singh, Dalip Singh", "Lahore (1846), Bhairowal (1846), Full Annexation of Punjab by Dalhousie (1849)."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/british_clolonial_rule.png", "caption": "British Expansion, Subsidiary Alliance & Doctrine of Lapse", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Plassey 1757", "Buxar 1764", "Diwani 1765", "Subsidiary Alliance", "Doctrine of Lapse", "Tipu Sultan"]
    },
    {
        "id": "topic_107_mod_revenue_drain",
        "slNo": 107,
        "title": "Colonial Land Revenue Triad & Economic Drain of Wealth",
        "era": "modern",
        "category": "Economic Impact of British Rule",
        "sourceBook": "Spectrum (Ch. 28) • Bipan Chandra • B.L. Grover",
        "pointers": [
            "<strong>1. Permanent Settlement / Zamindari (1793):</strong> Introduced by <strong>Lord Cornwallis</strong> (planned by John Shore) in Bengal, Bihar, Orissa (~19% area); Zamindars made absolute owners paying fixed 10/11th revenue under harsh <strong>Sunset Law</strong>; sparked Sub-infeudation (Patnidari) & peasant serfdom.",
            "<strong>2. Ryotwari System (1820):</strong> Introduced by <strong>Thomas Munro & Alexander Read</strong> (tested Baramahal 1792) in Madras, Bombay, Assam (~51% area); direct settlement with individual peasant (<em>Ryot</em>), yet 50% dry-land / 60% wet-land rates drove debt to moneylenders.",
            "<strong>3. Mahalwari System (1822):</strong> Devised by <strong>Holt Mackenzie</strong> (revised by Martin Bird 1833) in Ganga Valley, NWFP, Punjab (~30% area); joint village-community (<em>Mahal</em>) assessment through headman (<em>Lambardar</em>).",
            "<strong>Economic Critique & Drain of Wealth:</strong> Pioneered by <strong>Dadabhai Naoroji</strong> (<em>Poverty and Un-British Rule in India</em>), <strong>R.C. Dutt</strong> (<em>Economic History of India</em>), M.G. Ranade, and G.V. Joshi—exposing deindustrialization ('Lancashire cotton glut'), 'Home Charges', and one-way tribute draining ~6% of Indian national income."
        ],
        "fullNotes": "British economic policy transformed India from the world's premier textile exporter into an impoverished agricultural colony supplying raw cotton, indigo, jute, and opium while buying duty-free British factory manufactures ('One-Way Free Trade' after the Charter Act of 1813).\n\nRailways (started 1853, Bombay-Thane) operated under an exploitative 5% guaranteed-profit system paid by Indian taxpayers, primarily serving British strategic troop deployment and port-hinterland raw material extraction rather than indigenous industrial linkage.",
        "tables": [
            {
                "headers": ["Revenue System", "Pioneer & Year", "Provinces & % British Area", "Revenue Intermediary & Tenant Impact"],
                "rows": [
                    ["Permanent Settlement", "Lord Cornwallis & John Shore (1793)", "Bengal, Bihar, Orissa, Varanasi (~19%)", "Zamindars owned land; state share fixed permanently (10/11th); Tenants became arbitrary tenants-at-will."],
                    ["Ryotwari System", "Thomas Munro & Alexander Read (1820)", "Madras, Bombay, Berar, Assam (~51%)", "Direct settlement with Ryot; periodic upward revision (20–30 yrs); heavy rural indebtedness."],
                    ["Mahalwari System", "Holt Mackenzie & Martin Bird (1822/33)", "UP (Awadh/Agra), Punjab, Central Provinces (~30%)", "Collective Mahal (village estate) responsibility via Lambardar; extreme joint taxation burden."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/british_adminstration.png", "caption": "Colonial Administration, Land Revenue Triad & Economic Drain", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Permanent Settlement", "Ryotwari", "Mahalwari", "Sunset Law", "Drain of Wealth", "Dadabhai Naoroji"]
    },
    {
        "id": "topic_108_mod_pre1857_revolts",
        "slNo": 108,
        "title": "People's Resistance Before 1857: Civil, Peasant & Tribal Uprisings",
        "era": "modern",
        "category": "Resistance & 1857 Revolt",
        "sourceBook": "Spectrum (Ch. 6) • Bipan Chandra • Sekhar Bandyopadhyay",
        "pointers": [
            "<strong>Sanyasi-Fakir Rebellion (1763–1800, Bengal):</strong> Led by Majnum Shah, Chirag Ali, Bhawani Pathak & Devi Chaudhurani; immortalized in Bankim Chandra's <strong>Anandamath</strong>.",
            "<strong>Paika Rebellion (1817, Odisha):</strong> Landed martial militia led by <strong>Bakshi Jagabandhu</strong> against land dispossession and salt monopoly.",
            "<strong>Agrarian/Religious Movements:</strong> Pagal Panthis (Karam Shah & Tipu Shah, Bengal), <strong>Faraizi Movement</strong> (Haji Shariatullah & Dudu Miyan), <strong>Moplah Uprisings</strong> (Malabar), and <strong>Kuka / Namdhari Movement</strong> (Punjab, Baba Ram Singh).",
            "<strong>Early Tribal Insurrections against Dikus (Outsiders):</strong> Paharias (Tilka Manjhi), Chuar/Bhumij, <strong>Kol Uprising (1831, Buddho Bhagat)</strong>, Khond Rebellion (Chakra Bisoi against Maria sacrifice ban), and Ahoms (1828, Gomdhar Konwar).",
            "<strong>Santhal Hul (1855–56):</strong> Massive rebellion of 60,000 Santhals led by <strong>Sidhu & Kanhu Murmu</strong> in Damin-i-Koh against British police, zamindars, and moneylenders—leading to creation of Santhal Parganas."
        ],
        "fullNotes": "Far from passive submission prior to 1857, a century of uninterrupted localized uprisings shattered the myth of Pax Britannica. Driven by loss of customary forest rights (Forest Acts), entry of outsider moneylenders/landlords (Dikus), salt taxes, and missionization, these grassroots rebellions laid the emotional embers for 1857.",
        "tables": [
            {
                "headers": ["Pre-1857 Revolt", "Region & Years", "Key Leaders & Root Causes"],
                "rows": [
                    ["Sanyasi-Fakir", "Bengal (1763–1800)", "Majnum Shah, Bhawani Pathak, Devi Chaudhurani • Pilgrimage tax & 1770 Famine."],
                    ["Paika Rebellion", "Khurda, Odisha (1817)", "Bakshi Jagabandhu • Rent-free land confiscation & extortionate salt taxes."],
                    ["Ramosi & Poligar Revolts", "Western Ghats & Tamil Nadu", "Chittur Singh (Ramosis); Kattabomman & Marudu Pandiyar (Poligars, 1799–1805)."],
                    ["Kol Mutiny", "Chotanagpur (1831–32)", "Buddho Bhagat • Land transfer to Sikh/Muslim outsiders & forced liquor taxes."],
                    ["Santhal Hul", "Rajmahal Hills (1855–56)", "Sidhu & Kanhu Murmu • Zamindar-Mahajan oppression in Damin-i-Koh."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Sanyasi", "Paika", "Bakshi Jagabandhu", "Santhal Hul", "Sidhu Kanhu", "Kol Mutiny"]
    },
    {
        "id": "topic_109_mod_1857",
        "slNo": 109,
        "title": "The Great Revolt of 1857: Causes, Epicenters & Queen's Proclamation",
        "era": "modern",
        "category": "Resistance & 1857 Revolt",
        "sourceBook": "Spectrum (Ch. 7) • Bipan Chandra • B.L. Grover",
        "pointers": [
            "<strong>Immediate Trigger & Start:</strong> Greased Enfield rifle cartridges (cow/pig fat); Mangal Pandey (34th NI, Barrackpore, March 29, 1857); <strong>Meerut Sepoy Mutiny (May 10, 1857)</strong> marched to Delhi proclaiming Bahadur Shah II as <em>Shahenshah-i-Hindustan</em>.",
            "<strong>Major Epicenters & Leaders:</strong> Delhi (Bahadur Shah II / Bakht Khan), Kanpur (Nana Saheb / Tatya Tope / Azimullah), Lucknow (<strong>Begum Hazrat Mahal</strong>), Jhansi (<strong>Rani Lakshmibai</strong>), Bihar/Jagdishpur (<strong>Kunwar Singh</strong>), Faizabad (Maulvi Ahmadullah Shah), Allahabad (Maulvi Liaquat Ali), Bareilly (Khan Bahadur Khan).",
            "<strong>Historiographical Debate:</strong> John Lawrence ('mere sepoy mutiny'), <strong>V.D. Savarkar</strong> ('First War of Indian Independence'), <strong>R.C. Majumdar</strong> ('neither first, nor national, nor war of independence'), <strong>S.N. Sen</strong> ('began as religion, ended as war of independence').",
            "<strong>Consequences (Government of India Act 1858 & Queen's Proclamation):</strong> Ended Company rule -> Crown took over via Secretary of State & Viceroy (<strong>Lord Canning</strong>); abandoned Doctrine of Lapse; Peel Commission reorganized army ('Martial Races' ratio 1:2 in Bengal, 2:5 in Madras/Bombay)."
        ],
        "fullNotes": "Rooted in 100 years of economic ruin, annexation of Awadh (1856, hitting 75,000 sepoys' homes), General Service Enlistment Act (1856), and Religious Disabilities Act (1850), 1857 united Hindu-Muslim soldiers and agrarian peasants across the Indo-Gangetic belt.\n\nWhy It Failed: Limited geographical spread (Madras, Bombay, Punjab, and Princely States stayed loyal or neutral), lack of centralized national strategy/modern weaponry (telegraph & Enfield firepower), and absence of a unified post-victory socio-political vision.",
        "tables": [
            {
                "headers": ["1857 Epicenter", "Indian Leadership", "British Military Suppressor"],
                "rows": [
                    ["Delhi", "Bahadur Shah II & General Bakht Khan", "John Nicholson, Willoughby, Hudson"],
                    ["Kanpur", "Nana Saheb, Tatya Tope & Azimullah Khan", "Sir Colin Campbell & Hugh Wheeler"],
                    ["Lucknow (Awadh)", "Begum Hazrat Mahal & Birjis Qadir", "Henry Lawrence & Sir Colin Campbell"],
                    ["Jhansi & Gwalior", "Rani Lakshmibai & Tatya Tope", "Sir Hugh Rose ('best & bravest military leader')"],
                    ["Jagdishpur (Bihar)", "Kunwar Singh & Amar Singh", "William Taylor & Vincent Eyre"],
                    ["Allahabad & Benares", "Maulvi Liaquat Ali", "Colonel James Neill"]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/up_revolt_of_1857.png", "caption": "The Great Revolt of 1857: Epicenters Across North India & UP", "type": "Visual Sheet"}
        ],
        "examKeywords": ["1857 Revolt", "Mangal Pandey", "Begum Hazrat Mahal", "Rani Lakshmibai", "Kunwar Singh", "GOI Act 1858"]
    },
    {
        "id": "topic_110_mod_reforms",
        "slNo": 110,
        "title": "19th Century Socio-Religious Reform Movements (Revivalist vs Reformist)",
        "era": "modern",
        "category": "Socio-Religious Reforms",
        "sourceBook": "Spectrum (Ch. 8–9) • Bipan Chandra",
        "pointers": [
            "<strong>Raja Rammohan Roy ('Father of Indian Renaissance'):</strong> Founded <em>Atmiya Sabha (1815)</em> & <strong>Brahmo Samaj (1828)</strong>; wrote <em>Tuhfat-ul-Muwahhidin</em> & <em>Precepts of Jesus</em>; banned <strong>Sati (Reg. XVII, 1829)</strong> via Bentinck; split later into Adi Brahmo Samaj (Debendranath Tagore) & Brahmo Samaj of India (Keshab Chandra Sen).",
            "<strong>Young Bengal & Vidyasagar:</strong> Henry Vivian Derozio sparked rationalism; <strong>Ishwar Chandra Vidyasagar</strong> championed <strong>Hindu Widows' Remarriage Act (1856)</strong> & women's schools (Bethune School).",
            "<strong>Arya Samaj (1875, Bombay):</strong> Founded by <strong>Swami Dayananda Saraswati</strong> ('Back to the Vedas'); authored <em>Satyarth Prakash</em>; launched <em>Shuddhi</em> movement; split into DAV (College party - Hansraj) and Gurukul (Mahatma faction - Swami Shraddhanand).",
            "<strong>Vivekananda & Ramakrishna Mission (1897):</strong> <strong>Swami Vivekananda</strong> blended Vedanta with social service ('Daridra Narayana'); delivered historic 1893 <strong>Chicago Parliament of Religions</strong> address.",
            "<strong>Anti-Caste, Parsi, Sikh & Islamic Reforms:</strong> <strong>Jyotiba Phule</strong> (<em>Satyashodhak Samaj 1873, Gulamgiri</em>); <strong>Sri Narayana Guru</strong> (SNDP, 'One Caste, One Religion, One God'); Periyar (Self-Respect); Rahnumai Mazdayasnan Sabha (Naoroji); Singh Sabha & Akali Movement; <strong>Sir Syed Ahmad Khan</strong> (Aligarh Movement) vs. orthodox <strong>Deoband School</strong>."
        ],
        "fullNotes": "Nineteenth-century Indian intellectuals confronted colonial cultural hegemony through two streams: Reformist movements (Brahmo Samaj, Prarthana Samaj, Aligarh) appealing to rationalism and modern education, and Revivalist movements (Arya Samaj, Deoband) invoking pristine scriptural roots to attack medieval superstitions, caste untouchability, and child marriage.\n\nCrucial Legislative Milestones: Abolition of Sati (1829), Widow Remarriage Act (1856), Native Marriage Act (1872), Age of Consent Act (1891—Behramji Malabari & Rukhmabai case raising girls' marriage age 10->12), and Sharda Act (1929—14 girls/18 boys).",
        "tables": [
            {
                "headers": ["Organization / Movement", "Founder & Year/Place", "Core Ideological Focus / Legislation"],
                "rows": [
                    ["Brahmo Samaj", "Raja Rammohan Roy (1828, Calcutta)", "Monotheism, anti-idolatry, Sati abolition (1829), modern education."],
                    ["Prarthana Samaj", "Atmaram Pandurang (1867, Bombay)", "Later led by M.G. Ranade & R.G. Bhandarkar; widow remarriage & female uplift."],
                    ["Satyashodhak Samaj", "Jyotiba Phule (1873, Pune)", "Anti-caste mobilization of Bahujans & Dalits; book Gulamgiri; Sarvajanik Satyadharma."],
                    ["Arya Samaj", "Swami Dayananda Saraswati (1875, Bombay)", "'Back to the Vedas'; rejected untouchability/puranas; Satyarth Prakash; DAV schools."],
                    ["Theosophical Society", "Blavatsky & Olcott (1875 NY -> 1882 Adyar)", "Reinvigorated Hinduism/Buddhism; Annie Besant founded Central Hindu College (Benares)."],
                    ["Aligarh vs. Deoband", "Sir Syed Ahmad Khan (1875) vs. Nanautawi (1866)", "Modern English-Muslim synthesis vs. orthodox anti-British Islamic revivalism."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/socio_religious_reforms.png", "caption": "Socio-Religious Reform Movements: Pioneers, Journals & Social Legislation", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Rammohan Roy", "Brahmo Samaj", "Vidyasagar", "Dayananda Saraswati", "Jyotiba Phule", "Vivekananda"]
    },
    {
        "id": "topic_111_mod_inc_moderates",
        "slNo": 111,
        "title": "Foundation of INC (1885) & Moderates vs. Extremists (1885–1909)",
        "era": "modern",
        "category": "Nationalist Era (1885-1918)",
        "sourceBook": "Spectrum (Ch. 10–12) • Bipan Chandra • Sekhar Bandyopadhyay",
        "pointers": [
            "<strong>Pre-Congress Associations:</strong> Landholders' Society (1838), British Indian Assoc (1851), East India Assoc (1866, Naoroji London), Poona Sarvajanik Sabha (1870, Ranade), <strong>Indian Association (1876, Surendranath Banerjea & Ananda Mohan Bose)</strong>, Bombay Presidency Assoc (1885), Madras Mahajan Sabha (1884).",
            "<strong>INC Foundation (Dec 28, 1885, Bombay):</strong> Initiated by <strong>A.O. Hume</strong>; presided by <strong>W.C. Bonnerjee</strong> (72 delegates); 'Safety Valve' myth (Lajpat Rai) vs. 'Lightning Conductor' reality (Gokhale).",
            "<strong>Moderate Phase (1885–1905):</strong> Dadabhai Naoroji, Pherozeshah Mehta, G.K. Gokhale, Dinshaw Wacha; 3Ps method (Prayers, Petitions, Protests); major achievement—<strong>Economic Drain Critique</strong> & Indian Councils Act 1892.",
            "<strong>Extremist Phase & Surat Split (1905–07):</strong> <strong>Lal-Bal-Pal</strong> (Lala Lajpat Rai, B.G. Tilak, Bipin Chandra Pal) & Aurobindo Ghosh; Tilak's Ganapati/Shivaji festivals & slogan 'Swaraj is my birthright'; <strong>1907 Surat Split</strong> (Rash Behari Ghosh vs. Tilak).",
            "<strong>Partition of Bengal & Swadeshi (1905–08):</strong> Announced by Lord Curzon (Oct 16, 1905); Tagore's <em>Amar Sonar Bangla</em> & Raksha Bandhan; Boycott of foreign goods, Samitis (<em>Swadesh Bandhab</em>), National Council of Education, P.C. Ray's Bengal Chemicals, V.O. Chidambaram Pillai's Swadeshi Steam Navigation."
        ],
        "fullNotes": "Moderates forged the secular economic vocabulary of anti-colonial nationalism—demonstrating how British taxes, tariffs, and military adventures impoverished India—even if their elitist social base lacked mass reach.\n\nMuslim League (1906, Dhaka) & Morley-Minto Reforms (1909): Curzon's partition and Shimla Deputation (Aga Khan) paved the way for separate Muslim electorates under the Indian Councils Act 1909, institutionalizing communal politics even as Bengal was annulled in 1911 (and Delhi made capital).",
        "tables": [
            {
                "headers": ["Analytical Dimension", "Moderates (1885–1905)", "Extremists (1905–1918)"],
                "rows": [
                    ["Social Base", "Zamindars & upper-middle urban professionals (lawyers, doctors).", "Educated urban lower-middle class, youth & students."],
                    ["Ideological Inspiration", "Western Liberalism, British constitutionalism & utilitarianism.", "Indian cultural heritage (Gita, Bankim, Tilak, Vivekananda) & passive resistance."],
                    ["Ultimate Political Goal", "Constitutional reforms, Indianization of ICS & Dominion status.", "Swaraj (self-rule free from foreign imperial control)."],
                    ["Political Methods", "Constitutional 3Ps (Petitions, Speeches, Deputations to London).", "Boycott, Swadeshi, National Education, Strikes & Passive Resistance."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/movements_national.png", "caption": "Indian National Movement: INC Foundation, Swadeshi & Nationalist Currents", "type": "Visual Sheet"}
        ],
        "examKeywords": ["A.O. Hume", "W.C. Bonnerjee", "Dadabhai Naoroji", "Lal-Bal-Pal", "Swadeshi 1905", "Surat Split 1907"]
    },
    {
        "id": "topic_112_mod_rev_ww1",
        "slNo": 112,
        "title": "Revolutionary Nationalism (Phase I), Ghadar & Home Rule (1907–1918)",
        "era": "modern",
        "category": "Nationalist Era (1885-1918)",
        "sourceBook": "Spectrum (Ch. 13–14) • Bipan Chandra",
        "pointers": [
            "<strong>Bengal Secret Societies:</strong> <strong>Anushilan Samiti</strong> (Pramatha Mitra, Barindra Ghosh, Jatindranath Banerjee) & Jugantar journal; Muzaffarpur Bomb Case (1908—Khudiram Bose & Prafulla Chaki); Alipore Conspiracy Case (Aurobindo Ghosh defended by C.R. Das).",
            "<strong>Maharashtra & Delhi Revolutions:</strong> Chapekar Brothers (1897 Rand murder); V.D. Savarkar's <strong>Abhinav Bharat (1904)</strong>; Nasik Conspiracy (Anant Kanhere); <strong>Delhi-Lahore Conspiracy (1912)</strong>—Rashbehari Bose & Sachin Sanyal bombed Lord Hardinge.",
            "<strong>Abroad & Ghadar Movement (1913):</strong> Shyamji Krishna Varma (India House, London), Madan Lal Dhingra, Madam Bhikaji Cama (stitched first tricolor at Stuttgart 1907); <strong>Ghadar Party</strong> (1913, San Francisco—Lala Hardayal, Sohan Singh Bhakna) sparked by <strong>Komagata Maru (1914)</strong>.",
            "<strong>Lucknow Pact (1916) & Home Rule Leagues:</strong> Tilak's League (April 1916, Belgaum—Maharashtra/CP) + Annie Besant's League (Sept 1916, Adyar—rest of India); Lucknow INC session (Ambica Charan Mazumdar) reunited Moderates-Extremists and forged INC–Muslim League Pact."
        ],
        "fullNotes": "When colonial repression crushed open Swadeshi politics after 1907, radical youths turned to individual heroic assassinations and overseas arms smuggling (Berlin Committee / Zimmermann Plan; Raja Mahendra Pratap's Provisional Indian Government at Kabul in 1915).\n\nMontagu's August Declaration (1917): Prompted by the Home Rule agitation and WWI exhaustion, Britain officially declared 'gradual development of self-governing institutions' as its goal.",
        "tables": [],
        "images": [],
        "examKeywords": ["Anushilan Samiti", "Khudiram Bose", "Abhinav Bharat", "Ghadar Party", "Komagata Maru", "Home Rule 1916"]
    },
    {
        "id": "topic_113_mod_gandhi_arrival",
        "slNo": 113,
        "title": "Emergence of Mahatma Gandhi, Satyagraha & Rowlatt (1915–1919)",
        "era": "modern",
        "category": "Gandhian Mass Movements",
        "sourceBook": "Spectrum (Ch. 15) • Bipan Chandra • M.K. Gandhi",
        "pointers": [
            "<strong>South Africa Laboratory (1893–1914):</strong> Natal Indian Congress (1894), <em>Indian Opinion</em> newspaper, Phoenix Farm (1904) & Tolstoy Farm (1910), authored <strong>Hind Swaraj (1909)</strong>.",
            "<strong>Return to India (Jan 9, 1915 — Pravasi Bharatiya Divas):</strong> Advised by political guru <strong>G.K. Gokhale</strong> to tour India silently for one year; spoke at BHU opening (1916).",
            "<strong>Three Early Gandhian Victories (Mnemonic: C-A-K, 1917–18):</strong><br>1. <strong>Champaran (1917, Bihar)</strong>: First Civil Disobedience against oppressive <em>Tinkathia</em> (3/20th) indigo system (Rajkumar Shukla, Rajendra Prasad).<br>2. <strong>Ahmedabad Mill Strike (1918)</strong>: First Hunger Strike winning 35% plague bonus (Anasuya Sarabhai).<br>3. <strong>Kheda (1918, Gujarat)</strong>: First Non-Cooperation suspending revenue during crop failure (Sardar Patel & Indulal Yagnik).",
            "<strong>Rowlatt Act & Jallianwala Bagh (April 13, 1919):</strong> Black Act allowed detention without trial; Gandhi led first all-India Rowlatt Satyagraha; <strong>General Reginald Dyer</strong> massacred peaceful Baisakhi crowd in Amritsar (Hunter Commission whitewashed; Tagore renounced Knighthood)."
        ],
        "fullNotes": "Gandhi's arrival transformed nationalism from an elite constitutional hobby into an unstoppable moral-mass movement grounded in Truth (Satya), Non-violence (Ahimsa), Sarvodaya, Constructive Work (Khadi, anti-untouchability, Hindu-Muslim unity), and fearless mass civil resistance.\n\nGovernment of India Act 1919 (Montagu-Chelmsford Reforms): Introduced Dyarchy (Transferred vs. Reserved subjects) in Provinces and Bicameral Legislature at the Centre, yet disappointed Indians seeking real self-rule.",
        "tables": [],
        "images": [
            {"path": "assets/images/mahatma_gandhi.png", "caption": "Mahatma Gandhi: South Africa Satyagraha to Pan-Indian Mass Leadership", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Champaran 1917", "Tinkathia", "Kheda 1918", "Ahmedabad Mill", "Rowlatt Act", "Jallianwala Bagh"]
    },
    {
        "id": "topic_114_mod_ncm_khilafat",
        "slNo": 114,
        "title": "Khilafat & Non-Cooperation Movement (1919–1922)",
        "era": "modern",
        "category": "Gandhian Mass Movements",
        "sourceBook": "Spectrum (Ch. 16) • Bipan Chandra",
        "pointers": [
            "<strong>Khilafat Issue:</strong> Post-WWI Treaty of Sevres dismembered Ottoman Empire; Ali Brothers (Shaukat & Muhammad Ali) formed Khilafat Committee; Gandhi saw a golden opportunity to forge historic Hindu–Muslim unity.",
            "<strong>Launch & Nagpur Session (Dec 1920):</strong> Approved NCM (Special Calcutta Sept 1920 -> ratified at Nagpur Dec 1920); shifted INC goal from constitutional self-govt to <strong>'Swaraj through peaceful and legitimate means'</strong>; set up 15-member CWC & linguistic PCCs.",
            "<strong>Program & Mass Surge:</strong> Boycott of schools, courts (C.R. Das, Motilal Nehru, Rajendra Prasad quit legal practice), foreign cloth bonfires, Charkha-Khadi, Tilak Swaraj Fund (raised ₹1 crore), and national colleges (Jamia Millia, Kashi & Gujarat Vidyapiths).",
            "<strong>Regional Offshoots:</strong> Eka Movement (Madari Pasi), Awadh Kisan Sabha (Baba Ramchandra), Moplah Revolt (Malabar), Akali Gurdwara Reform (1921–25).",
            "<strong>Sudden Withdrawal (Chauri Chaura, Feb 5, 1922):</strong> Mob burned 22 policemen at Gorakhpur; Gandhi passed <strong>Bardoli Resolution</strong> calling off NCM; arrested for 6 years."
        ],
        "fullNotes": "NCM marked the first truly pan-Indian anti-colonial mass upheaval integrating peasants, workers, students, women, and Muslims across urban and rural India—shattering British administrative prestige despite failing to deliver 'Swaraj in one year'.",
        "tables": [],
        "images": [],
        "examKeywords": ["Khilafat", "Nagpur Session 1920", "Tilak Swaraj Fund", "Chauri Chaura", "Bardoli Resolution"]
    },
    {
        "id": "topic_115_mod_swarajists_hsra_simon",
        "slNo": 115,
        "title": "Swarajists, HSRA Revolutionaries, Simon Commission & Nehru Report (1922–1929)",
        "era": "modern",
        "category": "Nationalist Era (1922-1934)",
        "sourceBook": "Spectrum (Ch. 17–18) • Bipan Chandra",
        "pointers": [
            "<strong>Pro-Changers (Swarajists) vs. No-Changers:</strong> C.R. Das & Motilal Nehru founded <strong>Congress-Khilafat Swarajya Party (1923)</strong> to obstruct legislatures from within (Vithalbhai Patel elected Assembly Speaker 1925); No-Changers (Patel, Rajendra Prasad, Rajagopalachari) focused on Gandhi's Ashram Constructive Work.",
            "<strong>Revolutionary Phase II (Socialist Turn):</strong> Sachindra Sanyal founded <strong>HRA (1924, Kanpur)</strong> -> <strong>Kakori Train Action (1925)</strong> (Ram Prasad Bismil, Ashfaqullah Khan); re-christened <strong>HSRA (1928, Feroz Shah Kotla)</strong> by Bhagat Singh & Chandrashekhar Azad -> Saunders murder, 1929 Central Assembly Bomb ('Inquilab Zindabad'); <strong>Surya Sen (Masterda)</strong> led <strong>Chittagong Armoury Raid (1930)</strong> with Pritilata Waddedar & Kalpana Dutta.",
            "<strong>All-White Simon Commission (1927–28):</strong> Boycotted across India ('Simon Go Back'); Lala Lajpat Rai succumbed to police lathi blows in Lahore.",
            "<strong>Nehru Report (1928) vs. Jinnah's 14 Points:</strong> Motilal Nehru chaired first Indian-drafted Constitution advocating <strong>Dominion Status</strong>, joint electorates & fundamental rights; Subhas Bose & Jawaharlal Nehru formed Independence for India League demanding full independence.",
            "<strong>Lahore INC Session (Dec 1929):</strong> Presided by Jawaharlal Nehru; declared <strong>Purna Swaraj</strong> (Complete Independence), unfurled tricolor on Ravi bank, and fixed <strong>January 26, 1930</strong> as Independence Day."
        ],
        "fullNotes": "The 1920s transformed Indian nationalism ideologically—introducing Marxist trade unions (AITUC 1920, Meerut Conspiracy 1929), militant student/youth leagues (Naujawan Bharat Sabha), and Bhagat Singh's rationalist socialism ('Philosophy of the Bomb') alongside Gandhi's village reconstruction.",
        "tables": [],
        "images": [
            {"path": "assets/images/freedom_struggle.png", "caption": "Freedom Struggle: HSRA, Swarajists, Simon Boycott & Purna Swaraj", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Swarajists", "HSRA", "Kakori 1925", "Chittagong Raid", "Simon Commission", "Nehru Report", "Purna Swaraj"]
    },
    {
        "id": "topic_116_mod_cdm_rtc",
        "slNo": 116,
        "title": "Civil Disobedience Movement, Dandi March, RTCs & Poona Pact (1930–1934)",
        "era": "modern",
        "category": "Nationalist Era (1922-1934)",
        "sourceBook": "Spectrum (Ch. 19) • Bipan Chandra",
        "pointers": [
            "<strong>Dandi Salt March (March 12 – April 6, 1930):</strong> Gandhi + 78 Sabarmati followers marched 240 miles to Dandi breaking Salt Law; Regional Salt Satyagrahas—C. Rajagopalachari (Vedaranyam, TN), K. Kelappan (Payyanur, Kerala), Sarojini Naidu (Dharasana salt raid), <strong>Khan Abdul Ghaffar Khan</strong> (Khudai Khidmatgars / Red Shirts, NWFP), <strong>Rani Gaidinliu</strong> (Naga Heraka revolt).",
            "<strong>Gandhi-Irwin Pact (Delhi Pact, March 1931):</strong> Released political prisoners (non-violent), allowed coastal salt making, suspended CDM; INC attended <strong>2nd RTC</strong>; Karachi Session (1931, Sardar Patel) ratified Pact & passed historic <strong>Fundamental Rights & National Economic Programme</strong>.",
            "<strong>Three Round Table Conferences (London, 1930–32):</strong> 1st (INC absent); 2nd (Gandhi sole INC rep + Sarojini Naidu); 3rd (INC absent, Dr. Ambedkar attended all three).",
            "<strong>Communal Award & Poona Pact (Sept 1932):</strong> Ramsay MacDonald granted separate electorates to Depressed Classes; Gandhi fasted unto death in Yerwada Jail; <strong>Poona Pact</strong> between Ambedkar & Gandhi abandoned separate electorates in favor of 148 reserved joint-electorate seats."
        ],
        "fullNotes": "Unlike NCM (which relied on non-cooperation), Civil Disobedience explicitly violated unjust colonial laws—triggering non-payment of Chowkidari taxes in Bihar, forest satyagrahas in Central Provinces, Cunningham Circular agitation in Assam, and massive participation by women and business leaders (G.D. Birla, FICCI).",
        "tables": [
            {
                "headers": ["Conference / Pact", "Date", "Main Participants & Historic Outcome"],
                "rows": [
                    ["1st Round Table Conference", "Nov 1930 – Jan 1931", "Muslim League, Princes, Ambedkar, Liberals (INC boycotted); proposed All-India Federation."],
                    ["Gandhi-Irwin Pact", "March 5, 1931", "Gandhi & Viceroy Irwin; suspended CDM, legalized peaceful picketing & salt use; Bhagat Singh NOT saved."],
                    ["2nd Round Table Conference", "Sept – Dec 1931", "Gandhi (sole INC rep); deadlocked over minority separate electorates -> CDM Phase II resumed."],
                    ["Poona Pact", "Sept 24, 1932", "Dr. B.R. Ambedkar & Madan Mohan Malaviya (for Gandhi); reserved 148 provincial & 18% central seats for Depressed Classes."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Dandi March", "Khudai Khidmatgars", "Dharasana", "Gandhi-Irwin Pact", "Karachi 1931", "Poona Pact"]
    },
    {
        "id": "topic_117_mod_goi1935_ministries",
        "slNo": 117,
        "title": "GOI Act 1935, Provincial Congress Ministries & Socialist Surge (1935–1939)",
        "era": "modern",
        "category": "Constitutional & Nationalist Politics",
        "sourceBook": "Spectrum (Ch. 20–21) • Bipan Chandra",
        "pointers": [
            "<strong>Government of India Act 1935:</strong> Abolished Provincial Dyarchy -> introduced <strong>Provincial Autonomy</strong>; proposed All-India Federation (never materialized as Princes stayed out); created Federal Court (1937), RBI (1935), and 3 Legislative Lists (Federal, Provincial, Concurrent); retained Dyarchy at the Centre.",
            "<strong>28-Month Congress Rule in Provinces (1937–39):</strong> Swept 1937 elections (won 8/11 provinces—Madras, Bombay, UP, Bihar, Orissa, CP, NWFP, Assam); expanded civil liberties, released Kakori/political prisoners, passed tenancy debt relief & labor laws; resigned in Oct 1939 protesting India's unconsulted entry into WWII.",
            "<strong>Congress Socialist Party & Ideological Rift:</strong> CSP founded 1934 (J.P. Narayan, Acharya Narendra Dev); <strong>All India Kisan Sabha (1936, Lucknow)</strong> founded by Swami Sahajanand Saraswati; <strong>Subhas Chandra Bose</strong> elected INC President at Haripura (1938, set up National Planning Committee under Nehru) & Tripuri (1939, defeated Pattabhi Sitaramayya -> resigned to found <strong>Forward Bloc</strong>)."
        ],
        "fullNotes": "Although Nehru called the 1935 Act 'a car with all brakes and no engine', 28 months of Congress provincial governance proved Indians' administrative capability, trained future cabinet ministers, and demonstrated that the Congress was no longer an agitation party alone but the inevitable successor state.",
        "tables": [],
        "images": [],
        "examKeywords": ["GOI Act 1935", "Provincial Autonomy", "Congress Ministries", "All India Kisan Sabha", "Tripuri Crisis", "Forward Bloc"]
    },
    {
        "id": "topic_118_mod_ww2_quit_india_ina",
        "slNo": 118,
        "title": "WWII Crisis, August Offer, Cripps, Quit India (1942) & Bose's INA",
        "era": "modern",
        "category": "Freedom Climax (1939-1947)",
        "sourceBook": "Spectrum (Ch. 22–23) • Bipan Chandra",
        "pointers": [
            "<strong>WWII Deadlock Proposals:</strong> <strong>August Offer (1940, Linlithgow)</strong> first acknowledged Indians' right to frame Constitution + Dominion status; <strong>Individual Satyagraha (1940)</strong> launched by <strong>Vinoba Bhave (1st)</strong>, Nehru (2nd); <strong>Cripps Mission (1942)</strong> offered post-war Constituent Assembly + right of provinces to opt out (called 'a post-dated cheque' by Gandhi).",
            "<strong>Quit India Movement (Aug 8, 1942, Gowalia Tank Bombay):</strong> Mantra '<strong>Do or Die</strong>'; top leadership arrested (Op Zero Hour); <strong>Underground Resistance</strong> led by Jayaprakash Narayan, Ram Manohar Lohia, Aruna Asaf Ali & <strong>Usha Mehta</strong> (Secret Congress Radio).",
            "<strong>Parallel Governments (Prati Sarkar):</strong> Established in <strong>Ballia</strong> (Chittu Pandey, Aug 1942), <strong>Tamluk</strong> (<em>Jatiya Sarkar</em>, Matangini Hazra), and <strong>Satara</strong> (Nana Patil & Y.B. Chavan—longest running).",
            "<strong>Subhas Chandra Bose & INA:</strong> Escaped house arrest (1941) -> Berlin (Free India Legion) -> Singapore (1943, took charge of <strong>Azad Hind Fauj</strong> raised earlier by <strong>Mohan Singh</strong> & Rashbehari Bose); formed Provisional Government of Free India; brigades named Gandhi, Nehru, Azad & <strong>Rani Jhansi Regiment</strong> (Capt. Lakshmi Sahgal); coined 'Delhi Chalo' & 'Jai Hind'."
        ],
        "fullNotes": "The August 1942 Quit India upsurge shattered Britain's moral claim to rule forever—over 90,000 arrests failed to extinguish rural strikes and parallel governments. Simultaneously, Subhas Chandra Bose's INA marched up to Imphal and Kohima in 1944, leaving an irreversible patriotic imprint across Britain's own Indian armed forces.",
        "tables": [
            {
                "headers": ["WWII Constitutional / Struggle Milestone", "Year & Architect", "Key Provision / Historical Impact"],
                "rows": [
                    ["Lahore Resolution (Pakistan Demand)", "March 1940 • Muslim League", "Demanded autonomous 'Independent States' in Muslim-majority NW and Eastern zones."],
                    ["August Offer & Individual Satyagraha", "1940 • Linlithgow / Vinoba Bhave", "First admission of Indian Constitution framing; 'Delhi Chalo' anti-war satyagraha."],
                    ["Cripps Mission", "March 1942 • Stafford Cripps", "Offered single Indian Union with Dominion Status + provincial opt-out; rejected by both INC & League."],
                    ["Quit India Movement", "August 1942 • Mahatma Gandhi", "Unplanned spontaneous mass uprising, underground networks & Ballia/Tamluk/Satara govts."],
                    ["Rajagopalachari Formula & Desai-Liaqat", "1944–45", "First INC attempt to negotiate post-war plebiscite; rejected by Jinnah for 'moth-eaten Pakistan'."]
                ]
            }
        ],
        "images": [
            {"path": "assets/images/up_freedom_struggle.png", "caption": "Freedom Struggle Climax: 1942 Ballia Parallel Govt, INA & Final Upsurge", "type": "Visual Sheet"}
        ],
        "examKeywords": ["August Offer", "Cripps Mission", "Quit India 1942", "Usha Mehta", "Ballia", "Azad Hind Fauj", "Subhas Bose"]
    },
    {
        "id": "topic_119_mod_partition_independence",
        "slNo": 119,
        "title": "Post-War Upsurge, INA Trials, Cabinet Mission & Independence (1945–1947)",
        "era": "modern",
        "category": "Freedom Climax (1939-1947)",
        "sourceBook": "Spectrum (Ch. 24–25) • Bipan Chandra • Sekhar Bandyopadhyay",
        "pointers": [
            "<strong>Three Post-War Upsurges (1945–46):</strong> 1. <strong>INA Red Fort Trials</strong> (Shah Nawaz Khan, Prem Sahgal, Gurbaksh Dhillon defended by Bhulabhai Desai, Tej Bahadur Sapru & Nehru); 2. <strong>RIN (Royal Indian Navy) Mutiny (Feb 1946)</strong> on HMIS Talwar in Bombay; 3. Strikes across RIAF & Police.",
            "<strong>Cabinet Mission Plan (1946):</strong> Pethick-Lawrence, Stafford Cripps & A.V. Alexander; rejected Pakistan; proposed 3-tier Grouping of Provinces (Section A Hindu majority, B NW Muslim, C Bengal-Assam), weak Centre (Defence, Foreign Affairs, Communications), Interim Govt & Constituent Assembly.",
            "<strong>Direct Action & Interim Govt:</strong> Jinnah launched 'Direct Action Day' (Aug 16, 1946 -> Calcutta killings); Nehru headed Interim Govt (Sept 2, 1946); Clement Attlee declared Feb 20, 1947 withdrawal deadline by June 1948.",
            "<strong>Mountbatten Plan (June 3, 1947) & Independence Act:</strong> Partition of Punjab & Bengal via <strong>Radcliffe Boundary Commission</strong>; two sovereign Dominions (India Aug 15, Pakistan Aug 14, 1947); Princely paramountcy lapsed."
        ],
        "fullNotes": "British intelligence reports in early 1946 concluded that the loyalty of the Indian Army and Navy—which had guaranteed empire for two centuries—could no longer be relied upon after the INA Trials and RIN Mutiny. Accelerating economic exhaustion after WWII forced Attlee's Labour government into rapid transfer of power via the Mountbatten Plan.",
        "tables": [],
        "images": [
            {"path": "assets/images/indipendence_of_india.png", "caption": "Transfer of Power, Cabinet Mission & Independence of India (1947)", "type": "Visual Sheet"}
        ],
        "examKeywords": ["INA Trials", "RIN Mutiny 1946", "Cabinet Mission", "Direct Action Day", "Mountbatten Plan", "Radcliffe Line"]
    },
    {
        "id": "topic_120_mod_constitutional_acts",
        "slNo": 120,
        "title": "Evolution of British Constitutional Acts (1773–1947)",
        "era": "modern",
        "category": "Administration & Constitutional",
        "sourceBook": "Spectrum (Ch. 26) • B.L. Grover • M. Laxmikanth",
        "pointers": [
            "<strong>Regulating Act 1773:</strong> First parliamentary step; Governor of Bengal -> <strong>Governor-General of Bengal (Warren Hastings)</strong>; Supreme Court at Calcutta (1774, Elijah Impey).",
            "<strong>Pitt's India Act 1784:</strong> Separated Commercial (Court of Directors) & Political functions (<strong>Board of Control</strong>); first called territories 'British possessions in India'.",
            "<strong>Charter Acts (1813, 1833, 1853):</strong> 1813 ended trade monopoly (except tea & China) + ₹1 lakh education grant; <strong>1833</strong> made Bentinck <strong>Governor-General of India</strong> & added Law Member (Macaulay); <strong>1853</strong> separated Legislative/Executive functions & launched open ICS exams (Macaulay Committee 1854).",
            "<strong>Crown Acts (1858, 1861, 1892, 1909, 1919, 1935):</strong> 1858 abolished EIC -> Secretary of State + Viceroy (Canning); 1861 introduced Portfolio system & Ordinances; 1892 allowed budget discussion; <strong>1909 (Morley-Minto)</strong> introduced Separate Electorates; <strong>1919 (Montford)</strong> introduced Provincial Dyarchy & Bicameralism; <strong>1935</strong> brought Provincial Autonomy & Three Lists."
        ],
        "fullNotes": "Roughly 60% of the structural administrative architecture of the Constitution of India (Emergency powers, Governor office, Three Legislative Lists, Federal Court, Public Service Commissions) evolved directly out of the Government of India Act 1935 modified by democratic Fundamental Rights and Universal Adult Franchise.",
        "tables": [
            {
                "headers": ["Act & Year", "Key Executive / Legislative Change", "Landmark Legacy Feature"],
                "rows": [
                    ["Regulating Act 1773", "GG of Bengal (Warren Hastings) + 4 Councillors", "Supreme Court at Calcutta (1774); banned private trade."],
                    ["Charter Act 1833", "GG of India (William Bentinck) + Law Member", "Total end of EIC commercial activities; centralized Indian legislation."],
                    ["GOI Act 1858", "Secretary of State + Viceroy (Lord Canning)", "Ended Dual Control & EIC; Queen's Proclamation governance."],
                    ["Indian Councils Act 1861", "Indians nominated (Raja of Benares, Patiala, Dinkar Rao)", "Portfolio system (Canning) & 6-month Viceroy Ordinances."],
                    ["Indian Councils Act 1909", "Satyendra Prasad Sinha (first Indian on Exec Council)", "Legalized Separate Electorates for Muslims ('Father of Communal Electorate' Minto)."],
                    ["GOI Act 1919", "Bicameral Centre + Public Service Commission (1926)", "Provincial Dyarchy (Transferred vs. Reserved subjects); extended separate electorates."],
                    ["GOI Act 1935", "Provincial Autonomy + Federal Court (1937) + RBI", "Abolished Provincial Dyarchy; introduced 3 Lists; basis of Indian Constitution."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Regulating Act 1773", "Charter Act 1833", "GOI Act 1858", "Portfolio System", "Morley-Minto 1909", "Montford 1919"]
    },
    # Expanding remaining Modern modules cleanly (121..128)
    {
        "id": "topic_121_mod_press",
        "slNo": 121,
        "title": "Development of Indian Press, Nationalist Journals & Censorship Acts",
        "era": "modern",
        "category": "Press & Education",
        "sourceBook": "Spectrum (Ch. 29) • Bipan Chandra",
        "pointers": [
            "<strong>Pioneer Milestones:</strong> <strong>James Augustus Hickey</strong> launched India's first newspaper <em>Bengal Gazette</em> (1780, Calcutta); Rammohan Roy edited <em>Sambad Kaumudi</em> (Bengali) & <em>Mirat-ul-Akhbar</em> (Persian); Harish Chandra Mukherjee's <em>Hindu Patriot</em>.",
            "<strong>Censorship & Liberation Laws:</strong> Censorship Act 1799 (Wellesley); Licensing Regs 1823 (John Adams); <strong>Charles Metcalfe ('Liberator of Indian Press', 1835)</strong> repealed Adams Regs; <strong>Vernacular Press Act 1878 ('Gagging Act', Lord Lytton)</strong> targeted <em>Amrita Bazar Patrika</em> (turned English overnight) -> repealed by <strong>Lord Ripon (1882)</strong>.",
            "<strong>Iconic Nationalist Journals:</strong> Tilak's <em>Kesari</em> (Marathi) & <em>Mahratta</em> (English); Gandhi's <em>Indian Opinion</em>, <em>Young India</em>, <em>Navajivan</em>, <em>Harijan</em>; Maulana Azad's <em>Al-Hilal</em>; Annie Besant's <em>New India</em> & <em>Commonweal</em>; Ambedkar's <em>Mooknayak</em> & <em>Bahishkrit Bharat</em>; Subhas Bose/Deshbandhu's <em>Forward</em>."
        ],
        "fullNotes": "During the 19th and early 20th centuries, nationalist newspapers served not as commercial businesses but as unpaid ideological organs uniting dispersed provinces into a single public opinion ('Congress in its early years worked primarily through the Press').",
        "tables": [],
        "images": [],
        "examKeywords": ["Bengal Gazette", "Metcalfe", "Vernacular Press Act 1878", "Amrita Bazar Patrika", "Kesari", "Al-Hilal"]
    },
    {
        "id": "topic_122_mod_education",
        "slNo": 122,
        "title": "Evolution of Modern Education: Macaulay, Wood's Despatch to Wardha",
        "era": "modern",
        "category": "Press & Education",
        "sourceBook": "Spectrum (Ch. 30) • B.L. Grover",
        "pointers": [
            "<strong>Orientalist Beginnings:</strong> Warren Hastings founded <em>Calcutta Madrasa (1781)</em>; Jonathan Duncan founded <em>Sanskrit College Banaras (1791)</em>; Wellesley set up <em>Fort William College (1800)</em>.",
            "<strong>Anglicist vs. Orientalist Debate:</strong> <strong>Macaulay's Minute (1835)</strong> championed English education & 'Downward Filtration Theory' ('Indian in blood and colour, English in taste').",
            "<strong>Wood's Despatch (1854) — 'Magna Carta of Indian Education':</strong> Recommended graded hierarchy (vernacular primary -> Anglo-vernacular high school -> English universities at Calcutta, Bombay & Madras in 1857), female education & teacher training.",
            "<strong>Key 20th-Century Commissions:</strong> Hunter Commission (1882, primary/secondary); Indian Universities Act (1904, Curzon tightened official control); Sadler Commission (1917, 10+2+3 pattern); Hartog Committee (1929); <strong>Wardha Scheme / Nai Talim (1937, Zakir Husain Committee)</strong> emphasizing Gandhi's craft-centered basic learning; Sergeant Plan (1944)."
        ],
        "fullNotes": "British educational policy focused deliberately on producing low-cost clerical administrators rather than scientific/technical emancipation, causing mass illiteracy (92% illiterate in 1921). Yet Western rationalist thought and English proficiency inadvertently enabled nationalists to unite regionally and master global democratic ideals.",
        "tables": [],
        "images": [],
        "examKeywords": ["Macaulay Minute", "Downward Filtration", "Wood Despatch 1854", "Hunter Commission", "Sadler 1917", "Wardha Scheme"]
    },
    {
        "id": "topic_123_mod_peasant_labour",
        "slNo": 123,
        "title": "Peasant & Working-Class Movements (1857–1947)",
        "era": "modern",
        "category": "Subaltern & Class Struggles",
        "sourceBook": "Spectrum (Ch. 31–32) • Sekhar Bandyopadhyay • Bipan Chandra",
        "pointers": [
            "<strong>19th-Century Peasant Struggles:</strong> <strong>Indigo Revolt (1859–60, Bengal)</strong> led by Digambar & Bishnu Biswas (Dinabandhu Mitra's play <em>Nil Darpan</em>); <strong>Pabna Agrarian Leagues (1873–85)</strong> -> Bengal Tenancy Act 1885; <strong>Deccan Riots (1875)</strong> targeting Marwari moneylenders' debt bonds -> Deccan Agriculturists Relief Act 1879.",
            "<strong>Tribal Uprisings (Post-1857):</strong> <strong>Rampa Rebellion (1922–24, Andhra)</strong> led by <strong>Alluri Sitarama Raju</strong> against Madras Forest Act; <strong>Munda Ulgulan (1899–1900, Ranchi)</strong> led by <strong>Birsa Munda</strong> ('Dharti Aba') against Chotanagpur Khuntkatti destruction -> CNT Act 1908.",
            "<strong>20th-Century Kisan Mobilization:</strong> UP Kisan Sabha (1918), Awadh Kisan Sabha (1920, Baba Ramchandra), Bardoli Satyagraha (1928—Patel became 'Sardar'), <strong>All India Kisan Sabha (1936)</strong>, <strong>Tebhaga Movement (1946, Bengal—1/3 sharecropper rent demand)</strong> & <strong>Telangana Armed Struggle (1946–51)</strong>.",
            "<strong>Trade Union & Labour History:</strong> N.M. Lokhande's <em>Bombay Mill Hands Assoc (1890)</em>; B.P. Wadia's Madras Labour Union (1918); <strong>AITUC founded (1920)</strong> with Lala Lajpat Rai as 1st President & N.M. Joshi; Factory Acts of 1881 (children) & 1891 (women); Meerut Conspiracy Case (1929)."
        ],
        "fullNotes": "Post-1857 peasant movements displayed rising legal sophistication (using colonial courts and rent strikes in Pabna) before fusing organically with Gandhian civil disobedience in the 1920s–30s and radical Left Kisan Sabhas in the 1940s.",
        "tables": [],
        "images": [],
        "examKeywords": ["Indigo Revolt", "Nil Darpan", "Pabna Leagues", "Birsa Munda", "Bardoli 1928", "AITUC", "Tebhaga"]
    },
    {
        "id": "topic_124_mod_governors_viceroys",
        "slNo": 124,
        "title": "Master Chronology of Governors-General & Viceroys (1773–1948)",
        "era": "modern",
        "category": "Administration & Constitutional",
        "sourceBook": "Spectrum (Appendices) • B.L. Grover",
        "pointers": [
            "<strong>Governors-General of Bengal:</strong> <strong>Warren Hastings (1773–85)</strong> (ended Dual Govt, Asiatic Society); <strong>Cornwallis (1786–93)</strong> (Permanent Settlement, Cornwallis Code/Civil Service father); <strong>Wellesley (1798–1805)</strong> (Subsidiary Alliance); <strong>William Bentinck (1828–35)</strong> (Sati ban, Thuggee suppression, 1st GG of India 1833).",
            "<strong>GGs of India (1833–58):</strong> <strong>Metcalfe</strong> (Press Liberator); <strong>Dalhousie (1848–56)</strong> (Doctrine of Lapse, Railways 1853, Telegraph, Wood's Despatch, Widow Remarriage draft).",
            "<strong>Early Viceroys (1858–1905):</strong> <strong>Canning (1856–62)</strong> (1858 Act, IPC/CrPC, Portfolio); <strong>Mayo (1869–72)</strong> (1st Census 1872, Fiscal Decentralization); <strong>Lytton (1876–80)</strong> (Delhi Durbar, Vernacular Press & Arms Acts); <strong>Ripon (1880–84)</strong> (Local Self-Govt father 1882, Ilbert Bill crisis, Factory Act 1881); <strong>Curzon (1899–1905)</strong> (Ancient Monuments Preservation Act, Bengal Partition).",
            "<strong>20th-Century Viceroys (1905–48):</strong> Hardinge II (Capital to Delhi 1911); Chelmsford (Montford, Rowlatt, Jallianwala); Irwin (Simon, Dandi, Delhi Pact); Willingdon (RTCs, Poona Pact, GOI 1935); Linlithgow (August Offer, Quit India); Wavell (Shimla Conf, Cabinet Mission); <strong>Mountbatten</strong> (Partition) -> <strong>C. Rajagopalachari</strong> (First & only Indian GG of independent India)."
        ],
        "fullNotes": "Memorizing key policies tied to exact Viceroys/Governors-General is crucial for UPSC chronological ordering and matching MCQs. Special distinction: Lord Ripon vs. Lord Lytton contrast; Cornwallis judicial/police reforms vs. Dalhousie infrastructural modernization.",
        "tables": [
            {
                "headers": ["Governor-General / Viceroy", "Tenure", "Signature Policy / Landmark Event"],
                "rows": [
                    ["Warren Hastings", "1773–1785", "Regulating Act 1773, Supreme Court, Asiatic Society (1784), Rohilla War."],
                    ["Lord Cornwallis", "1786–1793", "Permanent Settlement (1793), Separation of Revenue & Justice, ICS Father."],
                    ["Lord William Bentinck", "1828–1835", "Abolition of Sati (1829), Thuggee suppression, Macaulay Minute (1835)."],
                    ["Lord Dalhousie", "1848–1856", "Doctrine of Lapse, Railways (1853), Telegraph, PWD, Widow Remarriage Act."],
                    ["Lord Ripon", "1880–1884", "Repeal of VPA, Local Self-Government (1882), Hunter Commission, Ilbert Bill."],
                    ["Lord Curzon", "1899–1905", "Universities Act 1904, Ancient Monuments Act, Partition of Bengal (1905)."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Cornwallis", "Bentinck", "Dalhousie", "Ripon", "Lytton", "Curzon", "Mountbatten"]
    },
    {
        "id": "topic_125_mod_inc_sessions",
        "slNo": 125,
        "title": "High-Yield Historic INC Sessions, Presidents & Landmarks (1885–1947)",
        "era": "modern",
        "category": "Nationalist Era (1885-1918)",
        "sourceBook": "Spectrum (Appendices) • Bipan Chandra",
        "pointers": [
            "<strong>1885 (Bombay) & 1886 (Calcutta):</strong> W.C. Bonnerjee (1st) & Dadabhai Naoroji (2nd); <strong>1887 (Madras)</strong>—Badruddin Tyabji (1st Muslim Pres); <strong>1888 (Allahabad)</strong>—George Yule (1st English Pres).",
            "<strong>1896 (Calcutta) & 1911 (Calcutta):</strong> 1896 (Rahimatullah Sayani—<em>Vande Mataram</em> first sung); 1911 (Bishan Narayan Dar—<em>Jana Gana Mana</em> first sung).",
            "<strong>1905–1907 Turning Trio:</strong> 1905 Banaras (Gokhale—Swadeshi); 1906 Calcutta (Naoroji—word <em>Swaraj</em> first used); 1907 Surat (Rash Behari Ghosh—Moderate-Extremist Split).",
            "<strong>Women & Gandhian Landmarks:</strong> 1917 Calcutta (<strong>Annie Besant</strong>—1st Woman Pres); 1924 Belgaum (<strong>Mahatma Gandhi</strong>—only time Pres); 1925 Kanpur (<strong>Sarojini Naidu</strong>—1st Indian Woman Pres).",
            "<strong>Rural & Radical Landmarks:</strong> 1929 Lahore (J.L. Nehru—Purna Swaraj); 1931 Karachi (Vallabhbhai Patel—Fundamental Rights); <strong>1937 Faizpur</strong> (J.L. Nehru—1st Rural Village Session); 1938 Haripura & 1939 Tripuri (Subhas Bose); 1940 Ramgarh (Maulana Azad—longest consecutive wartime tenure)."
        ],
        "fullNotes": "UPSC consistently tests exact pairs matching Congress Session Years, Venues, Presidents, and Landmark Resolutions (such as Fundamental Rights at Karachi 1931 vs. Purna Swaraj at Lahore 1929 vs. First Rural Session at Faizpur 1937).",
        "tables": [],
        "images": [],
        "examKeywords": ["Badruddin Tyabji", "Annie Besant 1917", "Belgaum 1924", "Sarojini Naidu 1925", "Faizpur 1937"]
    },
    {
        "id": "topic_126_mod_dalit_caste",
        "slNo": 126,
        "title": "Dalit Awakening, Temple Entry & Dr. B.R. Ambedkar's Mission",
        "era": "modern",
        "category": "Socio-Religious Reforms",
        "sourceBook": "Spectrum • Sekhar Bandyopadhyay • Bipan Chandra",
        "pointers": [
            "<strong>Early Anti-Caste Pioneers:</strong> Jyotiba Phule (<em>Satyashodhak Samaj 1873</em>); Gopal Baba Walangkar (<em>Vital Vidhvansak</em>); Savitribai Phule (first women's school 1848); Shahu Maharaj of Kolhapur (50% non-Brahmin reservations 1902).",
            "<strong>Southern Satyagrahas:</strong> <strong>Vaikom Satyagraha (1924–25, Kerala)</strong> for temple-road entry (T.K. Madhavan, K. Kelappan, Periyar); <strong>Guruvayur Satyagraha (1931)</strong>; <strong>Self-Respect Movement (1925)</strong> founded by E.V. Ramasamy 'Periyar' (journal <em>Kudi Arasu</em>).",
            "<strong>Dr. B.R. Ambedkar's Institutions:</strong> Attended all 3 RTCs; founded <strong>Bahishkrit Hitakarini Sabha (1924)</strong> ('Educate, Agitate, Organize'); led <strong>Mahad Chavdar Tank Satyagraha (1927)</strong> & burned Manusmriti; founded <strong>Independent Labour Party (1936)</strong> & <strong>Scheduled Castes Federation (1942)</strong>; drafted Indian Constitution; authored <em>Annihilation of Caste</em>.",
            "<strong>Gandhi vs. Ambedkar Approach:</strong> Gandhi launched <em>All India Anti-Untouchability League / Harijan Sevak Sangh (1932)</em> seeking internal moral reform of Hinduism; Ambedkar fought for structural political safeguards and civic/constitutional emancipation, later embracing Navayana Buddhism (1956)."
        ],
        "fullNotes": "Twentieth-century anti-caste assertions transformed Dalits from passive recipients of upper-caste philanthropy into organized political actors demanding universal citizenship rights, temple access, education, and reserved political representation.",
        "tables": [],
        "images": [],
        "examKeywords": ["Ambedkar", "Mahad Satyagraha", "Vaikom", "Periyar", "Harijan Sevak Sangh", "Scheduled Castes Federation"]
    },
    {
        "id": "topic_127_mod_post_independence",
        "slNo": 127,
        "title": "Post-Independence Consolidation: Princely Integration & States Reorganization (1947–64)",
        "era": "modern",
        "category": "Post-Independence Consolidation",
        "sourceBook": "Spectrum (Ch. 33–38) • Ramachandra Guha • Bipan Chandra",
        "pointers": [
            "<strong>Integration of 565 Princely States:</strong> Led by <strong>Sardar Vallabhbhai Patel & V.P. Menon</strong> via Instrument of Accession; three holdouts resolved—<strong>Junagadh</strong> (Plebiscite, Feb 1948), <strong>Hyderabad</strong> (<strong>Operation Polo</strong>, Sept 1948), and <strong>Jammu & Kashmir</strong> (Accession Oct 26, 1947 after tribal invasion).",
            "<strong>Linguistic States Commissions:</strong> Dhar Commission (1948) & JVP Committee (1949) opposed purely linguistic basis; <strong>Potti Sriramulu's 56-day fast</strong> sparked creation of <strong>Andhra State (1953)</strong>; <strong>Fazl Ali Commission (1953)</strong> -> <strong>States Reorganization Act 1956</strong> creating 14 States & 6 UTs.",
            "<strong>Constitution & General Elections:</strong> Adopted Nov 26, 1949 -> enforced Jan 26, 1950; First General Election (1951–52, Sukumar Sen as 1st CEC) inaugurated universal adult franchise; First Amendment (1951) added 9th Schedule protecting land reforms.",
            "<strong>Foreign Policy & Planning:</strong> Panchsheel Agreement (1954), Bandung (1955) -> <strong>Non-Aligned Movement (NAM 1961)</strong>; Planning Commission (1950), 1st Five-Year Plan (Harrod-Domar agriculture) & 2nd Plan (Nehru-Mahalanobis heavy industry)."
        ],
        "fullNotes": "Defying Winston Churchill's prediction that independent India would fracture like Europe, India integrated 565 princely states peacefully, absorbed 10+ million Partition refugees, unified Goa (Operation Vijay, 1961) & Pondicherry (1954), and institutionalized democratic elections with universal adult suffrage.",
        "tables": [],
        "images": [
            {"path": "assets/images/1947_to_1964_.png", "caption": "Post-Independence Consolidation (1947–1964): Integration, Constitution & Plans", "type": "Visual Sheet"}
        ],
        "examKeywords": ["Sardar Patel", "Operation Polo", "Fazl Ali Commission", "States Reorganization 1956", "NAM", "Mahalanobis"]
    },
    {
        "id": "topic_128_mod_chronology_books",
        "slNo": 128,
        "title": "Modern India Master Reference: Landmark Books, Journals & Organizations",
        "era": "modern",
        "category": "Sources & Travellers",
        "sourceBook": "Spectrum (Appendices) • Bipan Chandra • Sekhar Bandyopadhyay",
        "pointers": [
            "<strong>Essential Nationalist Treatises:</strong> Dadabhai Naoroji (<em>Poverty & Un-British Rule</em>), R.C. Dutt (<em>Economic History of India</em>), Tilak (<em>Gita Rahasya, Arctic Home in the Vedas</em>), Gandhi (<em>Hind Swaraj, My Experiments with Truth</em>), Nehru (<em>Discovery of India, Glimpses of World History</em>), Subhas Bose (<em>The Indian Struggle</em>).",
            "<strong>Revolutionary & Reform Texts:</strong> Bhagat Singh (<em>Why I am an Atheist</em>), Sachin Sanyal (<em>Bandi Jeevan</em>—'Bible of Revolutionaries'), V.D. Savarkar (<em>Indian War of Independence 1857</em>), Jyotiba Phule (<em>Gulamgiri</em>), Pandita Ramabai (<em>The High-Caste Hindu Woman</em>), Tarabai Shinde (<em>Stri Purush Tulana</em>).",
            "<strong>Women's Organizations Timeline:</strong> Bharat Stree Mahamandal (1910, Sarala Devi Chaudhurani—first pan-Indian women's org); Women's Indian Assoc (1917, Annie Besant/Margaret Cousins); National Council of Women in India (1925); <strong>All India Women's Conference (AIWC, 1927, Margaret Cousins)</strong>.",
            "<strong>Commissions to Remember:</strong> Aitchison Comm (Public Services 1886), Strachey/MacDonnell Comm (Famines), Frazer Comm (Police 1902), Whitley Comm (Labour 1929), Butler Comm (Princely States 1927), Floud Comm (Bengal Tebhaga 1940)."
        ],
        "fullNotes": "Quick-lookup consolidation of Modern Indian authorship, feminist pioneers, and British enquiry commissions commonly asked as 'Match the Following' triplets in UPSC Prelims and State PCS exams.",
        "tables": [
            {
                "headers": ["Author / Reformer", "Classic Book / Journal", "Core Historical Theme"],
                "rows": [
                    ["Dadabhai Naoroji", "Poverty and Un-British Rule in India / Rast Goftar", "First scientific computation of Per Capita Income (₹20) & Drain of Wealth."],
                    ["Tarabai Shinde", "Stri Purush Tulana (1882)", "Critique of patriarchal double standards in caste & widowhood."],
                    ["Pandita Ramabai", "The High-Caste Hindu Woman / Arya Mahila Samaj", "Sharada Sadan shelter for child widows in Pune/Bombay."],
                    ["Sachindra Nath Sanyal", "Bandi Jeevan (A Life of Captivity)", "Inspirational revolutionary handbook for HRA/HSRA youth."],
                    ["Bhagat Singh", "Why I am an Atheist (1930)", "Rationalist, scientific-socialist critique penned in Lahore Jail."],
                    ["M.G. Ranade", "Essays on Indian Economics", "Pioneer of state-led Indian industrialization & Social Conference."]
                ]
            }
        ],
        "images": [],
        "examKeywords": ["Gulamgiri", "Stri Purush Tulana", "Bandi Jeevan", "AIWC 1927", "Butler Commission", "Discovery of India"]
    }
]

all_topics = ancient_topics + MEDIEVAL_TOPICS + MODERN_TOPICS

# Rebuild master comparison tables list seamlessly keeping all 37 Ancient + new Medieval & Modern tables
all_tables = list(ancient_tables)
for t in MEDIEVAL_TOPICS + MODERN_TOPICS:
    for img in t.get('images', []):
        assert os.path.exists(img['path']), f"Missing image: {img['path']}"
    for tbl in t.get('tables', []):
        all_tables.append({
            "topicSl": t['slNo'],
            "topicTitle": t['title'],
            "era": t['era'],
            "tableData": tbl
        })

output = {
    "totalTopics": len(all_topics),
    "totalTables": len(all_tables),
    "topics": all_topics,
    "comparisonTables": all_tables
}

with open('data/revision-notes.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print(f"Expanded data/revision-notes.json -> {len(all_topics)} total topics (Ancient: {len(ancient_topics)}, Medieval: {len(MEDIEVAL_TOPICS)}, Modern: {len(MODERN_TOPICS)})")
print(f"Total comparison tables -> {len(all_tables)} (Ancient: {len(ancient_tables)}, Medieval+Modern: {len(all_tables)-len(ancient_tables)})")
