from django.db import migrations

PLEDGES = [
    ("edu", "Free education, as Kibaki introduced it",
     "He says his first priority as president would be making sure children can truly get free education."),
    ("health", "Hospitals with medicine",
     "He has pledged to restore the health system so that public hospitals have drugs. In January 2026 he also said he would scrap the Social Health Authority."),
    ("house", "Scrap the Housing Levy and refund it",
     "He has promised to abolish the 1.5% Affordable Housing Levy and give the houses already built to county governments, which would rent them out to repay the workers who were charged the levy."),
    ("pay", "Cushion the payslip",
     "He has called for the PAYE tax bands to be reviewed and for deductions on workers’ take-home pay to be eased."),
    ("debt", "Tackle national debt",
     "He has made public debt a central campaign issue, saying the country is close to broke with debt of about Sh12 trillion."),
    ("sec", "Restore security",
     "He has pledged to break up the criminal gangs operating in Nairobi and to restore security across the country."),
    ("farm", "Back farmers",
     "He has promised to raise agricultural productivity, as part of a wider programme of reforms to health, education and security."),
]

MILESTONES = [
    ("1965", "Born in Hiriga, Mathira, Nyeri", False),
    ("1988", "Graduates from the University of Nairobi", False),
    ("1990s", "District officer in the provincial administration", False),
    ("2001–06", "Personal assistant to Uhuru Kenyatta", False),
    ("2017", "Elected MP for Mathira", True),
    ("2022", "Elected Deputy President", True),
    ("2024", "Impeached by Parliament", False),
    ("May 2025", "Unveils the DCP", False),
    ("Sep 2025", "Declares his run for president", True),
    ("Jul 2026", "DCP wins the Ol Kalou by-election", False),
]

STEPS = [
    ("Now", "Opposition parties mobilise and register voters", True),
    ("Early 2027", "Opposition agrees how to choose its candidate", False),
    ("By ~March 2027", "Single flag bearer named", False),
    ("10 Aug 2027", "General election", False),
]


def seed(apps, schema_editor):
    Pledge = apps.get_model("campaign", "Pledge")
    Milestone = apps.get_model("campaign", "Milestone")
    RoadStep = apps.get_model("campaign", "RoadStep")
    for i, (icon, title, summary) in enumerate(PLEDGES):
        Pledge.objects.create(icon=icon, title=title, summary=summary, order=i)
    for i, (when, text, hl) in enumerate(MILESTONES):
        Milestone.objects.create(when=when, text=text, highlight=hl, order=i)
    for i, (when, text, cur) in enumerate(STEPS):
        RoadStep.objects.create(when=when, text=text, current=cur, order=i)


def unseed(apps, schema_editor):
    for name in ("Pledge", "Milestone", "RoadStep"):
        apps.get_model("campaign", name).objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("campaign", "0001_initial")]
    operations = [migrations.RunPython(seed, unseed)]
