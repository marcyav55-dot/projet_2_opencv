# Détection de segments de lignes avec OpenCV

Petit script Python qui charge une image, la convertit en niveaux de gris, détecte les contours avec Canny puis extrait les segments de lignes avec la transformée de Hough probabiliste (`cv2.HoughLinesP`).

## Dépendances

- Python 3
- OpenCV (`opencv-python`)
- NumPy

Installation :

```bash
python -m pip install opencv-python numpy
```

## Exécution

Le script se trouve dans `main.py` :

```bash
python main.py
```

**Important :** le chemin de l'image est actuellement défini en dur dans le script et pointe vers un emplacement Android précis :

`/storage/emulated/0/DCIM/Restored/IMG_20250228_131821_790~2.jpg`

Modifiez la variable `path` dans `main.py` pour utiliser une image disponible sur votre appareil.

## Pipeline de traitement

1. Lecture de l'image avec `cv2.imread`.
2. Conversion BGR vers niveaux de gris.
3. Détection des contours avec `cv2.Canny`.
4. Extraction des segments avec `cv2.HoughLinesP`.
5. Affichage du nombre de segments, de leurs coordonnées et de l'image annotée.

Si l'image ne peut pas être chargée, le script affiche un message et s'arrête. Si aucun segment n'est détecté, il affiche un message correspondant.

## Limitation

`cv2.imshow` nécessite un environnement graphique compatible. Sur un serveur sans interface graphique, utilisez une version adaptée qui sauvegarde l'image annotée au lieu de l'afficher.
