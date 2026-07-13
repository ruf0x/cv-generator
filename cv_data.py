"""
cv_data.py
==========
YOUR CV CONTENT LIVES HERE.

To make a new CV (new career track, new language, updated version...):
  1. Copy an existing CVData block below (e.g. CV_DEV_EN).
  2. Give it a new variable name (e.g. CV_AI_EN...).
  3. Edit the fields.
  4. Register it in the CVS dict at the bottom.
  5. Run:  python3 build.py CV_AI_EN   (or with no args to rebuild everything)

You never need to touch cv_builder.py for this, unless you need a brand
new *kind* of section. Section ORDER is controlled per-CV via
`section_order` (see below) -- e.g. Education right after the Summary.
"""

from cv_builder import (
    CVData,
    ContactInfo,
    Entry,
    Education,
    SkillCategory,
    LanguageSkill,
    Link,
    CertGroup,
)

# ---------------------------------------------------------------------------
# Shared building blocks (reuse across CVs so you only update once)
# ---------------------------------------------------------------------------

CONTACT_EN = ContactInfo(
    first_names="Ismail Anis",
    last_name="Cherrak",
    title="Full-Stack Web Developer",  # overridden per-CV below
    location="Oran, Algeria",
    phone="+213 542280939",
    email="cherrakismail1@gmail.com",
    links=[
        Link("Portfolio", "https://portfolio-eight-rouge-21.vercel.app/"),
    ],
)

CONTACT_FR = ContactInfo(
    first_names="Ismail Anis",
    last_name="Cherrak",
    title="Développeur Web Full-Stack",  # overridden per-CV below
    location="Oran, Algérie",
    phone="+213 542280939",
    email="cherrakismail1@gmail.com",
    links=[
        Link("Portfolio", "https://portfolio-eight-rouge-21.vercel.app/"),
    ],
)

EDUCATION_EN = [
    Education(
        "Master's Degree in Computer Systems",
        "June 2026",
        "École Supérieure en Informatique (SBA)",
    ),
    Education(
        "Engineering Degree in Computer Science",
        "June 2026",
        "École Supérieure en Informatique, Sidi Bel Abbès",
    ),
]

EDUCATION_FR = [
    Education(
        "Master en Systèmes Informatiques",
        "Juin 2026",
        "École Supérieure en Informatique (SBA)",
    ),
    Education(
        "Diplôme d'Ingénieur en Informatique",
        "Juin 2026",
        "École Supérieure en Informatique, Sidi Bel Abbès",
    ),
]

LANGUAGES_EN = [
    LanguageSkill("Arabic", "Native"),
    LanguageSkill("French", "Professional Working Proficiency"),
    LanguageSkill("English", "Professional Working Proficiency"),
]

LANGUAGES_FR = [
    LanguageSkill("Arabe", "Langue maternelle"),
    LanguageSkill("Français", "Niveau professionnel"),
    LanguageSkill("Anglais", "Niveau professionnel"),
]

# Every CV in this file puts Education right after the Summary.
# Change this in one place if you ever want a different global default.
DEFAULT_ORDER = ["summary", "education", "entries", "skills", "languages"]


# ---------------------------------------------------------------------------
# CV: Full-Stack Developer — English
# ---------------------------------------------------------------------------

CV_DEV_EN = CVData(
    contact=ContactInfo(
        **{**CONTACT_EN.__dict__, "title": "Full-Stack Web Developer", "photo_path": "photo.png"}),
    section_order=DEFAULT_ORDER,
    summary=(
        "Full-Stack Web Developer with strong experience in designing, developing, "
        "and deploying scalable end-to-end web applications. Specialized in the MERN "
        "stack and Next.js, with solid expertise in Python, Java, and Docker. "
        "Experienced in working with both SQL and NoSQL databases, including MySQL, "
        "PostgreSQL, SQLite, and MongoDB, with a strong understanding of database "
        "design, optimization, and data modeling. Proven ability to deliver modern, "
        "high-performance solutions with clean architecture and user-focused design."
    ),
    education=EDUCATION_EN,
    entries=[
        Entry(
            title="State-of-the-Art Review and Comparative Study of SIEMs and AI Integration",
            date="Jun 2026",
            bullets=[
                "Conducted a comparative analysis of modern SIEM platforms, evaluating their architectures, capabilities, and operational features.",
                "Researched and assessed the integration of Artificial Intelligence and Machine Learning techniques for threat detection, alert prioritization, and automated response.",
            ],
        ),
        Entry(
            title="RFID-Based Attendance System",
            date="Mar 2025",
            bullets=[
                "Developed a full-stack attendance management system integrating RFID hardware using embedded C++ with a modern Next.js frontend.",
                "Designed and deployed a cloud-based architecture on Vercel with serverless APIs and real-time dashboards.",
            ],
        ),
        Entry(
            title="AI-Based Wazuh Alert Classifier and Analyzer Using LLMs",
            date="Jun 2026",
            bullets=[
                "Fine-tuned a Large Language Model to perform binary classification of Wazuh security alerts into true and false positives.",
                "Developed an LLM-powered analysis pipeline using one-shot prompting to identify MITRE ATT&CK techniques, generate attack summaries, and recommend remediation actions.",
            ],
        ),
        Entry(
            title="University E-Learning Platform",
            date="Mar 2024",
            bullets=[
                "Created a full-stack e-learning platform using the MERN stack.",
                "Implemented authentication, course enrollment, and content management with a responsive Tailwind CSS UI.",
            ],
        ),
        Entry(
            title="Restaurant Management Suite",
            date="Jul 2025",
            bullets=[
                "Built a complete restaurant management web application using Next.js and Supabase.",
                "Implemented dynamic menu management, order tracking, and a foundational employee management module.",
            ],
        ),
        Entry(
            title="3D Interactive Portfolio",
            date="2023",
            bullets=[
                "Designed a personal portfolio using React.js and Three.js with interactive 3D elements.",
            ],
        ),
        Entry(
            title="NetBuilder",
            date="2025",
            bullets=[
                "A CLI tool that automates network configurations for routers, switches, and access points.",
            ],
            tech_stack="Python, Shell",
            links=[Link("GitHub", "https://github.com/")],
        ),
        Entry(
            title="Microservices Event-Driven System",
            date="2025",
            bullets=[
                "A Docker-ready microservices backend with user, order, and email services using Kafka-based event communication, MongoDB persistence, idempotent consumers, retries, and integration tests.",
            ],
            tech_stack="Node.js, Express.js, MongoDB, KafkaJS, Docker Compose, Winston, Jest",
        ),
        Entry(
            title="Tech Blog",
            date="2025",
            bullets=[
                "A modern tech blog with a clean UI, dark mode support, and MDX content management.",
            ],
            tech_stack="Next.js, TailwindCSS, Shadcn UI, MDX",
            links=[
                Link("GitHub", "https://github.com/"),
                Link("Demo", "https://example.com/"),
            ],
        ),
        Entry(
            title="Dr. Smith - Medical Cabinet Landing Page",
            date="2025",
            bullets=[
                "A modern landing page for a medical cabinet, allowing users to book appointments online with an experienced doctor.",
            ],
            tech_stack="Next.js, React, TailwindCSS, Vercel",
            links=[Link("Demo", "https://example.com/")],
        ),
        Entry(
            title="Perfume E-commerce Website",
            date="2025",
            bullets=[
                "A modern responsive perfume store demo with product catalog, stock status sections, manual order form, and admin dashboard for managing products and orders.",
            ],
            tech_stack="React, TailwindCSS, TypeScript",
            links=[Link("Demo", "https://example.com/")],
        ),
        Entry(
            title="Fashion Boutique E-commerce Website",
            date="2025",
            bullets=[
                "An e-commerce website for a clothing magazine featuring a complete admin dashboard for managing products, orders, and inventory.",
            ],
            tech_stack="React, TailwindCSS, TypeScript",
            links=[Link("Demo", "https://example.com/")],
        ),
    ],
    skills=[
        SkillCategory("Frontend", "React.js, Next.js"),
        SkillCategory("Backend", "Node.js, Express.js, Flask, FastAPI"),
        SkillCategory("Programming Languages", "Python, Java, JavaScript"),
        SkillCategory("Databases", "MongoDB, SQL, SQLite, MySQL, PostgreSQL"),
        SkillCategory("Tools & DevOps",
                      "Git, GitHub, Docker, Postman, Vercel"),
        SkillCategory("Testing", "Unit Testing, Integration Testing"),
    ],
    languages=LANGUAGES_EN,
)


# ---------------------------------------------------------------------------
# CV: Full-Stack Developer — French
# ---------------------------------------------------------------------------

CV_DEV_FR = CVData(
    contact=ContactInfo(
        **{**CONTACT_FR.__dict__, "title": "Développeur Web Full-Stack"}
    ),
    section_order=DEFAULT_ORDER,
    section_titles={
        "summary": "PROFIL PROFESSIONNEL",
        "entries": "EXPÉRIENCE EN PROJETS",
        "education": "FORMATION",
        "skills": "COMPÉTENCES TECHNIQUES",
        "languages": "LANGUES",
        "certifications": "CERTIFICATIONS",
    },
    summary=(
        "Développeur Web Full-Stack disposant d'une solide expérience dans la "
        "conception, le développement et le déploiement d'applications web "
        "évolutives de bout en bout. Spécialisé dans la stack MERN et Next.js, "
        "avec une expertise solide en Python, Java et Docker. Expérimenté dans "
        "l'utilisation de bases de données SQL et NoSQL, notamment MySQL, "
        "PostgreSQL, SQLite et MongoDB, avec une bonne maîtrise de la conception, "
        "de l'optimisation et de la modélisation des données. Capacité avérée à "
        "livrer des solutions modernes et performantes, avec une architecture "
        "propre et une conception centrée sur l'utilisateur."
    ),
    education=EDUCATION_FR,
    entries=[
        Entry(
            title="Étude de l'État de l'Art et Analyse Comparative des SIEM et de l'Intégration de l'IA",
            date="Juin 2026",
            bullets=[
                "Réalisation d'une analyse comparative des plateformes SIEM modernes, évaluant leurs architectures, capacités et fonctionnalités opérationnelles.",
                "Recherche et évaluation de l'intégration des techniques d'Intelligence Artificielle et de Machine Learning pour la détection des menaces, la priorisation des alertes et la réponse automatisée.",
            ],
        ),
        Entry(
            title="Système de Présence Basé sur la RFID",
            date="Mars 2025",
            bullets=[
                "Développement d'un système de gestion de présence full-stack intégrant du matériel RFID en C++ embarqué avec une interface Next.js moderne.",
                "Conception et déploiement d'une architecture cloud sur Vercel avec des API serverless et des tableaux de bord en temps réel.",
            ],
        ),
        Entry(
            title="Classificateur et Analyseur d'Alertes Wazuh Basé sur l'IA et les LLM",
            date="Juin 2026",
            bullets=[
                "Affinage (fine-tuning) d'un grand modèle de langage (LLM) pour la classification binaire des alertes de sécurité Wazuh en vrais et faux positifs.",
                "Développement d'un pipeline d'analyse basé sur un LLM utilisant le one-shot prompting pour identifier les techniques MITRE ATT&CK, générer des résumés d'attaques et recommander des actions correctives.",
            ],
        ),
        Entry(
            title="Plateforme d'E-Learning Universitaire",
            date="Mars 2024",
            bullets=[
                "Création d'une plateforme d'e-learning full-stack utilisant la stack MERN.",
                "Implémentation de l'authentification, de l'inscription aux cours et de la gestion de contenu avec une interface Tailwind CSS responsive.",
            ],
        ),
        Entry(
            title="Suite de Gestion de Restaurant",
            date="Juil 2025",
            bullets=[
                "Développement d'une application web complète de gestion de restaurant avec Next.js et Supabase.",
                "Implémentation de la gestion dynamique des menus, du suivi des commandes et d'un module de gestion des employés.",
            ],
        ),
        Entry(
            title="Portfolio Interactif 3D",
            date="2023",
            bullets=[
                "Conception d'un portfolio personnel utilisant React.js et Three.js avec des éléments 3D interactifs.",
            ],
        ),
        Entry(
            title="NetBuilder",
            date="2025",
            bullets=[
                "Outil en ligne de commande automatisant la configuration réseau des routeurs, commutateurs et points d'accès.",
            ],
            tech_stack="Python, Shell",
            links=[Link("GitHub", "https://github.com/")],
        ),
        Entry(
            title="Système Microservices Événementiel",
            date="2025",
            bullets=[
                "Backend microservices prêt pour Docker avec services utilisateur, commande et e-mail utilisant une communication événementielle Kafka, une persistance MongoDB, des consommateurs idempotents, des tentatives automatiques et des tests d'intégration.",
            ],
            tech_stack="Node.js, Express.js, MongoDB, KafkaJS, Docker Compose, Winston, Jest",
        ),
        Entry(
            title="Tech Blog",
            date="2025",
            bullets=[
                "Blog technologique moderne avec une interface épurée, le mode sombre et une gestion de contenu MDX.",
            ],
            tech_stack="Next.js, TailwindCSS, Shadcn UI, MDX",
            links=[
                Link("GitHub", "https://github.com/"),
                Link("Démo", "https://example.com/"),
            ],
        ),
        Entry(
            title="Dr. Smith - Page de Destination d'un Cabinet Médical",
            date="2025",
            bullets=[
                "Page de destination moderne pour un cabinet médical, permettant aux utilisateurs de prendre rendez-vous en ligne avec un médecin expérimenté.",
            ],
            tech_stack="Next.js, React, TailwindCSS, Vercel",
            links=[Link("Démo", "https://example.com/")],
        ),
        Entry(
            title="Site E-commerce de Parfums",
            date="2025",
            bullets=[
                "Démo de boutique de parfums moderne et responsive avec catalogue de produits, sections de statut de stock, formulaire de commande manuel et tableau de bord administrateur.",
            ],
            tech_stack="React, TailwindCSS, TypeScript",
            links=[Link("Démo", "https://example.com/")],
        ),
        Entry(
            title="Site E-commerce de Mode",
            date="2025",
            bullets=[
                "Site e-commerce pour un magazine de mode, avec un tableau de bord administrateur complet pour la gestion des produits, commandes et stocks.",
            ],
            tech_stack="React, TailwindCSS, TypeScript",
            links=[Link("Démo", "https://example.com/")],
        ),
    ],
    skills=[
        SkillCategory("Frontend", "React.js, Next.js"),
        SkillCategory("Backend", "Node.js, Express.js, Flask, FastAPI"),
        SkillCategory("Langages de Programmation", "Python, Java, JavaScript"),
        SkillCategory("Bases de Données",
                      "MongoDB, SQL, SQLite, MySQL, PostgreSQL"),
        SkillCategory("Outils & DevOps",
                      "Git, GitHub, Docker, Postman, Vercel"),
        SkillCategory("Tests", "Tests Unitaires, Tests d'Intégration"),
    ],
    languages=LANGUAGES_FR,
)


# ---------------------------------------------------------------------------
# CV: Junior IP Network Engineer — English
# ---------------------------------------------------------------------------

CV_NETWORK_EN = CVData(
    contact=ContactInfo(
        **{**CONTACT_EN.__dict__, "title": "Junior IP Network Engineer"}
    ),
    # Certifications and Skills come before the project labs here, matching
    # the original network CV layout. Education still sits right after
    # the Summary as requested.
    section_order=[
        "summary",
        "education",
        "certifications",
        "skills",
        "entries",
        "languages",
    ],
    section_titles={
        "summary": "PROFESSIONAL SUMMARY",
        "entries": "NETWORKING PROJECTS & LABS",
        "education": "EDUCATION",
        "skills": "CORE NETWORKING SKILLS",
        "languages": "LANGUAGES",
        "certifications": "CERTIFICATIONS",
    },
    summary=(
        "Junior IP Network Engineer with a strong foundation in routing and "
        "switching and hands-on laboratory experience aligned with service "
        "provider and enterprise environments. CCNA certified with solid "
        "knowledge of CCNP Enterprise and HCIA Datacom topics, including "
        "advanced IP routing, MPLS, VPN technologies, and network "
        "troubleshooting. Highly motivated to contribute to IP backbone, NOC, "
        "and IP backoffice operations."
    ),
    education=EDUCATION_EN,
    certifications=[
        CertGroup(
            label="Certified:",
            items=["Cisco Certified Network Associate (CCNA)"],
        ),
        CertGroup(
            label="Studied (self-study / coursework, not yet certified):",
            items=[
                "CCNP Enterprise – Routing, WAN, Advanced Services (ENCOR & ENARSI)",
                "CCNP Security – Coursework",
            ],
        ),
    ],
    skills=[
        SkillCategory("Routing Protocols",
                      "OSPF, IS-IS, BGP (fundamentals), RIP"),
        SkillCategory(
            "Service Provider Technologies",
            "MPLS (architecture & fundamentals), L2/L3 VPN concepts",
        ),
        SkillCategory(
            "IP Networking",
            "TCP/IP, OSI Model, VLAN, Trunking, STP, ACLs, NAT, WAN technologies",
        ),
        SkillCategory("Tools", "Cisco Packet Tracer, Wireshark"),
        SkillCategory(
            "Systems", "Linux administration and network diagnostics"),
    ],
    entries=[
        Entry(
            title="IP Backbone & Multi-Site Network Design",
            date="Academic Project",
            bullets=[
                "Designed and implemented a multi-site IP network simulating a service provider environment.",
                "Configured dynamic routing using OSPF and studied IS-IS for backbone scalability.",
                "Implemented VLAN segmentation and inter-VLAN routing.",
                "Studied MPLS and VPN principles for secure site interconnection.",
                "Performed traffic analysis and network troubleshooting using Wireshark.",
            ],
        ),
        Entry(
            title="NetBuilder – Network Automation CLI Tool",
            date="Oct 2023 – Nov 2023",
            bullets=[
                "Designed and developed a CLI-based tool to automate and standardize network configurations for routers, switches, and access points.",
                "Automated IP addressing, VLAN assignment, and basic routing configuration to reduce manual errors and deployment time.",
                "Applied networking best practices aligned with enterprise and service provider environments.",
                "Gained hands-on experience in network automation, configuration consistency, and IP operations workflows.",
            ],
        ),
        Entry(
            title="Routing & IP Services Laboratories",
            date="Hands-on Labs",
            bullets=[
                "Configured and troubleshot DHCP, static and dynamic routing.",
                "Implemented access control using ACLs.",
                "Practiced fault isolation and routing path optimization.",
            ],
        ),
    ],
    languages=LANGUAGES_EN,
)


# ---------------------------------------------------------------------------
# CV: Ingénieur Réseaux IP Junior — French
# ---------------------------------------------------------------------------

CV_NETWORK_FR = CVData(
    contact=ContactInfo(
        **{**CONTACT_FR.__dict__, "title": "Ingénieur Réseaux IP Junior"}
    ),
    section_order=[
        "summary",
        "education",
        "certifications",
        "skills",
        "entries",
        "languages",
    ],
    section_titles={
        "summary": "PROFIL PROFESSIONNEL",
        "entries": "PROJETS ET LABORATOIRES RÉSEAUX",
        "education": "FORMATION",
        "skills": "COMPÉTENCES RÉSEAUX FONDAMENTALES",
        "languages": "LANGUES",
        "certifications": "CERTIFICATIONS",
    },
    summary=(
        "Ingénieur Réseaux IP junior disposant de solides bases en routage et "
        "commutation, ainsi que d'une expérience pratique en laboratoire "
        "alignée sur les environnements opérateurs (service provider) et "
        "entreprise. Certifié CCNA, avec une bonne connaissance des sujets "
        "CCNP Enterprise et HCIA Datacom, incluant le routage IP avancé, MPLS, "
        "les technologies VPN et le dépannage réseau. Très motivé pour "
        "contribuer aux opérations de backbone IP, de NOC et de backoffice IP."
    ),
    education=EDUCATION_FR,
    certifications=[
        CertGroup(
            label="Certifié :",
            items=["Cisco Certified Network Associate (CCNA)"],
        ),
        CertGroup(
            label="Étudié (auto-formation / coursework, non certifié à ce jour) :",
            items=[
                "CCNP Enterprise – Routage, WAN, Services avancés (ENCOR & ENARSI)",
                "CCNP Security – Coursework",
            ],
        ),
    ],
    skills=[
        SkillCategory("Protocoles de routage",
                      "OSPF, IS-IS, BGP (fondamentaux), RIP"),
        SkillCategory(
            "Technologies opérateur",
            "MPLS (architecture et fondamentaux), concepts VPN L2/L3",
        ),
        SkillCategory(
            "Réseaux IP",
            "TCP/IP, modèle OSI, VLAN, Trunking, STP, ACL, NAT, technologies WAN",
        ),
        SkillCategory("Outils", "Cisco Packet Tracer, Wireshark"),
        SkillCategory("Systèmes", "Administration Linux et diagnostic réseau"),
    ],
    entries=[
        Entry(
            title="Conception de réseau IP Backbone multi-sites",
            date="Projet académique",
            bullets=[
                "Conception et mise en œuvre d'un réseau IP multi-sites simulant un environnement opérateur.",
                "Configuration du routage dynamique avec OSPF et étude d'IS-IS pour la scalabilité du backbone.",
                "Mise en place de la segmentation VLAN et du routage inter-VLAN.",
                "Étude des principes MPLS et VPN pour l'interconnexion sécurisée des sites.",
                "Analyse de trafic et dépannage réseau à l'aide de Wireshark.",
            ],
        ),
        Entry(
            title="NetBuilder – Outil CLI d'automatisation réseau",
            date="Oct 2023 – Nov 2023",
            bullets=[
                "Conception et développement d'un outil en ligne de commande pour automatiser et standardiser la configuration des routeurs, commutateurs et points d'accès.",
                "Automatisation de l'adressage IP, de l'attribution des VLAN et de la configuration de routage de base afin de réduire les erreurs manuelles et le temps de déploiement.",
                "Application des bonnes pratiques réseau alignées sur les environnements entreprise et opérateur.",
                "Acquisition d'une expérience pratique en automatisation réseau, cohérence de configuration et workflows d'exploitation IP.",
            ],
        ),
        Entry(
            title="Laboratoires de routage et services IP",
            date="Travaux pratiques",
            bullets=[
                "Configuration et dépannage du DHCP, du routage statique et dynamique.",
                "Mise en place du contrôle d'accès via des ACL.",
                "Pratique de l'isolation des pannes et de l'optimisation des chemins de routage.",
            ],
        ),
    ],
    languages=LANGUAGES_FR,
)


# ---------------------------------------------------------------------------
# Registry — add every new CVData object here so build.py can find it
# ---------------------------------------------------------------------------

CVS = {
    "CV_DEV_EN": CV_DEV_EN,
    "CV_DEV_FR": CV_DEV_FR,
    "CV_NETWORK_EN": CV_NETWORK_EN,
    "CV_NETWORK_FR": CV_NETWORK_FR,
}
