"""Single source of truth for site content. Facts only; unknowns stay out or are flagged."""

SITE = "https://dannygong.com/"
# The contact address is never published. Leads go through /api/lead and the address lives only in a Worker secret.
TURNSTILE_SITEKEY = "0x4AAAAAAGiBv-8ID_hARZ_8"
PRIVACY_LINE = "Your info is only used to reply to you and is never sold."
SUCCESS_TEXT = "Thanks, I'll reply soon."
# Contact form fields: (name, label, type, required, max length, autocomplete). Keep in sync with functions/_lib/lead_fields.js.
FORM_FIELDS = [
    ("name", "Name", "text", True, 100, "name"),
    ("email", "Email", "email", True, 120, "email"),
    ("phone", "Phone (optional)", "tel", False, 40, "tel"),
    ("website", "Business website (optional)", "url", False, 200, "url"),
    ("message", "Message (optional)", "textarea", False, 1000, ""),
]
DEFAULT_TOPIC = "General inquiry"
NMI_URL = "https://www.newmediainterpreting.com/"
LINKEDIN = "https://www.linkedin.com/in/danny-gong"

TITLE = "Danny Gong | Web Developer and AI Specialist in Austin, TX"
DESCRIPTION = ("Danny Gong is a web developer and AI specialist who builds custom, fast websites for businesses. "
               "Also an ASL interpreter, Texas realtor, and YouTube creator.")
OG_ALT = "Danny Gong, Web Developer and AI Specialist. Custom websites for businesses."

# icon key, label shown, aria/visible label, url
SOCIALS = [
    ("x", "@dannygong", "X (@dannygong)", "https://x.com/dannygong"),
    ("tiktok", "@dannygongrealtor", "TikTok (@dannygongrealtor)", "https://www.tiktok.com/@dannygongrealtor"),
    ("linkedin", "danny-gong", "LinkedIn (danny-gong)", LINKEDIN),
    ("facebook", "Facebook", "Facebook", "https://www.facebook.com/profile.php?id=61560786146782"),
    ("instagram", "@newmediainterpreting", "Instagram (@newmediainterpreting)", "https://www.instagram.com/newmediainterpreting/"),
    ("youtube", "@NewMediaInterpreting", "YouTube (@NewMediaInterpreting)", "https://www.youtube.com/@NewMediaInterpreting"),
    ("youtube", "@DeafJapanTV", "YouTube (@DeafJapanTV)", "https://www.youtube.com/@DeafJapanTV"),
    ("youtube", "@alohalifenow6305", "YouTube (@alohalifenow6305)", "https://www.youtube.com/@alohalifenow6305"),
]
GITHUB = "https://github.com/dgonggh"
SAME_AS = [LINKEDIN, GITHUB] + [s[3] for s in SOCIALS if s[0] == "youtube"]

CAPABILITIES = ["Custom builds", "Cloudflare Pages and Workers", "SEO built in", "Lead capture", "Multilingual", "AI-assisted workflows"]

# Redesign v3: hero, services, proof and about copy. Facts only.
HERO_EYEBROW = "Web developer in Austin, Texas"
HERO_TITLE = "Custom websites for small businesses"
HERO_LINE = "I design and build fast sites that bring in inquiries, then keep them running. Clients from New York to Honolulu."
SERVICE_CARDS = [
    ("Design and build", "A custom site built from scratch and mobile first, around your copy, photos and brand."),
    ("Leads and languages", "Inquiry forms with spam protection, plus pages in the languages your clients speak."),
    ("Hosting and care", "Hosted on Cloudflare and watched after launch, with updates handled for you."),
]
# Proof beside the work: real client names only.
CLIENT_NAMES = ["Graceful World Realty", "Triforce Auto Repair", "Honolulu Home Build", "Woof Meow Buddy"]
# Real testimonials only, as (quote, name, business). Never invent one. Empty means the slot is not shown.
TESTIMONIALS = []
ABOUT_TITLE = "Hi, I'm Danny."
ABOUT_LEAD = ("I'm a web developer in Austin, Texas, building websites for businesses since 2025. "
              "Websites are my main work. I also have three other roles.")
ABOUT_ROLES = [
    ("ASL interpreter", "RID-certified (CI), and owner of New Media Interpreting LLC."),
    ("Realtor", "Licensed in Texas and New York, and agent recruiter for Graceful World Realty."),
    ("YouTube creator", "Three channels on sign language, interpreting and life in Hawaiʻi."),
]
SERVICE_AREA_INTRO = "I build websites and AI tools for clients across the US, including Texas, Hawaii, and New York."
SERVICE_AREA_EXAMPLES = [
    ("Texas", "Woof Meow Buddy, a pet-care business in Austin."),
    ("Hawaii", "Honolulu Home Build, a renovation business, and the Hoʻopili Homes community guide."),
    ("New York", "Graceful World Realty and Triforce Auto Repair, both in New York City."),
]
FOOTER_LINE = "Custom websites for small businesses."

# Services section copy. Approved by Danny. Every number here was checked against the live sites on Dec 5, 2026.
SERVICES_HEADLINE = "Websites that bring in inquiries"
SERVICES_INTRO = (
    "I design and build custom sites for small businesses. "
    "Here are four that are live now, each with one result you can check."
)
PROOF_CARDS = [
    dict(
        slug="gracefulpark", title="Graceful World Realty", client="NYC brokerage",
        outcome="One site for clients who speak different languages.",
        built="A full rebuild with an agents page, and the old gracefulpark.com address forwards to the new site.",
        proof="FAQ live in 6 languages.",
        url="https://gracefulworldrealty.com", topic="Project: Graceful World Realty",
        alt="Homepage of Graceful World Realty: a New York skyline banner above the headline Graceful World Realty and buttons to browse listings.",
    ),
    dict(
        slug="hoopili", title="Hoʻopili Homes", client="New-home guide, Oʻahu",
        outcome="A complete guide buyers can read in their own language.",
        built="Community, new-construction and FAQ pages for Ewa Beach and East Kapolei.",
        proof="151 pages across 7 languages.",
        url="https://hoopilihomesforsale.com", topic="Project: Hoʻopili Homes", phone_crop=True,
        alt="Homepage of Hoʻopili Homes for Sale: a family at a community pool behind the headline about new homes in Ewa Beach and Kapolei.",
    ),
    dict(
        slug="koaridge", title="Koa Ridge Home", client="New-home guide, Central Oʻahu",
        outcome="Fast on a phone.",
        built="Neighborhood, living-here and buying sections with an inquiry form.",
        proof="Home page loads in about 1.6 seconds on mobile (lab test, Dec 5, 2026).",
        url="https://koaridgehome.com", topic="Project: Koa Ridge Home",
        alt="Homepage of Koa Ridge Home: an aerial photo of the Koa Ridge community above the headline about homes for sale in Central Oʻahu.",
    ),
    dict(
        slug="kakaako", title="Kakaʻako Condo Guide", client="Honolulu condos",
        outcome="Inquiries that already say which building.",
        built="Building pages with swipeable photos, and forms that fill in the building the visitor was viewing.",
        proof="Live in 6 languages.",
        url="https://kakaakocondoguide.com", topic="Project: Kakaʻako Condo Guide",
        alt="Homepage of Kakaʻako Condo Guide: a search bar above an interactive map of Ward Village developments.",
    ),
]
COMMON_QUESTIONS = [
    ("I already have a website.", "I can rebuild it and forward your old address so existing links keep working."),
    ("I'm not technical.", "You review a private preview, and nothing goes live until you say yes."),
    ("Who keeps it running?", "I keep an eye on it after launch and handle updates."),
    ("What about hosting?", "Sites run on Cloudflare, which keeps them fast and hosting costs low."),
]
PROCESS_STEPS = [
    ("Preview", "A private link to review."),
    ("Your approval", "Nothing goes live until you say yes."),
    ("Live", "Published on your domain."),
    ("Monitored", "I watch it after launch."),
]
SERVICES_CTA_TEXT = "Tell me what you do and who you want to reach. I'll reply by email."
SERVICES_CTA_BUTTON = "Start a project"

# Compact list under Services. Link only live public URLs verified this turn.
MORE_PROJECTS = [
    dict(title="Honolulu Home Build",
         url="https://honoluluhomebuild.com",
         line="A Honolulu renovation site with a free estimate path."),
    dict(title="Woof Meow Buddy",
         url="https://www.woofmeowbuddy.com",
         line="Luxury pet care in Austin."),
    dict(title="Triforce Auto Repair",
         url="https://triforceautorepair.com",
         line="Auto repair, PPF, tint and detail in Flushing, Queens."),
    dict(title="Levi Handyman",
         url=None,
         line="A handyman site for Austin."),
    dict(title="Korea Medical Tourism Directory",
         url=None,
         line="A multilingual directory for care in Korea."),
    dict(title="Miracle Max Yachts",
         url=None,
         line="A website for Miracle Max Yachts."),
    dict(title="Oʻahu property management",
         url=None,
         line="Independent property management on Oʻahu."),
]

# Live projects. url=None => no link. `client` None => generic real estate client wording.
PROJECTS = [
    dict(slug="gracefulpark", title="Graceful World Realty", url="https://gracefulpark.com", domain="gracefulpark.com",
         built_for="Graceful World Realty", kind="Brokerage website",
         desc="A full revamp of the website for Graceful World Realty, a real estate brokerage serving Queens and NYC.",
         features=["Listings and upcoming open houses", "Contact form for lead capture", "Language switcher for a multilingual audience", "NYC market update section"],
         tags=["Brokerage site", "Lead capture", "Multilingual"],
         alt="Homepage of Graceful World Realty: a New York skyline banner above the headline “Graceful World Realty” and buttons to browse listings."),
    dict(slug="kakaako", title="Kakaʻako Condo Guide", url="https://kakaakocondoguide.com", domain="kakaakocondoguide.com",
         built_for="Cannie Chum and Noa Hussey, Hawaiʻi real estate", kind="Condo guide",
         desc="A condo guide for Kakaʻako and Ward Village in Honolulu, covering new towers, pre-sales, and resale condos.",
         features=["MLS IDX listings", "Interactive map of Ward Village developments", "Search by price, bedrooms, and building", "Chinese and other languages", "Set up for Google Ads campaigns"],
         tags=["MLS IDX", "Multilingual", "Google Ads"],
         alt="Homepage of Kakaʻako Condo Guide: a search bar above an interactive map of Ward Village developments."),
    dict(slug="kakaakoexpert", title="Kakaʻako Expert", url="https://kakaakoexpert.com", domain="kakaakoexpert.com",
         built_for="Cannie Chum and Noa Hussey, Hawaiʻi real estate", kind="Condo and news site",
         desc="A condo and news site for Kakaʻako and Ward Village, rebuilt to be much lighter and faster.",
         features=["Rebuilt to be lighter and faster", "Building pages, market updates, and news", "Language switcher and inquiry form"],
         tags=["Performance", "Condo + news", "SEO"],
         alt="Homepage of Kakaʻako Expert: three bright lifestyle images across the top of the page."),
    dict(slug="waiakoa", title="Waiakoa Condo", url="https://waiakoacondo.com", domain="waiakoacondo.com",
         built_for="Cannie Chum and Noa Hussey, Hawaiʻi real estate", kind="Single-building site",
         desc="A single-building site for Waiakoa Residences in Kakaʻako, with dedicated pages for the questions buyers ask.",
         features=["Multilingual", "About 70 pages indexed in search", "Pricing, floor plan, affordability, location, and FAQ pages"],
         tags=["Single building", "Multilingual", "SEO"],
         alt="Homepage of the Waiakoa Condo Guide: Kakaʻako high-rise towers behind a large serif headline about Waiakoa Residences."),
    dict(slug="hoopili", title="Hoʻopili Homes", url="https://hoopilihomesforsale.com", domain="hoopilihomesforsale.com",
         built_for="Cannie Chum and Noa Hussey, Hawaiʻi real estate", kind="Community guide",
         desc="A community guide to new homes at Hoʻopili in Ewa Beach and East Kapolei, Oʻahu.",
         features=["Available in 7 languages", "HOA cost pages", "New releases, floor plans, and availability", "Prefilled inquiry form"],
         tags=["7 languages", "HOA costs", "Lead capture"],
         alt="Homepage of Hoʻopili Homes for Sale: a family at a community pool behind the headline about new homes in Ewa Beach and Kapolei."),
    dict(slug="koaridge", title="Koa Ridge Home", url="https://koaridgehome.com", domain="koaridgehome.com",
         built_for="Cannie Chum and Noa Hussey, Hawaiʻi real estate", kind="Community guide",
         desc="A community guide to Koa Ridge in Central Oʻahu, near Waipio.",
         features=["Neighborhood, living-here, and buying sections", "Swipeable community photo gallery", "Inquiry form for current releases"],
         tags=["Community guide", "Gallery", "Lead capture"],
         alt="Homepage of Koa Ridge Home: an aerial photo of the Koa Ridge community above the headline about homes for sale in Central Oʻahu."),
    dict(slug="honoluluhomebuild", title="Honolulu Home Build", url="https://honoluluhomebuild.com", domain="honoluluhomebuild.com",
         built_for="Honolulu Home Build", kind="Renovation estimates site",
         desc="A website for a Honolulu home-renovation business, built around free estimate requests.",
         features=["Free-estimate request path", "Gallery of real Honolulu and Oʻahu renovation projects", "Projects and About pages"],
         tags=["Lead capture", "Project gallery"],
         alt="Homepage of Honolulu Home Build: the headline “Plan Your Honolulu Renovation” beside a photo of a bright renovated living room."),
    dict(slug="woofmeowbuddy", title="Woof Meow Buddy", url="https://woofmeowbuddy.com", domain="woofmeowbuddy.com",
         built_for="Woof Meow Buddy", kind="Luxury pet-care site",
         desc="A website for Woof Meow Buddy, a luxury pet-care concierge in Austin.",
         features=["Request-care inquiry path", "Services, how-it-works, and trust and safety pages", "Photo gallery and FAQ"],
         tags=["Lead capture", "Austin", "Brand design"],
         alt="Homepage of Woof Meow Buddy: a pet carer petting a golden retriever beside a headline about professional care for your companion."),
    dict(slug="triforce", title="Triforce Auto Repair", url="https://triforceautorepair.com", domain="triforceautorepair.com",
         built_for="Triforce Auto Repair", kind="Auto shop website",
         desc="A bilingual site for Triforce Auto Repair in Flushing, Queens, covering repair, PPF, tint and detail.",
         features=["English and Chinese", "Repair and detail quote paths", "Shop address, hours, and FAQ"],
         tags=["Lead capture", "Multilingual", "Local business"],
         alt="Homepage of Triforce Auto Repair: a Flushing, Queens auto shop offering repair, PPF, tint and detail."),
]

UPCOMING = [
    dict(title="Levi Handyman", status="Coming soon", built_for="Levi Handyman",
         desc="A website for a handyman business in Austin. Launching soon."),
    dict(title="Korea Medical Tourism Directory", status="In progress", built_for=None,
         desc="A multilingual directory for people traveling to Korea for care, starting with Gangnam. Still being built."),
    dict(title="Miracle Max Yachts", status="Not live yet", built_for="Miracle Max Yachts",
         desc="A website built for Miracle Max Yachts. It is not public yet, and details will be added once it is."),
    dict(title="Oʻahu property management", status="In progress", built_for="Erick Ramirez",
         desc="A website for a new independent Oʻahu property management company, built with Erick Ramirez, principal broker. I am business partner and tech-marketing lead. Still being built."),
]

AI_TILES = [
    ("A team of specialized assistants", "13 or more AI assistants, each with a defined job: coordination, one for each website, analytics, an Airbnb host assistant, and property-management operations."),
    ("Structured handoffs", "Assistants pass work to each other in a structured format, with my approval on every deploy, spend, and message to a real person."),
    ("A daily digest", "A 5 a.m. summary across all of my sites, pulling from Analytics, Search Console, and Ads."),
    ("Ads testing", "Google Ads A/B testing on the sites that run campaigns."),
    ("AI-assisted coding", "A Claude Code and Codex workflow, with separate secrets for each assistant and secret scans before anything ships."),
    ("Video and YouTube", "AI video with HeyGen, plus YouTube channel management."),
]

YOUTUBE = [
    dict(handle="@DeafJapanTV", url="https://www.youtube.com/@DeafJapanTV",
         desc="Explainers on Japanese Sign Language, American Sign Language, Japanese, and English.",
         stat="28.7K", stat_label="subscribers, as of October 2026"),
    dict(handle="@NewMediaInterpreting", url="https://www.youtube.com/@NewMediaInterpreting",
         desc="Technical and other content interpreted into ASL, from the New Media Interpreting channel."),
    dict(handle="@alohalifenow6305", url="https://www.youtube.com/@alohalifenow6305",
         desc="Local businesses, real estate, and interesting places in Hawaiʻi."),
]

ROLES = [
    ("ASL interpreter", "RID-certified (CI). Freelance interpreting in Austin across business, medical, real estate, and title and escrow settings. Native English and ASL speaker; also works in JSL and International Sign."),
    ("Realtor and agent recruiter", "Licensed real estate agent in Texas and New York. Agent recruiter for Graceful World Realty."),
    ("Airbnb host", "I host corporate rentals in Austin and Round Rock."),
    ("Learning a trade", "Attending the Austin Career Institute Electrical Program, through 2027."),
]
SKILL_CHIPS = ["ASL", "JSL", "International Sign", "English", "Cloudflare", "SEO", "AI tools: Grok, Claude, Codex", "Video and photo production"]

TIMELINE = [
    ("Now", "Austin, Texas",
     "Web developer and AI specialist, since 2025, building websites for businesses. Realtor, agent recruiter for Graceful World Realty, owner of New Media Interpreting LLC, and freelance ASL interpreter. Airbnb host in Austin and Round Rock. Attending the Austin Career Institute Electrical Program (through 2027)."),
    ("2015 to 2021", "Hawaiʻi",
     "Freelance ASL interpreting, including video relay (Stratus VRI), medical, and electrical-installation settings. Became a licensed Hawaiʻi real estate agent in 2016. Created @alohalifenow6305 about local businesses, real estate, and places in Hawaiʻi."),
    ("2006 to 2014", "Japan and international work",
     "Founded and taught ASL at DeafJapan in Osaka (2006 to 2013). ASL professor at Nagoya University of Foreign Studies (2008 to 2013). English advisor at GIZA Music in Osaka (2005 to 2011). Interpreted and coordinated trainings and Deaf events across Asia, including JICA trainings in Tokyo and events in Hong Kong, Macau, Nara, and Mie."),
    ("2002 to 2006", "New York City",
     "Freelance ASL interpreting in high schools, at Fedcap, and in hospitals."),
    ("1998 to 2004", "Education",
     "BFA in Dramatic Writing, SUNY Purchase (1998 to 2002). Interpreter Education, LaGuardia Community College (2002 to 2004)."),
]
