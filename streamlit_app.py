import streamlit as st
from pathlib import Path
import base64
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Project Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent
ASSET_DIR = BASE_DIR / "assets"


# --------------------------------------------------
# IMAGE LOADER
# --------------------------------------------------

def load_image(filename):

    image_path = ASSET_DIR / filename

    if not image_path.exists():
        return ""

    with open(image_path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode()

    extension = image_path.suffix.lower()

    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp"
    }

    mime = mime_types.get(extension, "image/png")

    return f"data:{mime};base64,{encoded}"


# --------------------------------------------------
# PROJECT DATA
# --------------------------------------------------

PROJECTS = [

    {
        "number": "01",
        "name": "Multi-Model Physical-Field Bioprocess Control Dashboard: Coupling Opto-, Electro-, Sono-, and Magnetogenetics for Dynamic Metabolic Steering in Precision Fermentation",
        "description": "",
        "image": "Logo@1x.png",
        "image_alt": "Multi-Model Bioprocess Control Dashboard logo",
        "url": "https://multi-modal-bioprocess-digital-twin.streamlit.app",
    },
    {
            "number": "02",
            "name": "OMINX - AI Powered intelligence Supply Chain Control Tower",
            "description": "An AI-powered supply chain control tower for product distribution and supply chain management.",
            "image": "supply_chain_logo.png",
            "image_alt": "AI-powered product distribution and supply chain management logo",
            "url": "https://omnix-ai.streamlit.app",
    },
    

    {
        "number": "03",
        "name": "AI Bottle Detection System",
        "description": "An AI-powered system for detecting bottles.",
        "image": "ai_bottle_detection_only.png",
        "image_alt": "AI bottle detection system preview",
        "url": "https://ai-bottle-detection-system-1z2r.onrender.com",
    },

    {
        "number": "04",
        "name": "AI-Based Beverage Quality Prediction",
        "description": "",
        "image": "beverage_quality_prediction_logo.png",
        "image_alt": "Beverage quality prediction and analysis logo",
        "url": "https://beverage-quality-control-ec7m.onrender.com",
    },
    {
            "number": "05",
            "name": "CFD Data-Driven Machine Learning Surrogate Model for Stirred Tank Bioreactor",
            "description": "In progress",
            "image": "bioreactor_cfd_ml_surrogate_logo_icon.png",
            "image_alt": "Stirred tank bioreactor and machine learning logo",
            "url": "",
    },

    

    

]


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

CSS = """

@import url("https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap");

:root {
    color-scheme: dark;
    font-family: "DM Sans", sans-serif;
    background: #080912;
    color: #f4f5ff;
    font-synthesis: none;
    text-rendering: optimizeLegibility;
    -webkit-font-smoothing: antialiased;

    --muted: #989bad;
    --cyan: #27d9f4;
    --purple: #9d38f5;
}

* {
    box-sizing: border-box;
}

body {
    min-width: 320px;
    margin: 0;

    background:
        radial-gradient(
            ellipse at 50% 0%,
            rgba(34, 71, 190, 0.18),
            transparent 42rem
        ),
        radial-gradient(
            ellipse at 100% 75%,
            rgba(128, 26, 190, 0.1),
            transparent 32rem
        ),
        #080912;
}

.stApp {
    background: #080912;
}

header[data-testid="stHeader"] {
    display: none;
}

footer {
    display: none;
}

.block-container {
    max-width: 100% !important;
    padding: 0 !important;
}


/* --------------------------------------------------
   DASHBOARD
-------------------------------------------------- */

.dashboard {
    width: min(100% - 40px, 1050px);
    margin: 0 auto;
    padding: 58px 0 32px;
}


/* --------------------------------------------------
   SOCIAL LINKS
-------------------------------------------------- */

.social-links {
    position: absolute;
    top: 18px;
    right: max(20px, calc((100vw - 1050px) / 2));

    z-index: 5;

    display: flex;
    gap: 10px;
}

.social-link {
    display: grid;

    width: 42px;
    height: 42px;

    place-items: center;

    border: 1px solid rgba(139, 153, 205, 0.22);
    border-radius: 13px;

    background: linear-gradient(
        145deg,
        rgba(24, 28, 48, 0.94),
        rgba(14, 15, 27, 0.96)
    );

    color: #c8d0e8;
    text-decoration: none;

    transition:
        color 180ms ease,
        border-color 180ms ease,
        transform 180ms ease;
}

.social-link img {
    width: 19px;
    height: 19px;
    display: block;
    object-fit: contain;
}

.social-link:hover {
    transform: translateY(-2px);

    border-color: rgba(39, 217, 244, 0.48);

    color: var(--cyan);
}


/* --------------------------------------------------
   HERO SECTION
-------------------------------------------------- */

.hero {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
}

.brand-logo {
    display: block;

    width: min(100%, 340px);
    height: 195px;

    object-fit: contain;

    margin-bottom: 21px;
    padding: 10px;

    border: 1px solid rgba(39, 217, 244, 0.24);
    border-radius: 22px;

    background: linear-gradient(
        145deg,
        rgba(24, 28, 48, 0.92),
        rgba(8, 9, 18, 0.98)
    );

    box-shadow:
        0 14px 38px rgba(0, 0, 0, 0.3),
        0 0 30px rgba(39, 217, 244, 0.12);
}

.eyebrow {
    margin: 0 0 13px;

    color: #a5a9c0;

    font-size: 0.75rem;
    font-weight: 700;

    letter-spacing: 0.2em;
    text-transform: uppercase;
}

.hero h1 {
    margin: 0;

    font-family: "Space Grotesk", sans-serif;

    font-size: clamp(2.4rem, 6vw, 4.2rem);
    font-weight: 600;

    letter-spacing: -0.065em;
    line-height: 1.05;

    color: #f4f5ff;
}

.hero h1 span {
    color: var(--cyan);
}

.subtitle {
    margin: 17px 0 0;

    color: var(--muted);

    font-size: 1rem;
}


/* --------------------------------------------------
   PROJECT GRID
-------------------------------------------------- */

.projects {
    display: grid;

    grid-template-columns: repeat(2, minmax(0, 1fr));

    gap: 18px;
    margin-top: 52px;
}

.project-card:last-child:nth-child(odd) {
    grid-column: 1 / -1;

    justify-self: center;

    width: calc((100% - 18px) / 2);
}


/* --------------------------------------------------
   PROJECT CARD
-------------------------------------------------- */

.project-card {
    position: relative;

    display: flex;

    min-height: 218px;

    flex-direction: column;

    overflow: hidden;

    padding: 23px 25px 21px;

    border: 1px solid rgba(139, 153, 205, 0.17);
    border-radius: 16px;

    background: linear-gradient(
        145deg,
        rgba(24, 28, 48, 0.94),
        rgba(14, 15, 27, 0.96)
    );

    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.16);

    transition:
        transform 180ms ease,
        border-color 180ms ease,
        box-shadow 180ms ease;
}

.project-card::before {
    position: absolute;

    top: 0;
    left: 25px;

    width: 52px;
    height: 2px;

    background: linear-gradient(
        90deg,
        var(--cyan),
        var(--purple)
    );

    content: "";
}

.project-card-hit-area {
    position: absolute;

    z-index: 1;

    inset: 0;
}

.project-card:hover {
    transform: translateY(-4px);

    border-color: rgba(39, 217, 244, 0.38);

    box-shadow:
        0 18px 42px rgba(2, 8, 28, 0.42),
        0 0 28px rgba(39, 217, 244, 0.06);
}


/* --------------------------------------------------
   CARD CONTENT
-------------------------------------------------- */

.card-top {
    display: flex;

    align-items: center;
    justify-content: space-between;
}

.project-number {
    color: var(--cyan);

    font-family: "Space Grotesk", sans-serif;

    font-size: 0.8rem;
    font-weight: 600;

    letter-spacing: 0.12em;
}

.card-mark {
    color: #777c96;

    font-size: 1.15rem;
}

.card-content {
    flex: 1;

    padding-top: 24px;
}

.card-content--with-image {
    display: flex;

    align-items: center;

    gap: 18px;
}

.project-image {
    display: block;

    width: 132px;
    height: 84px;

    flex: 0 0 auto;

    object-fit: contain;

    border: 1px solid rgba(39, 217, 244, 0.28);
    border-radius: 12px;

    background: rgba(8, 9, 18, 0.8);

    box-shadow:
        0 8px 22px rgba(0, 0, 0, 0.28),
        0 0 18px rgba(39, 217, 244, 0.08);
}

.card-details {
    min-width: 0;
}

.card-content h2 {
    margin: 0;

    font-family: "Space Grotesk", sans-serif;

    font-size: 1.35rem;
    font-weight: 600;

    letter-spacing: -0.035em;

    color: #f4f5ff;
}

.card-content p {
    max-width: 38ch;

    margin: 9px 0 0;

    color: var(--muted);

    font-size: 0.9rem;
    line-height: 1.55;
}


/* --------------------------------------------------
   PROJECT LINKS
-------------------------------------------------- */

.project-link {
    position: relative;

    z-index: 2;

    align-self: flex-start;

    margin-top: 20px;

    color: var(--cyan);

    font-size: 0.84rem;
    font-weight: 600;

    text-decoration: none;
}

.project-link--empty {
    color: #777c96;
    font-weight: 400;
}


/* --------------------------------------------------
   FOOTER
-------------------------------------------------- */

.footer {
    display: flex;

    align-items: center;
    justify-content: center;

    gap: 9px;

    margin-top: 34px;

    color: #777c91;

    font-size: 0.78rem;
    letter-spacing: 0.04em;
}

.status-dot {
    width: 7px;
    height: 7px;

    border-radius: 50%;

    background: #a940f6;

    box-shadow: 0 0 12px rgba(169, 64, 246, 0.8);
}


/* --------------------------------------------------
   MOBILE RESPONSIVENESS
-------------------------------------------------- */

@media (max-width: 620px) {

    .dashboard {
        width: min(100% - 32px, 440px);

        padding-top: 76px;
    }

    .social-links {
        top: 14px;
        right: 16px;
    }

    .social-link {
        width: 38px;
        height: 38px;
    }

    .brand-logo {
        height: 165px;
    }

    .projects {
        grid-template-columns: 1fr;

        gap: 14px;

        margin-top: 36px;
    }

    .project-card {
        min-height: 200px;
    }

    .project-card:last-child:nth-child(odd) {
        grid-column: auto;

        width: auto;
    }

}


/* --------------------------------------------------
   REDUCED MOTION
-------------------------------------------------- */

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {
        transition-duration: 0.01ms !important;
    }

}

"""


# --------------------------------------------------
# SOCIAL ICONS
# --------------------------------------------------

# --------------------------------------------------
# SOCIAL ICONS
# --------------------------------------------------

LINKEDIN_SVG = """
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 24 24">
    <path fill="#c8d0e8"
    d="M20.45 20.45h-3.55v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.13 1.45-2.13 2.94v5.67H9.37V9h3.41v1.56h.05c.47-.9 1.63-1.85 3.36-1.85 3.59 0 4.26 2.36 4.26 5.43v6.31ZM5.36 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12Zm1.78 13.02H3.58V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0Z"/>
</svg>
"""

GITHUB_SVG = """
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 24 24">
    <path fill="#c8d0e8"
    d="M12 .9a11.1 11.1 0 0 0-3.51 21.63c.55.1.76-.24.76-.53v-2.08c-3.1.68-3.75-1.32-3.75-1.32-.5-1.3-1.24-1.64-1.24-1.64-1.01-.69.08-.68.08-.68 1.12.08 1.71 1.15 1.71 1.15 1 1.7 2.6 1.2 3.23.92.1-.72.39-1.2.7-1.48-2.48-.28-5.09-1.24-5.09-5.51 0-1.22.44-2.22 1.15-3-.12-.28-.5-1.42.11-2.96 0 0 .94-.3 3.05 1.15a10.6 10.6 0 0 1 5.55 0c2.12-1.44 3.05-1.15 3.05-1.15.61 1.54.23 2.68.12 2.96.71.78 1.14 1.78 1.14 3.01 0 4.28-2.61 5.22-5.1 5.5.4.35.75 1.02.75 2.06V22c0 .3.2.64.77.53A11.1 11.1 0 0 0 12 .9Z"/>
</svg>
"""

LINKEDIN_ICON = (
    "data:image/svg+xml;base64,"
    + base64.b64encode(LINKEDIN_SVG.encode()).decode()
)

GITHUB_ICON = (
    "data:image/svg+xml;base64,"
    + base64.b64encode(GITHUB_SVG.encode()).decode()
)


# --------------------------------------------------
# GENERATE PROJECT CARDS
# --------------------------------------------------

cards_html = ""

for project in PROJECTS:

    name = html.escape(project["name"])
    description = html.escape(project["description"])
    number = html.escape(project["number"])

    url = html.escape(project["url"], quote=True)

    image = load_image(project["image"])

    image_alt = html.escape(
        project["image_alt"],
        quote=True
    )

    image_html = ""

    if image:

        image_html = f"""
        <img class="project-image"
             src="{image}"
             alt="{image_alt}">
        """

    if project["url"]:

        hit_area = f"""
        <a class="project-card-hit-area"
           href="{url}"
           target="_blank"
           rel="noopener noreferrer"
           aria-label="Open {name}">
        </a>
        """

        project_link = f"""
        <a class="project-link"
           href="{url}"
           target="_blank"
           rel="noopener noreferrer">
            Open project <span>→</span>
        </a>
        """

    else:

        hit_area = ""

        project_link = """
        <span class="project-link project-link--empty">
            In progress
        </span>
        """

    description_html = ""

    if description:

        description_html = f"<p>{description}</p>"

    content_class = (
        "card-content card-content--with-image"
        if image else "card-content"
    )

    cards_html += f"""

    <article class="project-card">

        {hit_area}

        <div class="card-top">

            <span class="project-number">
                {number}
            </span>

            <span class="card-mark" aria-hidden="true">
                ↗
            </span>

        </div>

        <div class="{content_class}">

            {image_html}

            <div class="card-details">

                <h2>{name}</h2>

                {description_html}

            </div>

        </div>

        {project_link}

    </article>

    """


# --------------------------------------------------
# MAIN DASHBOARD LOGO
# --------------------------------------------------

brand_logo = load_image("logo1.png")

if brand_logo:

    brand_logo_html = f"""
    <img class="brand-logo"
         src="{brand_logo}"
         alt="Blue and purple science emblem">
    """

else:

    brand_logo_html = ""


# --------------------------------------------------
# COMPLETE HTML PAGE
# --------------------------------------------------

PAGE_HTML = f"""

<style>

{CSS}

</style>

<nav class="social-links" aria-label="Social links">

    <a class="social-link"
       href="https://www.linkedin.com/in/nishant40dev"
       target="_blank"
       rel="noopener noreferrer"
       aria-label="LinkedIn profile">

       <img src="{LINKEDIN_ICON}" alt="LinkedIn">

    </a>

    <a class="social-link"
       href="https://github.com/Nishantju"
       target="_blank"
       rel="noopener noreferrer"
       aria-label="GitHub profile">

       <img src="{GITHUB_ICON}" alt="GitHub">

    </a>

</nav>

<main class="dashboard">

    <header class="hero">

        {brand_logo_html}

        <p class="eyebrow">
            A home for the things I build
        </p>

        <h1>
            Project <span>Dashboard</span>
        </h1>

        <p class="subtitle">
            Explore my projects and the ideas behind them.
        </p>

    </header>


    <section class="projects" aria-label="My projects">

        {cards_html}

    </section>


    <footer class="footer">

        <span class="status-dot" aria-hidden="true"></span>

        <span>Ideas in motion</span>

    </footer>

</main>

"""


# --------------------------------------------------
# CHECK MISSING IMAGES
# --------------------------------------------------

missing_images = [

    project["image"]
    for project in PROJECTS
    if not (ASSET_DIR / project["image"]).exists()

]

if not (ASSET_DIR / "logo1.png").exists():

    missing_images.append("logo1.png")


if missing_images:

    st.warning(
        "Some images could not be found in the assets folder: "
        + ", ".join(missing_images)
    )


# --------------------------------------------------
# RENDER WEBSITE
# --------------------------------------------------

st.html(PAGE_HTML)