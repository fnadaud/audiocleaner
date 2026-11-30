# Audiocleaner

Audiocleaner est un outil en ligne de commande qui traite des fichiers bruts `.wav` pour générer des fichiers `.mp3` finalisés. Il applique automatiquement une chaîne de traitement audio (filtre passe-haut, compression, normalisation LUFS) configurée via des profils YAML pour simuler un rendu studio.

## Fonctionnalités

* **Traitement automatisé :** Application de filtres passe-haut, suppression des clics de bouche et compression.
* **Normalisation LUFS :** Ajustement du volume cible (ex. : -18 LUFS) pour un rendu constant.
* **Générateur d'ambiance :** Intégration d'un fond sonore (ex. : forêt, pluie) derrière la piste principale.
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

Les paramètres de mixage et de mastering sont définis dans des profils YAML. Voici l'exemple du profil `child_story` :

```yaml
name: child_story

effects:
  high_pass:
    enabled: true
    cutoff_hz: 80

  mouth_clicks:
    enabled: false

  compressor:
    enabled: true
    threshold_db: -20
    ratio: 2.5
    makeup_db: 2

  loudness:
    enabled: true
    target_lufs: -18

ambience:
  enabled: true
  theme: forest
  volume_db: -20

```

### Modules de traitement

| Module | Description |
| --- | --- |
| **high_pass** | Coupe les fréquences sous le seuil défini (en Hz) pour éliminer les grondements ou bruits de manipulation. |
| **mouth_clicks** | Détecte et supprime les bruits de bouche indésirables. |
| **compressor** | Réduit la plage dynamique de la piste en fonction du seuil et du ratio définis. |
| **loudness** | Normalise le fichier de sortie selon une cible LUFS (Loudness Units relative to Full Scale) spécifique. |
| **ambience** | Ajoute une piste sonore de fond (thème) mixée au volume défini (en dB). |