from pathlib import Path
from typing import Any

from fastapi import FastAPI, Form, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from pymongo.collection import Collection
from starlette.middleware.sessions import SessionMiddleware

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "welfare_assistance"

app = FastAPI(title="Welfare Assistance System")
app.add_middleware(SessionMiddleware, secret_key="change-this-secret-key")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

mongo_client = MongoClient(MONGO_URI)
db = mongo_client[DB_NAME]
users_collection: Collection = db["users"]
schemes_collection: Collection = db["schemes"]

DEFAULT_PRIORITIES = ["education", "housing", "senior citizen", "single parenting", "employment"]
CASTE_OPTIONS = ["General", "OBC", "MBC", "SC", "ST", "BC"]
EMPLOYMENT_OPTIONS = ["Unemployed", "Self Employed", "Private", "Government", "Daily Wage", "Farmer"]
EDUCATION_OPTIONS = ["Below 10th", "10th Pass", "12th Pass", "Diploma", "UG", "PG", "PhD"]

SAVINGS_WEALTH_SCHEMES: list[dict[str, str]] = [
    {
        "title": "Sukanya Samriddhi Account",
        "type": "Money Investment",
        "description": "Long-term small savings scheme for girl child with attractive interest and tax benefits.",
        "apply_link": "https://www.india.gov.in/",
    },
    {
        "title": "Mahila Samman Savings Certificate",
        "type": "Money Investment",
        "description": "Government-backed savings option designed for women with fixed tenure returns.",
        "apply_link": "https://www.india.gov.in/",
    },
    {
        "title": "Post Office Time Deposit",
        "type": "Money Investment",
        "description": "Safe fixed-return deposit through India Post with flexible tenure options.",
        "apply_link": "https://www.indiapost.gov.in/",
    },
    {
        "title": "National Savings Certificate (NSC)",
        "type": "Money Investment",
        "description": "Low-risk savings instrument with guaranteed returns and tax-saving eligibility.",
        "apply_link": "https://www.india.gov.in/",
    },
    {
        "title": "Public Provident Fund (PPF)",
        "type": "Money Investment",
        "description": "Long-term wealth accumulation scheme with sovereign guarantee and tax benefits.",
        "apply_link": "https://www.india.gov.in/",
    },
    {
        "title": "Sovereign Gold Bond (SGB)",
        "type": "Gold Investment",
        "description": "Invest in digital gold issued by RBI with periodic interest and no storage risk.",
        "apply_link": "https://www.rbi.org.in/",
    },
    {
        "title": "Gold Monetisation Scheme",
        "type": "Gold Investment",
        "description": "Deposit idle physical gold and earn interest through authorized channels.",
        "apply_link": "https://www.rbi.org.in/",
    },
    {
        "title": "Digital Gold via Regulated Platforms",
        "type": "Gold Investment",
        "description": "Start small and accumulate gold in digital format through approved vendors.",
        "apply_link": "https://www.sebi.gov.in/",
    },
]

PROVIDED_TITLES = [
    "Amma Two Wheeler Scheme for Working Women",
    "Moovalur Ramamirtham Ammaiyar Education Assurance Scheme",
    "Tamil Nadu Unemployment Assistance Scheme",
    "Tamil Nadu Marriage Assistance Scheme",
    "Chief Minister Comprehensive Health Insurance Scheme",
    "Tamil Nadu Chief Minister's Solar Rooftop Capital Incentive Scheme",
    "Tamil Nadu Magalir Urimai Thogai Scheme",
    "Tamil Nadu Chief Minister Breakfast Scheme",
    "Tamil Nadu Zero Ticket Bus Travel Scheme for Women",
    "Tamil Nadu Pudhumai Penn Scheme",
    "Tamil Nadu Unemployed Youth Employment Generation Programme",
    "Tamil Nadu New Entrepreneur cum Enterprise Development Scheme",
    "Tamil Nadu Kalaignar Magalir Urimai Thittam Scheme",
    "Tamil Nadu Chief Minister Fellowship Programme",
    "Tamil Nadu Makkaludan Mudhalvar Scheme",
    "Tamil Nadu Pongal Gift Scheme",
    "Tamil Nadu Kalaignar Sports Kit Scheme",
    "Dr. Muthulakshmi Reddy Ninaivu Inter Caste Marriage Assistance Scheme",
    "E.V.R Maniammaiyar Ninaivu Marriage Assistance Scheme For Daughters Of Poor",
    "Dr. Dharmambal Ammaiyar Ninaivu Widow Remarriage Assistance Scheme",
    "Annai Therasa Ninaivu Marriage Assistance Scheme for Orphan Girls",
    "Tamil Nadu Tamizh Pudhalvan Scheme",
    "Tamil Nadu Naan Mudhalvan UPSC Mains Scholarship Programme",
    "Tamil Nadu Kalaignarin Kanavu Illam Scheme",
    "Tamil Nadu Vidiyal Payanam Thittam",
    "Tamil Nadu Dr Muthulakshmi Reddy Maternity Benefit Scheme",
    "Tamil Nadu Amma Baby Care Kit Scheme",
    "Tamil Nadu Chief Minister Thayumanavar Scheme",
    "Tamil Nadu Mudhalvarin Kakkum Karangal Scheme",
    "Tamil Nadu Free Laptop Scheme",
    "Mission Karmayogi - Capacity building for government employees",
    "BharatGEN - Digital learning and educational initiatives",
    "ANUSANDHAN National Research Foundation - Research grants",
    "Financial Education Training Programme (FETP)",
    "Financial Education Programme for Adults (FEPA)",
    "Money Smart School Program (MSSP)",
    "NCFE E-Learning Course (National Centre for Financial Education)",
    "National Literacy Assessment Test (NFLAT)",
    "SHRESHTA Scheme - Promoting educational excellence",
    "New India Literacy Programme",
    "YUVA Sahakar Scheme - Entrepreneurship for youth in co-operatives",
    "PM Early Career Research Grant (PMECRG)",
    "PM SVANidhi Scheme - Street vendors financial support",
    "PMNAM - Pradhan Mantri National Apprenticeship Mela",
    "PM Internship Program - Student internships in central offices",
    "Credit Guarantee Scheme for Micro and Small Enterprises (CGTMSE)",
    "PM-DAKSH Yojana - Skill development for unemployed youth",
    "Startup India Seed Fund Scheme (SISFS)",
    "Credit Enhancement Guarantee Scheme for Scheduled Castes",
    "Udyam Sakhi Portal - MSME women entrepreneurship support",
    "SARAL SIMS Website - Industrial services portal",
    "Khanan Prahari Mobile App - Mining monitoring",
    "Emergency Credit Line Guarantee Scheme (ECLGS) 3.0",
    "Kasturi Cotton Bharat - Textile sector promotion",
    "OptRoute Mobile App - Logistics support",
    "National Technical Textile Mission",
    "Mission Amrit Sarovar - Water conservation",
    "BharatNet - Expansion of digital connectivity",
    "Pragati Platform - E-governance and citizen services",
    "PM Gati Shakti - Integrated infrastructure planning",
    "Clean Plant Programme (CPP)",
    "Namo Drone Didi Scheme - Agricultural drone promotion",
    "Credit Guarantee Scheme for Livestock Sector",
    "Kisan Rail - Efficient transport for farm produce",
    "Namami Gange Programme - River and environment conservation",
    "Krishi Sakhi Convergence Programme (KSCP) - Women in agriculture",
    "Pradhan Mantri Annadata Aay Sanrakshan Abhiyan",
    "Green Credit Programme - Sustainable agriculture financing",
    "PM AASHA - Price support for farmers under MSP",
    "PMAY-G - Pradhan Mantri Awaas Yojana (Rural housing)",
    "Ayushman Bharat Health Accounts Scheme (ABHA)",
    "PM Jeevan Jyoti Bima Yojana - Life insurance for underprivileged",
    "POSHAN Scheme - Nutrition support",
    "Mission Covid Suraksha - Vaccination and health programs",
    "Sukanya Samriddhi Account Scheme - Women's savings scheme",
    "Special Fast Track Court for POSCO - Safety of girl children",
    "Central Scheme for Providing Drones to Women SHGs",
    "Umbrella Scheme on Safety of Women",
    "Mahila Samman Savings Certificate",
    "Pradhan Mantri Surya Ghar - Solar home electrification and women empowerment",
]


def infer_category(title: str) -> str:
    t = title.lower()
    if any(k in t for k in ["education", "literacy", "school", "scholarship", "upsc", "laptop", "fellowship"]):
        return "education"
    if any(k in t for k in ["agri", "kisan", "drone", "livestock", "farmer", "gange", "plant"]):
        return "agricultural"
    if any(k in t for k in ["maternity", "women", "marriage", "orphan", "mahila", "sukanya", "poshan"]):
        return "single parenting"
    if any(k in t for k in ["housing", "illam", "awas", "surya ghar", "rooftop", "solar"]):
        return "housing"
    if any(k in t for k in ["insurance", "health", "thayumanavar", "covid", "bima"]):
        return "senior citizen"
    return "employment"


def infer_government(title: str) -> str:
    return "Tamil Nadu" if "tamil nadu" in title.lower() or "amma" in title.lower() or "kalaignar" in title.lower() else "Central"


def generate_seed_schemes() -> list[dict[str, Any]]:
    link_map = {"Tamil Nadu": "https://www.tn.gov.in/", "Central": "https://www.india.gov.in/"}
    checklist_map = {
        "education": ["Aadhaar Card", "Income Certificate", "Education Proof", "Bank Passbook"],
        "agricultural": ["Aadhaar Card", "Land Record", "Income Certificate", "Bank Passbook"],
        "senior citizen": ["Age Proof", "Aadhaar Card", "Income Certificate", "Residence Proof"],
        "single parenting": ["Aadhaar Card", "Income Certificate", "Residence Proof", "Bank Passbook"],
        "housing": ["Aadhaar Card", "Residence Proof", "Income Certificate", "Property/No-House Proof"],
        "employment": ["Aadhaar Card", "Education Proof", "Employment ID", "Bank Passbook"],
    }

    schemes: list[dict[str, Any]] = []
    for i, title in enumerate(PROVIDED_TITLES):
        category = infer_category(title)
        government = infer_government(title)
        schemes.append(
            {
                "scheme_id": f"provided-{i + 1}",
                "title": title,
                "government": government,
                "category": category,
                "description": f"{category.title()} support scheme by {government}. Review eligibility and documents before applying.",
                "checklist": checklist_map[category],
                "apply_link": link_map[government],
                "apply_mode": "online" if i % 2 == 0 else "offline",
                "eligible_castes": [CASTE_OPTIONS[i % len(CASTE_OPTIONS)], "All"],
                "eligible_employment_types": [EMPLOYMENT_OPTIONS[i % len(EMPLOYMENT_OPTIONS)], "All"],
                "eligible_education": [EDUCATION_OPTIONS[i % len(EDUCATION_OPTIONS)], "All"],
            }
        )

    # Add extra schemes to keep large dataset.
    themes = ["Support", "Growth", "Aspirational", "Access", "Inclusion", "Advance", "Secure", "Digital"]
    idx = len(schemes)
    while len(schemes) < 200:
        c = DEFAULT_PRIORITIES[len(schemes) % len(DEFAULT_PRIORITIES)]
        g = "Tamil Nadu" if len(schemes) % 2 == 0 else "Central"
        t = themes[len(schemes) % len(themes)]
        schemes.append(
            {
                "scheme_id": f"extra-{len(schemes) + 1}",
                "title": f"{g} {c.title()} {t} Scheme {len(schemes) + 1}",
                "government": g,
                "category": c,
                "description": f"{c.title()} focused scheme for eligible beneficiaries.",
                "checklist": checklist_map[c],
                "apply_link": link_map[g],
                "apply_mode": "online" if len(schemes) % 2 == 0 else "offline",
                "eligible_castes": [CASTE_OPTIONS[idx % len(CASTE_OPTIONS)], "All"],
                "eligible_employment_types": [EMPLOYMENT_OPTIONS[idx % len(EMPLOYMENT_OPTIONS)], "All"],
                "eligible_education": [EDUCATION_OPTIONS[idx % len(EDUCATION_OPTIONS)], "All"],
            }
        )
        idx += 1
    return schemes


def get_user_from_session(request: Request) -> dict[str, Any] | None:
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    return users_collection.find_one({"user_id": user_id}, {"_id": 0})


@app.on_event("startup")
def seed_schemes() -> None:
    provided_count = schemes_collection.count_documents({"scheme_id": {"$regex": "^provided-"}})
    if schemes_collection.count_documents({}) < 150 or provided_count < len(PROVIDED_TITLES):
        schemes_collection.delete_many({})
        schemes_collection.insert_many(generate_seed_schemes())


@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "title": "Login"})


@app.post("/login")
def login_user(request: Request, phone: str = Form(...), password: str = Form(...)):
    user_id = phone.strip()
    if not users_collection.find_one({"user_id": user_id}):
        users_collection.insert_one({"user_id": user_id, "phone": phone.strip(), "password": password, "profile": {}, "priorities": DEFAULT_PRIORITIES})
    request.session["user_id"] = user_id
    return RedirectResponse(url="/profile", status_code=303)


@app.get("/profile")
def profile_page(request: Request):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(
        "profile.html",
        {
            "request": request,
            "title": "User Profile",
            "profile": user.get("profile", {}),
            "caste_options": CASTE_OPTIONS,
            "employment_options": EMPLOYMENT_OPTIONS,
            "education_options": EDUCATION_OPTIONS,
        },
    )


@app.post("/profile")
def save_profile(
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    education_qualification: str = Form(...),
    employment_type: str = Form(...),
    caste: str = Form(...),
):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    profile_data = {
        "name": name.strip(),
        "age": age,
        "education_qualification": education_qualification if education_qualification in EDUCATION_OPTIONS else "All",
        "employment_type": employment_type if employment_type in EMPLOYMENT_OPTIONS else "All",
        "caste": caste if caste in CASTE_OPTIONS else "All",
    }
    users_collection.update_one({"user_id": user["user_id"]}, {"$set": {"profile": profile_data}})
    return RedirectResponse(url="/priority", status_code=303)


@app.get("/priority")
def priority_page(request: Request):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    priorities = user.get("priorities") or DEFAULT_PRIORITIES
    return templates.TemplateResponse("priority.html", {"request": request, "title": "Priority Selection", "priorities": priorities})


@app.post("/priority")
def save_priorities(request: Request, categories: list[str] = Form(default=[])):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    
    # Convert list of selected categories to priorities (maintain order of DEFAULT_PRIORITIES)
    selected_categories = [cat.strip().lower() for cat in categories if cat.strip()]
    users_collection.update_one({"user_id": user["user_id"]}, {"$set": {"priorities": selected_categories}})
    return RedirectResponse(url="/dashboard", status_code=303)


@app.get("/dashboard")
def dashboard_page(request: Request, q: str = ""):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)

    profile = user.get("profile", {})
    search_query = q.strip().lower()
    selected_caste = request.query_params.get("caste", "All").strip()
    selected_employment = request.query_params.get("employment_type", "All").strip()
    selected_education = request.query_params.get("education_qualification", "All").strip()
    selected_mode = request.query_params.get("mode", "all").strip()
    selected_government = request.query_params.get("government", "all").strip()

    all_schemes = list(schemes_collection.find({}, {"_id": 0}))
    user_priorities = user.get("priorities", DEFAULT_PRIORITIES)
    
    # Get the first priority category
    first_priority = user_priorities[0] if user_priorities else "education"

    filtered: list[dict[str, Any]] = []
    for scheme in all_schemes:
        # Only show schemes from the first priority category
        matches_category = scheme["category"] == first_priority
        matches_search = not search_query or (search_query in scheme["title"].lower() or search_query in scheme["category"].lower())
        matches_caste = selected_caste == "All" or selected_caste in scheme.get("eligible_castes", ["All"])
        matches_employment = selected_employment == "All" or selected_employment in scheme.get("eligible_employment_types", ["All"])
        matches_education = selected_education == "All" or selected_education in scheme.get("eligible_education", ["All"])
        matches_mode = selected_mode == "all" or (selected_mode == "online" and scheme.get("apply_mode", "online") == "online") or (selected_mode == "offline" and scheme.get("apply_mode", "offline") == "offline")
        matches_government = selected_government == "all" or scheme.get("government", "Central").lower() == selected_government.lower()
        
        if matches_category and matches_search and matches_caste and matches_employment and matches_education and matches_mode and matches_government:
            filtered.append(scheme)

    # Sort schemes (no priority sorting needed since we're only showing one category)
    sorted_schemes = filtered
    
    # If showing all modes and all government, show all 200 schemes
    if selected_mode == "all" and selected_government == "all" and not search_query and selected_caste == "All" and selected_employment == "All" and selected_education == "All":
        sorted_schemes = all_schemes[:200]  # Show all 200 schemes

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "title": "Dashboard",
            "schemes": sorted_schemes,
            "search": q,
            "profile_name": profile.get("name", "User"),
            "selected_caste": selected_caste,
            "selected_employment": selected_employment,
            "selected_education": selected_education,
            "selected_mode": selected_mode,
            "selected_government": selected_government,
            "caste_options": ["All", *CASTE_OPTIONS],
            "employment_options": ["All", *EMPLOYMENT_OPTIONS],
            "education_options": ["All", *EDUCATION_OPTIONS],
            "mode_options": ["all", "online", "offline"],
            "government_options": ["all", "Tamil Nadu", "Central"],
        },
    )


@app.get("/scheme/{scheme_id}")
def scheme_detail(request: Request, scheme_id: str):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    scheme = schemes_collection.find_one({"scheme_id": scheme_id}, {"_id": 0})
    if not scheme:
        return RedirectResponse("/dashboard", status_code=303)
    return templates.TemplateResponse("scheme_detail.html", {"request": request, "title": "Scheme Details", "scheme": scheme})


@app.get("/savings-wealth")
def savings_wealth_page(request: Request):
    user = get_user_from_session(request)
    if not user:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(
        "savings_wealth.html",
        {
            "request": request,
            "title": "Savings and Wealth",
            "items": SAVINGS_WEALTH_SCHEMES,
        },
    )


@app.post("/api/chat")
async def chat_help(request: Request):
    payload = await request.json()
    msg = str(payload.get("message", "")).lower()
    
    # Document-specific responses
    if "aadhaar" in msg:
        reply = """**Aadhaar Card Application**

**Step 1:** Visit nearest Aadhaar Enrollment Center

**Step 2:** Fill enrollment form and provide biometric data

**Step 3:** Get acknowledgment slip with 14-digit enrollment ID

**Step 4:** Check status online using enrollment ID

**Step 5:** Receive Aadhaar by post within 90 days

**Step 6:** Download e-Aadhaar from UIDAI website

**Documents Required:**
- Proof of Identity (Voter ID, Passport, etc.)
- Proof of Address (Utility bills, ration card, etc.)
- Proof of Birth (Birth certificate, school certificate)
- 2 passport size photographs
"""
    
    elif "income" in msg or "income certificate" in msg:
        reply = """**Income Certificate Application**

**Step 1:** Visit Taluk Office or e-Sevai center

**Step 2:** Required Documents:
- Aadhaar card
- Ration card/Voter ID
- Residence proof
- Salary slips (if employed) or affidavit (if unemployed)
- Land records (if applicable)

**Step 3:** Fill application form (Form 16)

**Step 4:** Pay nominal fee (Rs. 10-50)

**Step 5:** Certificate issued within 15-30 days

**Step 6:** Also available online through e-Sevai portal"""
    
    elif "ration card" in msg:
        reply = """**Ration Card Application**

**Step 1:** Apply through e-Sevai center or Civil Supplies Office

**Step 2:** Required Documents:
- Aadhaar card of all family members
- Residence proof
- Income certificate
- Recent passport size photos
- Gas connection details (if applicable)

**Step 3:** Fill application form (Form 1 for new, Form 2 for modifications)

**Step 4:** Submit family income details

**Step 5:** Verification by field officer

**Step 6:** Card issued within 30-45 days"""
    
    elif "birth" in msg or "birth certificate" in msg:
        reply = """**Birth Certificate Application**

**For Newborns (within 21 days):**
- Apply at hospital or local municipality
- Provide hospital discharge summary
- Parents' ID proofs
- Marriage certificate (optional)

**For Delayed Registration:**
- Apply to Registrar of Births
- Submit affidavit with notary
- Provide school records or hospital records
- Pay late fee

**Step 3:** Collect certificate within 7-15 working days
**Step 4:** Also available online through e-Sevai"""
    
    elif "caste" in msg or "community certificate" in msg:
        reply = """**Caste Certificate Application**

**Step 1:** Apply through Tahsildar office or e-Sevai

**Step 2:** Required Documents:
- Aadhaar card
- Parents' caste certificate
- School transfer certificate
- Residence proof
- 2 passport size photos

**Step 3:** Fill application form

**Step 4:** Verification by revenue inspector

**Step 5:** Certificate issued within 15-30 days

**Step 6:** Required for educational and employment benefits"""
    
    elif "residence" in msg or "domicile" in msg:
        reply = """**Residence Certificate Application**

**Step 1:** Apply at Tahsildar office or e-Sevai center

**Step 2:** Required Documents:
- Aadhaar card
- Voter ID/Ration card
- House tax receipt/rent agreement
- Electricity/water bill
- School certificate (if student)

**Step 3:** Fill application form

**Step 4:** Field verification process

**Step 5:** Certificate issued within 15 days

**Step 6:** Valid for educational and employment purposes"""
    
    elif "pan" in msg:
        reply = """**PAN Card Application**

**Step 1:** Apply online through NSDL or UTIITSL website

**Step 2:** Required Documents:
- Aadhaar card (mandatory)
- Proof of Identity (if Aadhaar not linked)
- Proof of Address (if Aadhaar not linked)
- Passport size photo

**Step 3:** Fill Form 49A (individual) or Form 49AA (foreign)

**Step 4:** Pay application fee (Rs. 110 for physical, Rs. 66 for e-PAN)

**Step 5:** Receive PAN within 15 days at registered address

**Step 6:** Download e-PAN instantly after approval"""
    
    elif "voter" in msg or "election" in msg:
        reply = """**Voter ID Application**

**Step 1:** Apply online at www.nvsp.in or offline at Electoral Office

**Step 2:** Required Documents:
- Aadhaar card
- Passport size photo
- Address proof
- Age proof (if 18-21 years)

**Step 3:** Fill Form 6 for new registration

**Step 4:** For address change: Form 8

**Step 5:** For deletion: Form 7

**Step 6:** Verification by Booth Level Officer

**Step 7:** Card issued within 30 days"""
    
    elif "passport" in msg:
        reply = """**Passport Application**

**Step 1:** Apply online at www.passportindia.gov.in

**Step 2:** Required Documents:
- Aadhaar card
- Birth certificate
- Address proof
- 10th mark sheet (for DOB)
- Passport size photos

**Step 3:** Pay fees online:
- Normal (Rs. 1,500) - 30-45 days
- Tatkaal (Rs. 3,500) - 7-10 days

**Step 4:** Schedule appointment at PSK

**Step 5:** Visit Passport Seva Kendra with originals

**Step 6:** Police verification at residence

**Step 7:** Receive passport by post"""
    
    elif "driving" in msg or "license" in msg:
        reply = """**Driving License Application**

**Step 1:** First apply for Learner's License
- Visit RTO office
- Documents: Aadhaar, address proof, age proof
- Fill Form 2 and medical certificate
- Pass online test about traffic rules

**Step 2:** After 30 days, apply for Permanent License
- Fill Form 4
- Schedule driving test
- Pass practical driving test

**Step 3:** Documents Required:
- Learner's license
- Address proof
- Age proof
- 3 passport size photos

**Step 4:** License issued within 7 days after passing test"""
    
    elif "how to apply" in msg or "apply" in msg:
        reply = """**General Document Application Process**

**Step 1:** Check Requirements
- Identify required documents for the specific certificate

**Step 2:** Gather Documents
- Collect all necessary proofs (ID, address, age, income)

**Step 3:** Choose Application Method
- Online through government portals
- Offline at concerned government office
- Through e-Sevai centers

**Step 4:** Fill Application Form
- Complete with accurate information

**Step 5:** Pay Fees
- Pay applicable government fees

**Step 6:** Verification
- Await document verification process

**Step 7:** Receive Certificate
- Collect or receive by post

**Common Documents Required:**
- Aadhaar card (mandatory for most applications)
- Address proof (utility bills, rent agreement)
- Age proof (birth certificate, school records)
- Passport size photographs
- Income proof (salary slips, income certificate)

For specific document guidance, ask about: Aadhaar, Income Certificate, Ration Card, Birth Certificate, Caste Certificate, Residence Certificate, PAN Card, Voter ID, Passport, Driving License"""
    
    elif "documents" in msg or "required" in msg:
        reply = """**Common Documents for Government Schemes**

**1. Identity Proof:**
- Aadhaar card, Voter ID, Passport

**2. Address Proof:**
- Ration card, Utility bills, Rent agreement

**3. Age Proof:**
- Birth certificate, School certificate

**4. Income Proof:**
- Income certificate, Salary slips, Form 16

**5. Caste Certificate:**
- For reserved category benefits

**6. Residence Certificate:**
- Proof of state residence

**7. Educational Certificates:**
- Mark sheets, Degree certificates

**8. Bank Account:**
- Passbook with IFSC details

**9. Photographs:**
- Recent passport size photos

**10. Mobile Number:**
- Linked with Aadhaar for OTP verification

**Tips:**
- Keep both original and photocopies
- Ensure documents are updated and valid
- Scan and save digital copies
- Link mobile number with Aadhaar for easy verification"""
    
    else:
        reply = """**Government Document Help Assistant**

I can help you with information about applying for various government documents.

**Available Services:**

* **Identity & Address Documents:**
  - Aadhaar Card
  - Voter ID Card
  - Ration Card
  - Residence Certificate

* **Educational & Employment Documents:**
  - Income Certificate
  - Caste Certificate
  - Birth Certificate
  - Educational Certificates

* **Important Documents:**
  - PAN Card
  - Passport
  - Driving License

**Common Questions I Can Answer:**

* How to apply for specific documents
* Required documents and procedures
* Application timelines and fees
* Online vs offline application methods
* Document verification processes

Type the document name you need help with, or ask "how to apply" for general guidance!"""
    
    return JSONResponse({"reply": reply})


@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)
