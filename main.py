import cv2
import numpy as np

# Chemin de l'image
path = "/storage/emulated/0/DCIM/Restored/IMG_20250228_131821_790~2.jpg"
img = cv2.imread(path)

if img is None:
    print("Image non trouvée, vérifiez le chemin :", path)
else:
    # Conversion en niveaux de gris
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Détection des bords avec Canny
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)
    
    # Détection des segments de lignes (traits)
    # Paramètres : image, résolution rho, résolution theta, seuil, longueur min, écart max
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, minLineLength=50, maxLineGap=10)
    
    if lines is not None:
        print(f"Nombre de traits détectés : {len(lines)}")
        for i, line in enumerate(lines):
            x1, y1, x2, y2 = line[0]
            print(f"Trait {i+1} : Début({x1}, {y1}) -> Fin({x2}, {y2})")
            
            # Dessiner le trait sur l'image pour vérification visuelle
            cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        
        # Afficher le résultat
        cv2.imshow("Traits détectés", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Aucun trait n'a été détecté.")
