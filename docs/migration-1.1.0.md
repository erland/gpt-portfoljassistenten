# Migration 1.1.0

Källa: erland/gpt-portfoljassistenten, v1.0.0, commit 6a95919. Byggstandard: GPT-byggaren 1.7.1 (installerad originalmotor med godkänt självtest, 63 källfiler SHA-256 och sex smoke builds).

| Steg | Bedömning |
|---|---|
| Inventering | 161 versionshanterade ursprungsfiler; 91 baslinjetester passerade. |
| Projektmodell | En sammanhållen Skill: fyra närliggande arbetslägen delar risk-, allokerings-, käll- och matematikgates. Ingen uppdelning eller beteendeförlust. |
| Motor | Originalmotor från 1.7.1 installerad. Inget separat Portföljassistenten Engine ZIP: de sex domänmodulerna är referensimplementationer, inte obligatoriska runtimeverktyg. |
| Distributioner | Chat, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin. Custom GPT utfasad; gamla källfiler och validatorer kvar som historik. |
| Dokumentation och filhygien | README, PROJECT, STATUS, plan, status-YAML, CI/release, validerare och paritetsrapport uppdaterade. Inga ursprungliga källfiler raderade. |
| Slutverifiering | Lokal bygg-, test-, kontrakts- och paketvalidering. Hosttest och GitHub CI återstår. |

## Spårbarhet

Hela `assistant/instructions.md` är oförändrad; alla rubriker och regler projiceras från samma källa till samtliga sex mål. De tio Knowledge-dokumenten, domänscheman, 14 evals, fixtures och sex domänmoduler i `scripts/lib/` är bevarade. Ursprungliga tester för Custom GPT avser historiskt distributionsformat och bevaras; inga Custom GPT-paket genereras. Modellrobusthetsvalidatorn behåller projektspecifika 14-eval- och scenariokrav och får nya byggflaggor.

## Drift och begränsningar

Webbresearch är ett kritiskt krav; om aktuell fonddata inte kan hämtas ska den inte fabriceras. Filåtkomst och webb måste provas i varje host. Paketering är inte bevis på funktionell live-paritet. Projektets lokala beräkningsmoduler har inte gjorts om till nya verktyg eller obligatoriska beroenden. Ingen ändring av riskprofiler, strategisk/taktisk logik eller fondurval.

## Nästa steg

Granska den migrerade källan i GitHub, kör CI och publicera manuell release v1.1.0 när kontrollerna passerar. Prova fondflöden i respektive värdmiljö.
