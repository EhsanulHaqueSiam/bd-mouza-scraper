"""
All 64 districts of Bangladesh with their judiciary.gov.bd slugs and metadata.
"""

DIVISIONS = [
    {"id": 1, "name": "বরিশাল", "name_en": "Barishal"},
    {"id": 2, "name": "চট্টগ্রাম", "name_en": "Chittagong"},
    {"id": 3, "name": "ঢাকা", "name_en": "Dhaka"},
    {"id": 4, "name": "খুলনা", "name_en": "Khulna"},
    {"id": 5, "name": "ময়মনসিংহ", "name_en": "Mymensingh"},
    {"id": 6, "name": "রাজশাহী", "name_en": "Rajshahi"},
    {"id": 7, "name": "রংপুর", "name_en": "Rangpur"},
    {"id": 8, "name": "সিলেট", "name_en": "Sylhet"},
]

# Each district: judiciary slug, Bengali name, English name, division
DISTRICTS = [
    # Barishal Division
    {"slug": "barishal", "name": "বরিশাল", "name_en": "Barishal", "division": "Barishal"},
    {"slug": "barguna", "name": "বরগুনা", "name_en": "Barguna", "division": "Barishal"},
    {"slug": "bhola", "name": "ভোলা", "name_en": "Bhola", "division": "Barishal"},
    {"slug": "jhalokathi", "name": "ঝালকাঠি", "name_en": "Jhalokathi", "division": "Barishal"},
    {"slug": "patuakhali", "name": "পটুয়াখালী", "name_en": "Patuakhali", "division": "Barishal"},
    {"slug": "pirojpur", "name": "পিরোজপুর", "name_en": "Pirojpur", "division": "Barishal"},

    # Chittagong Division
    {"slug": "chattogram", "name": "চট্টগ্রাম", "name_en": "Chattogram", "division": "Chittagong"},
    {"slug": "bandarban", "name": "বান্দরবান", "name_en": "Bandarban", "division": "Chittagong"},
    {"slug": "brahmanbaria", "name": "ব্রাহ্মণবাড়িয়া", "name_en": "Brahmanbaria", "division": "Chittagong"},
    {"slug": "chandpur", "name": "চাঁদপুর", "name_en": "Chandpur", "division": "Chittagong"},
    {"slug": "comilla", "name": "কুমিল্লা", "name_en": "Comilla", "division": "Chittagong"},
    {"slug": "coxsbazar", "name": "কক্সবাজার", "name_en": "Cox's Bazar", "division": "Chittagong"},
    {"slug": "feni", "name": "ফেনী", "name_en": "Feni", "division": "Chittagong"},
    {"slug": "khagrachhari", "name": "খাগড়াছড়ি", "name_en": "Khagrachhari", "division": "Chittagong"},
    {"slug": "lakshmipur", "name": "লক্ষ্মীপুর", "name_en": "Lakshmipur", "division": "Chittagong"},
    {"slug": "noakhali", "name": "নোয়াখালী", "name_en": "Noakhali", "division": "Chittagong"},
    {"slug": "rangamati", "name": "রাঙ্গামাটি", "name_en": "Rangamati", "division": "Chittagong"},

    # Dhaka Division
    {"slug": "metrodhaka", "name": "ঢাকা মেট্রো", "name_en": "Dhaka Metro", "division": "Dhaka"},
    {"slug": "dhaka", "name": "ঢাকা", "name_en": "Dhaka", "division": "Dhaka"},
    {"slug": "faridpur", "name": "ফরিদপুর", "name_en": "Faridpur", "division": "Dhaka"},
    {"slug": "gazipur", "name": "গাজীপুর", "name_en": "Gazipur", "division": "Dhaka"},
    {"slug": "gopalganj", "name": "গোপালগঞ্জ", "name_en": "Gopalganj", "division": "Dhaka"},
    {"slug": "kishoreganj", "name": "কিশোরগঞ্জ", "name_en": "Kishoreganj", "division": "Dhaka"},
    {"slug": "madaripur", "name": "মাদারীপুর", "name_en": "Madaripur", "division": "Dhaka"},
    {"slug": "manikganj", "name": "মানিকগঞ্জ", "name_en": "Manikganj", "division": "Dhaka"},
    {"slug": "munshiganj", "name": "মুন্সিগঞ্জ", "name_en": "Munshiganj", "division": "Dhaka"},
    {"slug": "narayanganj", "name": "নারায়ণগঞ্জ", "name_en": "Narayanganj", "division": "Dhaka"},
    {"slug": "narsingdi", "name": "নরসিংদী", "name_en": "Narsingdi", "division": "Dhaka"},
    {"slug": "rajbari", "name": "রাজবাড়ী", "name_en": "Rajbari", "division": "Dhaka"},
    {"slug": "shariatpur", "name": "শরীয়তপুর", "name_en": "Shariatpur", "division": "Dhaka"},
    {"slug": "tangail", "name": "টাঙ্গাইল", "name_en": "Tangail", "division": "Dhaka"},

    # Khulna Division
    {"slug": "khulna", "name": "খুলনা", "name_en": "Khulna", "division": "Khulna"},
    {"slug": "bagerhat", "name": "বাগেরহাট", "name_en": "Bagerhat", "division": "Khulna"},
    {"slug": "chuadanga", "name": "চুয়াডাঙ্গা", "name_en": "Chuadanga", "division": "Khulna"},
    {"slug": "jessore", "name": "যশোর", "name_en": "Jessore", "division": "Khulna"},
    {"slug": "jhenaidah", "name": "ঝিনাইদহ", "name_en": "Jhenaidah", "division": "Khulna"},
    {"slug": "kushtia", "name": "কুষ্টিয়া", "name_en": "Kushtia", "division": "Khulna"},
    {"slug": "magura", "name": "মাগুরা", "name_en": "Magura", "division": "Khulna"},
    {"slug": "meherpur", "name": "মেহেরপুর", "name_en": "Meherpur", "division": "Khulna"},
    {"slug": "narail", "name": "নড়াইল", "name_en": "Narail", "division": "Khulna"},
    {"slug": "satkhira", "name": "সাতক্ষীরা", "name_en": "Satkhira", "division": "Khulna"},

    # Mymensingh Division
    {"slug": "mymensingh", "name": "ময়মনসিংহ", "name_en": "Mymensingh", "division": "Mymensingh"},
    {"slug": "jamalpur", "name": "জামালপুর", "name_en": "Jamalpur", "division": "Mymensingh"},
    {"slug": "netrokona", "name": "নেত্রকোনা", "name_en": "Netrokona", "division": "Mymensingh"},
    {"slug": "sherpur", "name": "শেরপুর", "name_en": "Sherpur", "division": "Mymensingh"},

    # Rajshahi Division
    {"slug": "rajshahi", "name": "রাজশাহী", "name_en": "Rajshahi", "division": "Rajshahi"},
    {"slug": "bogra", "name": "বগুড়া", "name_en": "Bogra", "division": "Rajshahi"},
    {"slug": "chapainawabganj", "name": "চাঁপাইনবাবগঞ্জ", "name_en": "Chapainawabganj", "division": "Rajshahi"},
    {"slug": "joypurhat", "name": "জয়পুরহাট", "name_en": "Joypurhat", "division": "Rajshahi"},
    {"slug": "naogaon", "name": "নওগাঁ", "name_en": "Naogaon", "division": "Rajshahi"},
    {"slug": "natore", "name": "নাটোর", "name_en": "Natore", "division": "Rajshahi"},
    {"slug": "nawabganj", "name": "নবাবগঞ্জ", "name_en": "Nawabganj", "division": "Rajshahi"},
    {"slug": "pabna", "name": "পাবনা", "name_en": "Pabna", "division": "Rajshahi"},
    {"slug": "sirajganj", "name": "সিরাজগঞ্জ", "name_en": "Sirajganj", "division": "Rajshahi"},

    # Rangpur Division
    {"slug": "rangpur", "name": "রংপুর", "name_en": "Rangpur", "division": "Rangpur"},
    {"slug": "dinajpur", "name": "দিনাজপুর", "name_en": "Dinajpur", "division": "Rangpur"},
    {"slug": "gaibandha", "name": "গাইবান্ধা", "name_en": "Gaibandha", "division": "Rangpur"},
    {"slug": "kurigram", "name": "কুড়িগ্রাম", "name_en": "Kurigram", "division": "Rangpur"},
    {"slug": "lalmonirhat", "name": "লালমনিরহাট", "name_en": "Lalmonirhat", "division": "Rangpur"},
    {"slug": "nilphamari", "name": "নীলফামারী", "name_en": "Nilphamari", "division": "Rangpur"},
    {"slug": "panchagarh", "name": "পঞ্চগড়", "name_en": "Panchagarh", "division": "Rangpur"},
    {"slug": "thakurgaon", "name": "ঠাকুরগাঁও", "name_en": "Thakurgaon", "division": "Rangpur"},

    # Sylhet Division
    {"slug": "sylhet", "name": "সিলেট", "name_en": "Sylhet", "division": "Sylhet"},
    {"slug": "habiganj", "name": "হবিগঞ্জ", "name_en": "Habiganj", "division": "Sylhet"},
    {"slug": "moulvibazar", "name": "মৌলভীবাজার", "name_en": "Moulvibazar", "division": "Sylhet"},
    {"slug": "sunamganj", "name": "সুনামগঞ্জ", "name_en": "Sunamganj", "division": "Sylhet"},
]
