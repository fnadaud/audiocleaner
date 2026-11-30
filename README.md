# Audiocleaner

Audiocleaner est un outil en ligne de commande qui traite des fichiers bruts `.wav` pour générer des fichiers `.mp3` finalisés. Il applique une chaîne de traitement « studio » (réduction de bruit, égaliseur, compression, de-esser, limiteur, normalisation LUFS) configurée via des profils YAML, pour une voix agréable en podcast ou en histoire pour enfants. Tout tourne sans IA, en quelques secondes.

## Fonctionnalités

* **Voix nettoyée :** réduction du souffle, égaliseur voix, compression, atténuation des « s » sifflants et des bruits entre les phrases.
* **Volume prêt à publier :** normalisation LUFS (ex. : -16 LUFS pour un podcast) et limiteur : le fichier ne sature jamais.
* **Ambiance :** fond sonore (ex. : forêt) mixé sous la voix, qui baisse automatiquement quand la voix parle.
* **Conversion :** Prend un fichier `.wav` en entrée et exporte un `.mp3`.
* **Profils YAML :** Configuration de la chaîne d'effets via des fichiers YAML. Le projet inclut 3 profils prédéfinis.

## Utilisation

L'outil s'exécute via [uv](https://github.com/astral-sh/uv).

Pour traiter un fichier audio :

```bash
uv run audiocleaner clean test.wav
```

Le programme applique le profil `child_story` et crée `test_cleaned.mp3` à côté du fichier d'origine.

Options utiles :

```bash
# Plusieurs fichiers d'un coup, sortie dans un dossier
uv run audiocleaner clean data/input/*.wav -o data/output

# Choisir un profil par son nom, ou par le chemin d'un fichier YAML
uv run audiocleaner clean test.wav -p podcast
uv run audiocleaner clean test.wav -p mon_profil.yaml

# Lister les profils disponibles
uv run audiocleaner profiles
```

Les effets sont appliqués dans l'ordre où ils apparaissent dans le profil. Les fichiers mono et stéréo sont acceptés, à n'importe quelle fréquence d'échantillonnage.

## Configuration

Les profils YAML se trouvent dans `profiles/`. Chaque effet de la section `effects` est appliqué dans l'ordre du fichier ; `enabled: false` le désactive. Les options non précisées gardent leur valeur par défaut. Voici le profil `child_story` :

```yaml
name: child_story

effects:
  high_pass:
    cutoff_hz: 80
  noise_reduction:
    strength: 0.8
  leveler:
    target_lufs: -23
  mouth_clicks:
    enabled: false
  eq:
    mud_db: -2
    presence_db: 1.5
    air_db: 1
  compressor:
    threshold_db: -24
    ratio: 2.5
    makeup_db: 3
  de_esser:
    threshold_db: -33
  expander:
    threshold_db: -45
    ratio: 2
  ambience:
    theme: forest
    volume_db: -20
    duck_db: 6
  loudness:
    target_lufs: -18
  limiter:
    threshold_db: -1.5
```

### Effets disponibles

| Effet | Rôle | Options (valeur par défaut) |
| --- | --- | --- |
| **high_pass** | Coupe les graves sous le seuil (grondements, bruits de manipulation). | `cutoff_hz` (80) |
| **noise_reduction** | Enlève le bruit de fond constant (souffle, ventilateur). Le bruit est appris dans les moments les plus calmes du fichier. | `strength` 0 à 1 (0.8) |
| **leveler** | Met la voix à un niveau de départ fixe, quel que soit le micro, pour que la suite réagisse toujours pareil. | `target_lufs` (-18) |
| **mouth_clicks** | Supprime les petits clics de bouche. | `threshold` (5), `window_ms` (3) |
| **eq** | Égaliseur voix : enlève l'effet « carton » (~300 Hz), ajoute de la clarté (~4 kHz) et de l'air (>10 kHz). | `mud_hz`/`mud_db` (300/-3), `presence_hz`/`presence_db` (4000/2.5), `air_hz`/`air_db` (10000/2) |
| **compressor** | Rend le volume de la voix plus régulier. | `threshold_db` (-18), `ratio` (2.5), `attack_ms` (5), `release_ms` (80), `makeup_db` (2) |
| **de_esser** | Adoucit les « s » et « ch » sifflants. | `frequency_hz` (5500), `threshold_db` (-30), `max_reduction_db` (8) |
| **expander** | Baisse doucement les silences entre les phrases (respirations, bruit de pièce). | `threshold_db` (-50), `ratio` (1.5), `attack_ms` (2), `release_ms` (250) |
| **ambience** | Ajoute un fond sonore (`assets/ambiences/<theme>.mp3`) qui baisse de `duck_db` quand la voix parle. | `theme` (forest), `volume_db` (-22), `duck_db` (6), `fade_in_s` (3), `fade_out_s` (5) |
| **loudness** | Volume final (cible LUFS). Repères : -16 podcast, -14 YouTube/Spotify. | `target_lufs` (-18) |
| **limiter** | Plafond des crêtes : le fichier ne sature jamais. À mettre en dernier. | `threshold_db` (-1.5), `lookahead_ms` (5) |

### Conseils de prise de son

Aucun traitement ne remplace un bon enregistrement : parlez à 10-20 cm du micro, dans une pièce avec des tissus (rideaux, canapé) pour limiter l'écho, et laissez quelques secondes de silence au début pour que la réduction de bruit apprenne le bruit de fond.
