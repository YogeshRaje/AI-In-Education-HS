# -*- coding: utf-8 -*-
"""
Knowledge Base for SB4HSS FY26-27 PBL for BEd and Teacher
Extracted from: SB4HSS FY26-27  PBL for BEd and Teacher.xlsx
Contains all structured data about AI use-cases, workshop ideas, and virtual sessions
for high school teachers.
"""

# ─────────────────────────────────────────────────────────────────────────────
# SHEET 1 - Broad Framework
# ─────────────────────────────────────────────────────────────────────────────
BROAD_FRAMEWORK = [
    {
        "component": "1. SkillsBuild Self-Paced Learning",
        "covers": (
            "Recommended IBM SkillsBuild credentials:\n"
            "1. AI Literacy\n"
            "2. Getting Started with Generative AI\n"
            "3. Generative AI Essentials: Using LLMs to Work with Data\n"
            "4. Cybersecurity Fundamentals\n"
            "5. Enterprise Design Thinking Practitioner\n"
            "6. Team Essentials for Designing AI Solutions\n"
            "7. Digital Literacy"
        ),
        "duration": "Approx. 7-15+ hours (depending on credential mix)",
        "benefit": (
            "Teachers earn IBM SkillsBuild digital credentials that are "
            "industry-aligned, globally recognised, and belong to the teacher."
        ),
    },
    {
        "component": "2. One-Day Physical Workshop",
        "covers": (
            "Three practical thrust areas:\n"
            "A. Platform & infrastructure readiness: laptop/smartphone, internet, "
            "email, SkillsBuild login, QR codes, projector, browser readiness.\n"
            "B. Mobile-friendly teacher productivity: lesson plans, worksheets, quizzes, "
            "bilingual explanations, parent messages, reports, simple prompts.\n"
            "C. Classroom & ATL integration: AI for project ideas, ATL Marathon problem "
            "statements, assessment rubrics, student feedback, classroom planning."
        ),
        "duration": "Approx. 6 hours",
        "benefit": (
            "Teachers are introduced to the SkillsBuild platform, participate in hands-on "
            "AI activities, and receive a workshop participation certificate."
        ),
    },
    {
        "component": "3. Post-Workshop Virtual Sessions",
        "covers": (
            "Six follow-up training topics:\n"
            "1. GenAI for lesson planning, worksheets, and bilingual support\n"
            "2. Prompting for teacher productivity\n"
            "3. AI for ATL project ideation and problem framing\n"
            "4. Responsible AI, bias, misinformation, and student safety\n"
            "5. Cyber safety for teachers using smartphones, WhatsApp, Google Forms\n"
            "6. AI-assisted student project documentation and presentations"
        ),
        "duration": "Approx 6 hours (3 sessions x 2 hours)",
        "benefit": (
            "Teachers receive continued support to apply AI in classrooms and ATL projects. "
            "A completion certificate is issued on finishing required SkillsBuild credential, "
            "workshop, and virtual sessions."
        ),
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# SHEET 2 - Workshop Hands-on Ideas (20 scenarios)
# ─────────────────────────────────────────────────────────────────────────────
WORKSHOP_SCENARIOS = [
    {
        "rank": 1, "scenario": "Lesson planning",
        "how_ai_helps": "Converts syllabus topics into structured lesson plans with objectives, activities, examples, questions, and homework.",
        "example": 'A Class 8 science teacher asks AI: "Create a 40-minute lesson plan on force and pressure using low-cost classroom examples from rural India."',
        "device": "Laptop ideal, smartphone workable",
    },
    {
        "rank": 2, "scenario": "Worksheet and question paper creation",
        "how_ai_helps": "Generates MCQs, short answers, long answers, HOTS questions, case-based questions, and answer keys.",
        "example": "A teacher creates three difficulty levels for fractions: remedial, standard, and advanced.",
        "device": "Smartphone very useful",
    },
    {
        "rank": 3, "scenario": "Explaining difficult concepts simply",
        "how_ai_helps": "Converts textbook-heavy explanations into simple, age-appropriate language with analogies.",
        "example": '"Explain photosynthesis to Class 6 students using the example of a kitchen."',
        "device": "Smartphone useful",
    },
    {
        "rank": 4, "scenario": "Differentiated learning support",
        "how_ai_helps": "Creates separate materials for slow learners, average learners, and advanced learners.",
        "example": "For the same chapter, AI generates a basic recap sheet, practice questions, and a challenge activity.",
        "device": "Laptop ideal",
    },
    {
        "rank": 5, "scenario": "Translation and bilingual teaching support",
        "how_ai_helps": "Helps teachers explain English-medium content in Hindi, Marathi, Tamil, Telugu, Bengali, Assamese, Odia, etc.",
        "example": 'A teacher asks AI to explain "evaporation" in simple Hindi with English keywords retained.',
        "device": "Smartphone very useful",
    },
    {
        "rank": 6, "scenario": "Reducing administrative writing",
        "how_ai_helps": "Drafts circulars, parent messages, meeting notes, activity reports, event summaries, and monthly updates.",
        "example": "After a science exhibition, the teacher generates a short report for the principal and a WhatsApp message for parents.",
        "device": "Smartphone very useful",
    },
    {
        "rank": 7, "scenario": "Assessment feedback",
        "how_ai_helps": "Helps create feedback comments for student work based on rubrics.",
        "example": '"Give constructive feedback for a student\'s model on rainwater harvesting: good idea, weak explanation, needs clearer diagram."',
        "device": "Laptop ideal",
    },
    {
        "rank": 8, "scenario": "Remedial teaching plans",
        "how_ai_helps": "Creates quick revision plans based on common learning gaps.",
        "example": "If students performed poorly in algebraic expressions, AI creates a 3-day remedial plan with examples and practice.",
        "device": "Laptop or smartphone",
    },
    {
        "rank": 9, "scenario": "Activity-based learning ideas",
        "how_ai_helps": "Suggests low-cost classroom activities, group work, experiments, role plays, and peer-learning tasks.",
        "example": '"Suggest a no-lab experiment to teach air pressure using a glass, paper, and water."',
        "device": "Smartphone useful",
    },
    {
        "rank": 10, "scenario": "ATL / innovation project mentoring",
        "how_ai_helps": "Helps teachers guide students from problem identification to prototype, user research, presentation, and impact statement.",
        "example": "Students working on a smart dustbin idea can be guided to define user need, feasibility, materials, and presentation flow.",
        "device": "Laptop ideal",
    },
    {
        "rank": 11, "scenario": "Creating rubrics",
        "how_ai_helps": "Generates evaluation rubrics for projects, presentations, homework, lab work, and group activities.",
        "example": '"Create a 20-mark rubric for a Class 9 group project on water conservation."',
        "device": "Smartphone workable",
    },
    {
        "rank": 12, "scenario": "Parent communication",
        "how_ai_helps": "Helps write polite, constructive, non-judgmental messages to parents.",
        "example": '"Draft a parent message saying the child is bright but needs regular homework practice."',
        "device": "Smartphone very useful",
    },
    {
        "rank": 13, "scenario": "Inclusive education support",
        "how_ai_helps": "Creates simplified notes, visual explanations, step-by-step instructions, and alternative formats.",
        "example": "A teacher asks for a simpler version of a history chapter for a student with low reading confidence.",
        "device": "Laptop ideal",
    },
    {
        "rank": 14, "scenario": "Classroom management support",
        "how_ai_helps": "Suggests strategies for group work, attention management, seating plans, and engagement.",
        "example": '"How do I manage a mixed-ability Class 7 section of 55 students during a group activity?"',
        "device": "Smartphone useful",
    },
    {
        "rank": 15, "scenario": "Teacher self-learning",
        "how_ai_helps": "Acts as a personal tutor for teachers to learn new concepts, AI, digital tools, or subject updates.",
        "example": 'A mathematics teacher asks AI to explain "computational thinking" before introducing it to students.',
        "device": "Smartphone useful",
    },
    {
        "rank": 16, "scenario": "Presentation and teaching aid creation",
        "how_ai_helps": "Helps structure PPTs, posters, charts, flashcards, and blackboard plans.",
        "example": '"Create a 5-slide outline on cyber safety for Class 8 students."',
        "device": "Laptop ideal",
    },
    {
        "rank": 17, "scenario": "Quiz and gamification ideas",
        "how_ai_helps": "Creates classroom quiz formats, team games, rapid-fire rounds, and exit tickets.",
        "example": 'A social science teacher creates a "Kaun Banega Champion" quiz on the Indian Constitution.',
        "device": "Smartphone useful",
    },
    {
        "rank": 18, "scenario": "Student project documentation",
        "how_ai_helps": "Helps students and teachers convert rough project ideas into problem statements, objectives, methodology, and expected impact.",
        "example": "For an ATL project, AI helps draft the project abstract and presentation script.",
        "device": "Laptop ideal",
    },
    {
        "rank": 19, "scenario": "Data interpretation",
        "how_ai_helps": "Helps teachers understand attendance, marks, participation, and learning gaps from simple tables.",
        "example": '"From this marks list, identify students who need remedial support."',
        "device": "Laptop better",
    },
    {
        "rank": 20, "scenario": "Professional communication and applications",
        "how_ai_helps": "Helps teachers prepare bios, event notes, proposals, nominations, and recognition write-ups.",
        "example": '"Draft a nomination note for a teacher who mentored students for ATL Marathon."',
        "device": "Smartphone workable",
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# SHEET 3 - Virtual Session Ideas (6 topics)
# ─────────────────────────────────────────────────────────────────────────────
VIRTUAL_SESSIONS = [
    {
        "priority": 1,
        "topic": "Using GenAI for Lesson Planning, Worksheets, and Bilingual Classroom Support",
        "duration_min": 60,
        "why_matters": (
            "Teachers can use AI to quickly create lesson plans, worksheets, remedial material, "
            "exit tickets, and bilingual explanations in Hindi/regional languages. Highest daily "
            "productivity use case especially for large classes and mixed learning levels."
        ),
        "credentials": "AI Literacy, Getting Started with Generative AI, Digital Literacy",
    },
    {
        "priority": 2,
        "topic": "Prompting for Teacher Productivity: From First Draft to Classroom-Ready Output",
        "duration_min": 60,
        "why_matters": (
            "Teachers need to learn how to ask better questions, give context, specify grade level, "
            "language, duration, difficulty, and output format. Covers prompt templates for lesson "
            "plans, quizzes, parent messages, activity reports, and ATL project notes."
        ),
        "credentials": "Getting Started with Generative AI, Generative AI Essentials: Using LLMs to Work with Data",
    },
    {
        "priority": 3,
        "topic": "AI for ATL Project Ideation and Problem Framing",
        "duration_min": 75,
        "why_matters": (
            "ATL Marathon-style innovation requires students to identify problems, research users, "
            "ideate, prototype, and present. Teachers can use GenAI to help students convert local "
            "community problems into sharper problem statements and solution ideas."
        ),
        "credentials": "Enterprise Design Thinking Practitioner, Team Essentials for Designing AI Solutions, AI Literacy",
    },
    {
        "priority": 4,
        "topic": "Responsible AI, Bias, Misinformation, and Student Safety",
        "duration_min": 60,
        "why_matters": (
            "Teachers must understand that AI outputs can be wrong, biased, or unsafe. Critical "
            "when using AI for student work, assessments, translations, and project mentoring. "
            "Includes how to verify AI output, what not to upload, and ethical AI use."
        ),
        "credentials": "AI Literacy, Team Essentials for Designing AI Solutions, Cybersecurity Fundamentals",
    },
    {
        "priority": 5,
        "topic": "Cyber Safety for Teachers Using Smartphones, WhatsApp, Google Forms, and School Data",
        "duration_min": 60,
        "why_matters": (
            "In the Indian school context, teachers manage student data through phones, WhatsApp "
            "groups, Google Forms, email, and shared drives. Covers phishing, OTP fraud, unsafe links, "
            "password hygiene, student data privacy, and safe use of AI tools."
        ),
        "credentials": "Cybersecurity Fundamentals, Digital Literacy",
    },
    {
        "priority": 6,
        "topic": "AI-Assisted Student Project Documentation and Presentation Skills",
        "duration_min": 45,
        "why_matters": (
            "Teachers can help students prepare project abstracts, user personas, prototype descriptions, "
            "pitch decks, demo scripts, and impact statements. Especially useful for ATL showcases, "
            "school exhibitions, innovation challenges, and community problem-solving projects."
        ),
        "credentials": "Enterprise Design Thinking Practitioner, Team Essentials for Designing AI Solutions, Getting Started with Generative AI",
    },
]


def get_knowledge_base_summary() -> str:
    """Returns a concise text summary of the entire knowledge base for use as AI context."""
    lines = []
    lines.append("=== SB4HSS FY26-27 PBL Knowledge Base: AI for High School Teachers ===\n")

    lines.append("--- BROAD FRAMEWORK ---")
    for item in BROAD_FRAMEWORK:
        lines.append(f"\n{item['component']} ({item['duration']})")
        lines.append(f"Covers: {item['covers']}")
        lines.append(f"Benefit: {item['benefit']}")

    lines.append("\n--- 20 AI USE-CASE SCENARIOS FOR TEACHERS ---")
    for s in WORKSHOP_SCENARIOS:
        lines.append(f"\n{s['rank']}. {s['scenario']} [{s['device']}]")
        lines.append(f"   How AI helps: {s['how_ai_helps']}")
        lines.append(f"   Example: {s['example']}")

    lines.append("\n--- 6 VIRTUAL TRAINING SESSION TOPICS ---")
    for v in VIRTUAL_SESSIONS:
        lines.append(f"\n{v['priority']}. {v['topic']} ({v['duration_min']} min)")
        lines.append(f"   Why it matters: {v['why_matters']}")
        lines.append(f"   Linked credentials: {v['credentials']}")

    return "\n".join(lines)
