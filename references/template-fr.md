# Modèle de rapport en français（Modèle A · rapport sur une seule entreprise）

> À utiliser quand l'utilisateur pose sa question en français ou demande « en langue locale ». La structure et les champs sont identiques au modèle chinois (`SKILL.md`). Les titres sont fixes (`scripts/scorecard.py` note le rapport avec ces titres).

```
# [Raison sociale] · Rapport d'information sur l'entreprise

> Date de recherche : YYYY-MM-DD | Sources principales : annuaire-entreprises.data.gouv.fr / INPI (RNE) / Infogreffe / BODACC / France Travail / Welcome to the Jungle / Glassdoor FR
> Fiabilité : A Fiable / B Plutôt fiable / C À vérifier / D Risque élevé (score xx/100)
> Confiance des données : Élevée (plusieurs sources concordantes) / Moyenne (source unique partielle) / Faible (lacunes nombreuses)
> Profil du demandeur : étudiant en 1re année / poste visé : stage en embarqué (ne jamais écrire le vrai nom)

## 0. Conclusion (l'essentiel d'abord)
- Quel type d'entreprise : ...
- Faut-il postuler : ... (d'après la fiabilité et la qualité des offres)
- 1 à 3 points à vérifier avant de signer : ...

## Vérification des sources locales
> Indiquer explicitement si les sources officielles locales ont pu être consultées. Sinon, préciser la raison et l'impact sur la conclusion (voir `references/countries.md`, section 3).

| Source locale | Statut | Explication (ce qui a été obtenu / pourquoi c'est indisponible / source de remplacement) |
|---|---|---|
| Annuaire des entreprises (data.gouv) / INPI RNE | Obtenue / Partielle / Non obtenue | (ex. SIREN xxx, siège xxx, 2026-12-25) |
| Infogreffe / BODACC | Obtenue / Partielle / Non obtenue | ... |
| France Travail / Welcome to the Jungle / site carrières | Obtenue / Partielle / Non obtenue | ... |
| Glassdoor FR / Indeed avis | Obtenue / Partielle / Non obtenue | ... |

## 1. Informations sur l'entreprise
| Champ | Contenu | Source |
|---|---|---|
| Nom de l'entreprise (raison sociale) | | annuaire-entreprises.data.gouv.fr, YYYY-MM-DD |
| Ancien nom / marque | | |
| Fondée | | |
| Capital social | | |
| Cotée | (non cotée / Euronext xxx) | |
| Représentant légal / président | | |
| Adresse | siège : / bureaux : | |
| Effectif | (préciser la source : comptes annuels / site officiel / annonce) | |

## 2. Vérification de la crédibilité（cœur du rapport）
> Chaque « observation » doit citer sa source (ex. `Effectif 86 (Source : comptes annuels, 2026-06-30)`). Pas de source → écrire « non trouvé ».

| Critère | Observation | Note |
|---|---|---|
| Cohérence de l'immatriculation (nom, adresse, dirigeant) | (Source : ..., YYYY-MM-DD) | |
| Effectif vs taille annoncée | (Source : ..., YYYY-MM-DD) | |
| Capital social / ancienneté | (Source : ..., YYYY-MM-DD) | |
| Type d'adresse (siège / domiciliation) | (Source : ..., YYYY-MM-DD) | |
| Employeur recruteur = entité immatriculée ? | (Source : ..., YYYY-MM-DD) | |
| Contentieux / sanctions / procédures | (Source : ..., YYYY-MM-DD) | |
| Réputation (heures sup., salaires impayés, stage non rémunéré) | (Source : Glassdoor FR / Indeed avis, YYYY-MM-DD) | |
| **Total / Niveau** | | **xx/100 — A/B/C/D** |

**Signaux d'alerte (red flags)** (citer la source pour chacun, sinon « aucun ») :
- ...

**À vérifier davantage** :
- ...

## 3. Financement
- Étape actuelle : ... (dernier tour YYYY-MM, investisseurs : ..., source : ...)
- Historique résumé : ... (si société non cotée sans données : « non communiqué »)

## 4. Actionnariat
- Société mère / groupe (principal) : ... (Source : comptes annuels / RNE)
- Filiales / participations (principales, %) : ...

## 5. Postes ouverts
> Fenêtre : 1–3 derniers mois | Sources : site carrières / France Travail / Welcome to the Jungle / Apec / JobTeaser | Les 3 catégories sont obligatoires | Chaque poste a « Publié » et « Éligibilité ».

### Jeunes diplômés (campus)
- Poste 1 : lieu / salaire / diplôme / Publié : YYYY-MM-DD ou « Non précisé (ouvert au 2026-12-25) » / Source : ... — missions + Éligibilité : (1re année acceptée ? master requis ?)

### Stage
- Poste 1 : ...

### CDI / postes expérimentés
- Poste 1 : ... (pour un étudiant : 1–2 postes représentatifs avec « X ans d'expérience requis — pas pour débutants »)

## 6. Questions d'entretien
- Questions générales (≥ 3) : présentation / pourquoi cette entreprise / projet professionnel / questions à poser
- Questions techniques : ... (Source : Glassdoor FR / témoignages, échantillon limité)

## 7. Horaires et avantages
- Horaires : ... (durée, heures sup., télétravail, RTT)
- Avantages : ... (mutuelle, primes, tickets restaurant, formation)
- Séparer « annoncé dans l'offre » et « retours salariés » (préciser « expériences individuelles variables »).

## 8. (Optionnel) Votre adéquation / conseils CV
- Mots-clés qui matchent / lacunes / suggestion de réorganisation

## Avertissement
Étude fondée sur des sources publiques, données susceptibles d'être obsolètes. Les informations d'immatriculation font foi auprès de l'INPI / Infogreffe / annuaire-entreprises.data.gouv.fr. Salaires et offres selon le contrat réel. Le niveau de fiabilité est une estimation, pas une qualification juridique.
```

## Règles fixes

1. **Langue** : suivre la langue de la question (question en français → rapport en français). Si la question n'est pas en français et que l'utilisateur ne demande pas la langue locale : rapport dans la langue de la question + « aperçu en langue locale » de 10–15 lignes.
2. **Chiffres, URL, identifiants d'offre : uniquement issus de la recherche réelle.** Sinon « nom du site + titre » avec « source non vérifiée ». Ne jamais inventer de liens ni d'ID.
3. **Dates** : `YYYY-MM-DD` ; mois seul → `YYYY-MM` ; pas de date → « Non précisé (ouvert au YYYY-MM-DD) ».
4. **Les 3 catégories (Jeunes diplômés / Stage / CDI) doivent figurer**. Si vide : « Aucun poste récent trouvé (vérifié : ...) ».
5. **Chaque poste a une « Éligibilité »** (année d'étude, diplôme, droit de travail / visa, années d'expérience). « Non éligible » est aussi une réponse.
6. **Questions générales ≥ 3** même avec peu de retours.
7. **Ne jamais écrire le vrai nom de l'utilisateur.**
8. **Priorité aux sources locales** (annuaire-entreprises.data.gouv.fr, INPI RNE, Infogreffe, BODACC, France Travail, Welcome to the Jungle, Glassdoor FR). Si indisponible → expliquer dans « Vérification des sources locales ».
9. `scripts/scorecard.py` reconnaît cette structure et note le rapport sur 100 (seuil 70).
