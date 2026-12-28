# Portföljassistenten

Portföljassistenten är ett GPT-projekt för analys och beslutsstöd kring fondportföljer, med första versionen inriktad på fonder som kan köpas av privatkund via Swedbank ISK.

Projektet är byggt med en plattformsneutral kärna. Swedbank behandlas som den första fondplattformen/provider och ska kunna kompletteras med fler banker och fondplattformar senare utan att kärnmodellen behöver skrivas om.

## Huvudfunktioner

- analysera en befintlig fondportfölj och föreslå begränsade justeringar,
- föreslå en ny portfölj utifrån risk och placeringshorisont,
- hitta och jämföra fonder inom en viss kategori,
- hitta lämpliga ersättare för en befintlig fond,
- använda en aktuell uppladdad investeringsstrategi som taktisk signal,
- analysera faktisk exponering mot tillgångsslag och geografiska regioner.

Se `PROJECT.md` för projektkontraktet och `docs/development-plan.md` för utvecklingsplanen.


## Utvecklingsstatus – 1.1.0

De 18 ursprungliga utvecklingsstegen är slutförda. Migrerad till GPT-byggarens byggmotor 1.7.1 med sex jämställda distributioner: ChatGPT Chat, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin. Custom GPT är ett historiskt mål och byggs inte längre.

Canonical instruktion och alla ursprungliga domänmoduler är bevarade. En sammanhållen Skill täcker samtliga fyra användarscenarier; inga nya externa runtimeverktyg krävs. Python-modulerna är referensimplementationer i källprojektet, inte obligatoriska runtimeverktyg.

Se [migrationsrapporten](docs/migration-1.1.0.md) och [release readiness](docs/release-readiness.md). Värdmiljön måste stödja aktuell webbresearch och filinläsning; paketering är inte bevis på live-paritet.

## Bygg och verifiera

Med Python 3.12 och `pyyaml jsonschema pytest`:

```bash
export PYTHONDONTWRITEBYTECODE=1
python scripts/lint_gpt_project.py --project-root .
python scripts/validate_model_robustness.py --project-root .
python scripts/project_hygiene.py --project-root . --mode final
python -m pytest -q -p no:cacheprovider
python scripts/build_distributions.py --project-root . --version 1.1.0
python scripts/validate_distributions.py --project-root .
python scripts/release_readiness.py --project-root . --version 1.1.0 --check
```

GitHub Release-taggen styr releaseversionen. Byggmotorns originalfiler från 1.7.1 finns versionsbundna i källträdet; ingen hämtning av latest/main behövs.
