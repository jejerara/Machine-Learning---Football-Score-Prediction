import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import numpy as np





def Rapport(data, datascrapp):

 
    # titre du rapport

    st.markdown(
    """
    <h2 style='text-align: center; color: darkslateblue; font-family: "Lucida Grande", "DejaVu Sans", "Arial", sans-serif; font-size: 24px;'>
        Pouvoir prédire un match de Ligue 1 : est-ce possible ?
    </h2>
    """,
    unsafe_allow_html=True
)
    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)

    
    # image du rapport
    image = 'Football_predictions.jpeg'
    
    st.image(image, use_column_width=True)

    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)

    st.markdown("""
    <div style="text-align: center; font-size: 14px; text-decoration: underline;">
        Sommaire
    </div>
    """, unsafe_allow_html=True)



    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)

    st.markdown("""
    <div style="text-align: center; font-size: 12px; line-height: 1.5;">
        <strong style="color: red;">1. Introduction</strong><br>
        - Présentation et objectifs du projet.<br><br>
        <strong style="color: red;">2. Collecte et préparation des données</strong><br>
        - Sources et nettoyage des données.<br><br>
        <strong style="color: red;">3. Preprocessing</strong><br>
        - Traitement des données pour l'analyse.<br><br>
        <strong style="color: red;">4. Analyse de données et Visualisation</strong><br>
        - Visualisation des statistiques et interprétations.<br><br>
        <strong style="color: red;">5. Les paramètres choisis pour notre modèle</strong><br>
        - Sélection et justification des paramètres.<br><br>
        <strong style="color: red;">6. Résultats, Remerciements et conclusions</strong><br>
        - Synthèse des découvertes et implications.<br><br>
        <strong style="color: red;">7. Sources</strong><br>
        - Références bibliographiques.<br><br>
        <strong style="color: red;">8. Code</strong><br>
        - Références au code source.<br>
    </div>
    """, unsafe_allow_html=True)


    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)

   

    ## Contenu du rapport

    # Introduction

    st.markdown("""
        <h2 style="color: red; font-size: smaller; text-decoration: underline;">Introduction</h2>
        """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;">En tant que passionnés de football, nous avons naturellement décidé de nous orienter sur ce sujet et d'explorer s'il était vraiment possible de pronostiquer les résultats des matchs. Qui n'a jamais rêvé de connaître les scores à l'avance, ne serait-ce que pour un simple pari entre amis ou pour une soirée conviviale ? Relever ce défi représentait une opportunité passionnante de combiner notre amour du ballon rond et notre intérêt pour l'apprentissage automatique. Qui plus est, quel passionné n'a jamais eu envie de connaître les résultats d'un match à l'avance ? Et quel parieur n'a jamais rêvé de gagner tous ses paris ? Nous espérons pouvoir réaliser ces rêves à travers notre projet. Voici l'histoire de nos données:</p>
    """, unsafe_allow_html=True)


    st.markdown(
    """ 
    """)
    st.markdown(
    """ 
    """)

   
    # Collecte et préparation des données

    st.markdown("""
        <h2 style="color: red; font-size: smaller; text-decoration: underline;">Collecte et préparation des donnée</h2>
        """, unsafe_allow_html=True)

    st.markdown("""
        <p style="font-size: smaller;">Par où débuter notre exploration ?
    La première démarche consistait à collecter un ensemble de données pertinentes concernant les matchs de football. Suite à un examen approfondi de diverses sources, nous avons identifié le site : <a href="https://fbref.com/en/comps/13/Ligue-1-Stats" style="color: blue;">https://fbref.com/en/comps/13/Ligue-1-Stats</a> comme une mine d'informations riche en statistiques détaillées sur la Ligue 1 française. C'est ainsi que nous avons initié notre projet en extrayant les données des matchs et des tentatives de buts sur plusieurs saisons de cette compétition.</p>
        """, unsafe_allow_html=True)

   
    st.markdown("""
    <h2 style="color: green; font-size: smaller;">Voici le fichier matchesLigue.csv qui en résulte: </h2>
    """, unsafe_allow_html=True)
   
    

    # Scrapping Data Set

    if st.button(" cliquer pour visualiser le data Set du Scrapping matchesLigue1"):
            st.dataframe(datascrapp)

    st.markdown("""<h2 style="color: green; font-size: 10px;">  --> les Fichiers CSV peuvent être télécharger en source </h2>
        """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;"> Toutefois, il est devenu évident que les données brutes initialement recueillies ne suffisaient pas à fournir des résultats prédictifs significatifs. En effet, pour alimenter notre modèle de manière efficace, il s'avérait essentiel d'intégrer des indicateurs supplémentaires reflétant davantage les dynamiques d'un match de football. Des aspects cruciaux tels que le nombre de spectateurs, les pourcentages de dribbles réussis, les fautes commises, ou encore les interceptions de balles étaient nécessaires pour enrichir notre analyse et améliorer la précision de nos prédictions..</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;">Nous avons donc décidé d'exploiter une API de football très reconnue et riche en fonctionnalités : <span style="color: blue;">"statsbombpy"</span>. Après avoir étudié attentivement la documentation et effectué plusieurs essais, nous sommes parvenus à extraire les informations que nous souhaitions utiliser.</p>
    """, unsafe_allow_html=True)




    st.markdown(
    """ 
    """)



    st.markdown("""
    <p style="font-size: 14px;">Après avoir collecté une grande quantité de données brutes sur les matchs de football, nous avons entrepris une sélection rigoureuse des attributs les plus pertinents pour nos analyses prédictives. Cette démarche méthodique s'est appuyée sur une recherche approfondie dans la littérature scientifique et les travaux existants dans le domaine.</p>

    <p style="font-size: 14px;">Cette étape cruciale nous a permis de structurer notre DataFrame autour d'une table principale nommée "data_set_ligue_1-2", regroupant les caractéristiques les plus prometteuses pour prédire les résultats des matchs. Voici une explication détaillée de chacun de ces attributs :</p>

    <ul>
    <li style="font-size: 14px;"><span style="color:green">home_team</span> et <span style="color:green">away_team</span> : Les noms des équipes jouant à domicile et à l'extérieur, respectivement.</li>
    <li style="font-size: 14px;"><span style="color:green">attendance</span> : Le nombre de spectateurs présents au stade.</li>
    <li style="font-size: 14px;"><span style="color:green">result</span> : Le résultat final du match (Home Win, Away Win ou Draw).</li>
    <li style="font-size: 14px;"><span style="color:green">ht_formation</span> et <span style="color:green">at_formation</span> : Les formations tactiques de départ des équipes à domicile et à l'extérieur.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_yellow_c</span> et <span style="color:green">at_yellow_c</span> : Le nombre de cartons jaunes reçus par chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_red_c</span> et <span style="color:green">at_red_c</span> : Le nombre de cartons rouges reçus par chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">at_foul_committeds</span> et <span style="color:green">ht_foul_committeds</span> : Le nombre de fautes commises par chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_tot_press</span> et <span style="color:green">at_tot_press</span> : Des mesures de la pression exercée par chaque équipe sur l'adversaire.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_rec_intercept</span> et <span style="color:green">at_rec_intercept</span> : Le nombre d'interceptions réussies par chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_xgs</span> et <span style="color:green">at_xgs</span> :  Les "expected goals" (approche statistiques qui évalue le nombre de but qu’une équipe est censé marquer selon les situations de buts qu’elle se procure) pour chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_succeded_dribbles_percent</span> et <span style="color:green">at_succeded_dribbles_percent</span> : Le pourcentage de dribbles réussis par chaque équipe.</li>
    <li style="font-size: 14px;"><span style="color:green">ht_succeded_pass_percent</span> et <span style="color:green">at_succeded_pass_percent</span> : Le pourcentage de passes réussies par chaque équipe.</li>
    </ul>
    <p style="font-size: 12px;">  Ps : les attributs débutants par ‘ht’ concernent l’équipe à domicile et ‘at’ l’équipe à l’extérieur

    <p style="font-size: 14px;">Cette sélection d'attributs nous a permis de capturer des aspects clés du jeu, tels que la <span style="color:blue;">discipline</span> (cartons), l'<span style="color:blue;">agressivité</span> (fautes et cartons), la <span style="color:blue;">capacité à récupérer le ballon</span> (interceptions et récupérations), la <span style="color:blue;">création d'occasions</span> (expected goals), la <span style="color:blue;">maîtrise technique</span> (dribbles et passes réussies), ainsi que <span style="color:blue;">des informations contextuelles</span> comme la formation tactique et l'affluence du stade.</p>

    <p style="font-size: 14px;">En combinant ces différentes caractéristiques, nous espérons pouvoir entraîner des modèles d'apprentissage automatique performants, capables de prédire avec précision les résultats des matchs de football à venir.</p>
    """, unsafe_allow_html=True)



    st.markdown("""
        <h2 style="color: green; font-size: smaller;">Voici le fichier data_set_ligue_1.csv qui en résulte:</h2>
        """, unsafe_allow_html=True)
   

    
    # Affichage data set ligue 1
    if st.button("cliquer pour visualiser le Data Set Ligue 1-2"):

        st.dataframe(data)

    st.markdown("""<h2 style="color: green; font-size: 10px;">  --> les Fichiers CSV peuvent être télécharger en source </h2>
        """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)
    
    # donnéees manquantes et doublons

    st.markdown("""
        <p style="font-size: smaller;">Mais alors, quelles sont les valeurs manquantes et les doublons présents dans notre jeu de données ?</p>
        """, unsafe_allow_html=True)



    st.markdown("""
    <p style="font-size: smaller;">Comme nous pouvons observé sur notre interface Streamlit, notre jeu de données ne contient aucun <span style="color: blue;">doublon</span>, ce qui garantit une intégrité des informations. Les seules <span style="color: blue;">valeurs manquantes</span> concernent l'« attendance », et ce uniquement pour deux matchs qui ont été joués à huis clos. </p>
    """, unsafe_allow_html=True)



    
    if st.checkbox("Afficher les valeurs manquantes"):
        st.dataframe(data.isna().sum())

    if st.checkbox("Afficher les doublons"):
        st.write(data.duplicated().sum())



    st.markdown(
        """ 
        """)
    st.markdown(
        """ 
        """)


    # Préprocessing

 
    st.markdown("""
        <h2 style="color: red; font-size: smaller; text-decoration: underline;">Preprocessing</h2>
        """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Premièrement, nous avons récupéré l'attribut <span style="color: green;">'result'</span> qui représente notre variable cible à prédire. Étant donné que cette variable était initialement sous forme de chaînes de caractères ('Home Win', 'Draw', 'Away Win'), nous avons dû la convertir en variable catégorielle numérique afin de permettre aux algorithmes d'apprentissage automatique de la traiter correctement.</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;">Ainsi, la variable <span style="color: green;">'result'</span> a été transformée en une variable catégorielle numérique, où 1 représente une victoire à domicile, 2 un match nul, et 3 une victoire à l'extérieur.</p>
    """, unsafe_allow_html=True)



    st.markdown("""
    <p style="font-size: smaller;">Ensuite, nous avons divisé nos features en deux groupes distincts : les <span style="color: blue;">features numériques</span> et les <span style="color: blue;">features catégorielles</span>. Cette séparation est essentielle car chaque type de features nécessite un traitement différent lors du prétraitement. Voici comment nous avons réparti les attributs :</p>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)


    with st.expander("Numeric_features"):
        numeric_features = [
            'attendance',
            'ht_yellow_c',
            'at_yellow_c',
            'ht_red_c',
            'at_red_c',
            'at_foul_committeds',
            'ht_foul_committeds',
            'ht_tot_press',
            'at_tot_press',
            'ht_rec_intercept',
            'at_rec_intercept',
            'ht_xgs',
            'at_xgs',
            'ht_succeded_dribbles_percent',
            'at_succeded_dribbles_percent',
            'ht_succeded_pass_percent',
            'at_succeded_pass_percent'
        ]
       
        styled_features = "".join(f"<li style='color: green; font-size: smaller;'>{feature}</li>" for feature in numeric_features)
        st.markdown(f"<ul>{styled_features}</ul>", unsafe_allow_html=True)


    with st.expander("Categorical_features"):
        categorical_features = [
            'home_team',
            'away_team',
            'ht_formation',
            'at_formation'
        ]
        

        styled_features = "".join(f"<li style='color: green; font-size: smaller;'>{feature}</li>" for feature in categorical_features)
        st.markdown(f"<ul>{styled_features}</ul>", unsafe_allow_html=True)

    st.markdown(
        """ 
        """)


    st.markdown("""
    <p style="font-size: smaller;">Les features numériques, telles que le nombre de cartons, les fautes commises, les statistiques de jeu, etc., ont été stockées dans la liste <span style="color: blue;">numeric_features</span>. Les features catégorielles, comme les noms des équipes et les formations tactiques, ont été stockées dans la liste <span style="color: blue;">categorical_features</span>.</p>
    """, unsafe_allow_html=True)



    st.markdown("""
    <p style="font-size: smaller;">Dans un troisième temps, nous avons procédé aux transformations nécessaires pour préparer nos données à l'entraînement des modèles. Pour les <span style="color: blue;">features catégorielles</span>, nous avons appliqué la technique appelée "One-Hot Encoding" afin de les convertir en variables binaires (0/1) que les algorithmes d'apprentissage automatique peuvent traiter. Pour les <span style="color: blue;">features numériques</span>, nous avons d'abord remplacé les valeurs manquantes (NaN) dans la colonne "attendance" par 0, en utilisant l'imputation par constante (SimpleImputer). Ce choix s’explique car ce manque de valeur correspond à des matchs joués à huis clos (sans supporters à cause de décisions administratives de la LFP, Ligue de Football Professionnelle).</p>
    """, unsafe_allow_html=True)




    st.markdown("""
        <p style="font-size: smaller;">Suite à l'encodage des variables catégorielles et à l'imputation des valeurs manquantes dans nos données, nous avons procédé à la standardisation des variables numériques. Cette étape est cruciale pour assurer que toutes les caractéristiques numériques influencent le modèle de manière équilibrée, indépendamment de leur échelle originale.</p>
        """, unsafe_allow_html=True)
 


    st.markdown("""
        <p style="font-size: smaller;">Dans le contexte du football, où différentes statistiques comme les passes réussies ou les tirs au but varient largement en termes de magnitude, la standardisation permet de traiter chaque statistique sur un pied d'égalité. Cela évite que certaines mesures avec des plages plus larges dominent indûment le modèle et biaisent les prédictions. En simplifiant, la standardisation aide à garantir que notre modèle évalue chaque aspect du jeu de manière juste et précise, améliorant ainsi la fiabilité et l'efficacité de nos prédictions footballistiques.</p>
        """, unsafe_allow_html=True)
 

    st.markdown("""
        <p style="font-size: smaller;">Pour conclure notre approche sur la prédiction des résultats des matchs de football, nous avons mis en place une pipeline de traitement et de modélisation des données. Cette infrastructure nous permet non seulement de systématiser et d'automatiser notre flux de travail, mais assure également la cohérence et la reproductibilité des analyses. Grâce à cette pipeline, il devient aisé de tester et de former différents modèles en interchangeant simplement le classifieur final.</p>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <p style="font-size: smaller;">L'étape suivante et essentielle de notre processus consiste à optimiser les hyperparamètres de notre modèle. Nous utiliserons pour cela la méthode <span style="color: blue;">GridSearchCV</span>, qui nous permet de jouer sur plusieurs configurations, notamment la mise à l'échelle des caractéristiques numériques. Cette recherche méthodique est déterminante, car elle vise à maximiser les performances de nos modèles de prédiction. Ainsi, chaque ajustement dans la pipeline peut potentiellement améliorer notre capacité à prédire avec précision les résultats des matchs de football, rendant nos analyses plus fiables et nos prédictions plus justes.</p>
    """, unsafe_allow_html=True)


    st.markdown(
        """ 
        """)
    st.markdown(
        """ 
        """)

    # Traitement et modélisation des données
 
 
    st.markdown("""
        <h2 style="color: red; font-size: smaller; text-decoration: underline;">Traitement et modélisation des données</h2>
        """, unsafe_allow_html=True)
    
    st.markdown(
        """ 
        """)
    st.markdown("""
    <p style="font-size: smaller;">Dans le cadre de notre <span style="color: blue;">GridSearch</span>, nous explorons plusieurs options stratégiques pour affiner nos modèles :</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;">
        1. Pour la régression logistique, nous ajustons le paramètre de régularisation (<span style="color: red;">'C'</span>) et le solveur utilisé.<br>
        2. Pour une approche support vector machine (SVM) via <span style="color: red;">'LinearSVC'</span>, nous ajustons également le paramètre de régularisation et spécifions que le modèle doit utiliser une formulation non duale du problème.<br>
        3. Pour le modèle de <span style="color: red;">'GradientBoostingClassifier'</span>, nous ajustons le nombre d'estimateurs et le taux d'apprentissage.
    </p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Dans chaque cas, nous testons également l'effet de la standardisation des caractéristiques numériques, soit en l'activant via <span style="color: red;">StandardScaler</span>, soit en continuant sans standardisation. Cette approche systématique nous permet non seulement de déterminer les meilleurs paramètres pour chaque modèle, mais aussi de comprendre l'impact de chaque ajustement sur la performance globale de notre système prédictif.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Après avoir soigneusement prétraité nos données, nous avons procédé à une étape cruciale : la division de notre ensemble de données en sous-ensembles distincts d'<span style="color: green;">entraînement</span>, et de <span style="color: green;">test</span>. Cette séparation est essentielle pour évaluer de manière fiable les performances de nos modèles sur des données non vues pendant l'entraînement, évitant ainsi tout risque de sur-apprentissage.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Nous avons utilisé la fonction <span style="color: red;">train_test_split</span> de <span style="text-decoration: underline;">scikit-learn</span> pour diviser nos données de manière stratifiée, garantissant ainsi une répartition équilibrée de notre variable cible dans chaque sous-ensemble. 20% des données ont été allouées à l'ensemble de test, et les 80% restants à l'ensemble d'entraînement.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Pour une évaluation robuste des performances de nos modèles sur l'ensemble d'entraînement, nous avons implémenté une validation croisée stratifiée, utilisant <span style="color: red;">StratifiedKFold</span> avec 10 subdivisions. Cette configuration de validation croisée permet de tester les modèles sur différentes parties des données d'entraînement. L'utilisation de <span style="color: red;">StratifiedKFold</span> garantit que chaque sous-ensemble de données dans la validation croisée contient une proportion représentative de chaque classe de résultat, ce qui renforce la fiabilité et l'objectivité de notre évaluation des modèles.</p>
    """, unsafe_allow_html=True)



    st.markdown("""
    <p style="font-size: smaller;">Enfin, nous avons utilisé la classe <span style="color: red;">GridSearchCV</span> pour effectuer une recherche du meilleur modèle de Machine Learning ainsi que de ses meilleurs hyperparamètres maximisant l’accuracy de notre modèle.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Le <span style="color: red;">GridSearchCV</span> a exploré une grille de combinaisons d'hyperparamètres pour notre pipeline, en utilisant la validation croisée stratifiée pour évaluer les performances de chaque combinaison sur l'ensemble d'entraînement. La métrique d'évaluation choisie était l'accuracy, et nous avons utilisé tous les processeurs disponibles pour accélérer les calculs.</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;">Après avoir entraîné et évalué tous les modèles candidats, <span style="color: red;">GridSearchCV</span> nous a permis d'identifier les meilleurs hyperparamètres et le meilleur modèle pour notre tâche de prédiction des résultats de football. Cette approche rigoureuse, combinant la division des données, la validation croisée stratifiée et la recherche sur grille, vise à sélectionner le modèle le plus performant et le plus généralisable possible.</p>
    """, unsafe_allow_html=True)



    st.markdown(
        """ 
        """)
    st.markdown(
        """ 
        """)

    # Analyse de données et Visualisation


    st.markdown("""
        <h2 style="color: red; font-size: smaller; text-decoration: underline;">Analyse de données et Visualisation </h2>
        """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)

    st.markdown("""
    <p style="font-size: smaller;">Nous vous invitons maintenant à vous rendre dans la partie <span style="color: green;">visualisation des données</span> pour explorer des graphiques interactifs et des analyses visuelles qui vous aideront à mieux comprendre les tendances et les patterns de nos résultats.</p>
    """, unsafe_allow_html=True)


    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)


    st.markdown("""
        <p style="font-size: smaller;">Après avoir exploré et visualisé nos données pour mieux comprendre les tendances, patterns et anomalies qui prévalent, nous avons utilisé ces insights pour guider nos décisions de modélisation. Cela nous conduit naturellement à examiner comment ces décisions se traduisent en termes de performance réelle du modèle. </p>
        """, unsafe_allow_html=True)
 

    st.markdown(
        """ 
        """)


    # Résultats et conclusions

    st.markdown("""
            <h2 style="color: red; font-size: smaller; text-decoration: underline;">Résultats et conclusions</h2>
            """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)



    st.markdown("""
    <p style="font-size: smaller;">
        <u>Performance du Modèle</u><br>
        Le modèle qui a été sélectionné par le GridSearch est la régression logistique. La précision obtenue est de 55.6% sur l'ensemble d'entraînement et de 37.5% sur l'ensemble de test. Les hyperparamètres qui résultent de la validation croisée sont C=1 pour la force de la régularisation, le solveur 'newton-cg' pour l'optimisation, et une pénalité L2.
                </p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">Dans les deux cas, les performances du modèle sont supérieures au hasard, fixé à 33%, car notre ensemble de données est relativement équilibré entre les victoires à domicile, les matchs nuls et les victoires à l'extérieur.</p>
    """, unsafe_allow_html=True)

    
    st.markdown("""
    <p style="font-size: smaller;">Pour évaluer la qualité de notre modèle, nous avons voulu nous prêter au jeu de prédire les prochains matchs de ligue 1. Nous allons comparer les prédictions de notre modèle, nos avis en tant que fans de foot, ainsi que les résultats finaux de ces rencontres.
  </p>
    """, unsafe_allow_html=True)

    st.markdown(
            """ 
            """)

    # Section sur les prédictions pour la 32ème journée Ligue 1

    st.markdown("""
    <p style="font-size: smaller;">
        <u>Prédictions pour la 32ème Journée de Ligue 1</u><br>
        Voici les prédictions et les cotes pour une sélection de matchs de la 32ème journée de la Ligue 1, comparées aux résultats réels:
    </p>
    """, unsafe_allow_html=True)


   
    st.markdown("""
    <p style="font-size: smaller;">
        <table>
            <tr>
                <th>Match</th>
                <th>Nos Prédictions</th>
                <th>Prédictions du Modèle</th>
                <th>Résultats Réels</th>
                <th>Cotes (Victoire, Nul, Défaite)</th>
            </tr>
            <tr>
                <td>Toulouse vs Montpellier</td>
                <td>Toulouse</td>
                <td>Montpellier</td>
                <td>Montpellier</td>
                <td>2.06, 3.65, 3.28</td>
            </tr>
            <tr>
                <td>Lens vs Lorient</td>
                <td>Lens</td>
                <td>Lens</td>
                <td>Lens</td>
                <td>1.42, 4.73, 6.85</td>
            </tr>
            <tr>
                <td>Le Havre vs Strasbourg</td>
                <td>Nul</td>
                <td>Nul</td>
                <td>Le Havre</td>
                <td>2.3, 3.2, 3.1</td>
            </tr>
            <tr>
                <td>AS Monaco vs Clermont Foot</td>
                <td>AS Monaco</td>
                <td>AS Monaco</td>
                <td>AS Monaco</td>
                <td>1.28, 6, 8.15</td>
            </tr>
            <tr>
                <td>Metz vs Rennes</td>
                <td>Rennes</td>
                <td>Metz</td>
                <td>Rennes</td>
                <td>3.52, 3.6, 1.97</td>
            </tr>
            <tr>
                <td>Stade Brestois vs Nantes</td>
                <td>Nul</td>
                <td>Nul</td>
                <td>Nul</td>
                <td>1.68, 3.72, 4.83</td>
            </tr>
            <tr>
                <td>Lille vs Lyon</td>
                <td>Lyon</td>
                <td>Lille</td>
                <td>Lyon</td>
                <td>1.83, 3.75, 3.75</td>
            </tr>
        </table>
    </p>
    """, unsafe_allow_html=True)


    st.markdown(
            """ 
            """)


    st.markdown("""
    <p style="font-size: smaller;">
        <u>Simulation de Paris Fictifs</u><br>
        En pariant fictivement 10 euros sur chaque match selon nos prédictions et celles du modèle voici les résultats : 

Nos prédictions : 121.40 €

prédictions du Model : 97.00 €
    </p>
    """, unsafe_allow_html=True)

    
    st.markdown("""
    <p style="font-size: smaller;">
    Pour conclure, nous sommes assez content de voir que notre modèle a réussi à générer du profit sur cette journée de championnat, et nous sommes curieux de savoir à quel point nous avons eu de la chance de finir avec 38% de gains sur ce week-end. Nous observerons les prédictions de notre modèle pour la fin du championnat.
    </p>
    """, unsafe_allow_html=True)

    st.markdown("""
        <p style="font-size: smaller;">
        Bien que le modèle ait montré une capacité à faire certaines prédictions correctes, la performance globale du modèle suggère qu'il reste beaucoup de place pour l'amélioration. Le principal défaut de ce modèle, que nous voyons bien en comparant nos prédictions avec celles du modèle, reste de ne pas pouvoir utiliser les états de forme des équipes pour prendre sa décision.
        """, unsafe_allow_html=True)



    st.markdown(
        """ 
        """)

    # Remerciements


    st.markdown("""
            <h2 style="color: red; font-size: smaller; text-decoration: underline;">Remerciements</h2>
            """, unsafe_allow_html=True)


    
    st.markdown("""
    <p style="font-size: smaller;">Nous remercions notre professeur, Florian Yger, pour ses enseignements en machine learning durant les cours et les travaux dirigés.</p>
    """, unsafe_allow_html=True)

    st.markdown("""
        <p style="font-size: smaller;">Nous adressons également nos remerciements à Andreas pour nous avoir permis d'utiliser ses identifiants afin d'accéder à une version plus complète que la version gratuite de l'API Statsbomb.</p>
        """, unsafe_allow_html=True)



    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)
 

# Sources et code

    st.markdown("""
    <h2 style="color: red; font-size: smaller;">Sources</h2>
    """, unsafe_allow_html=True)

  

    st.markdown("""
    <p style='font-size: 12px;'>Ligue stats : <a href="https://fbref.com/en/comps/13/Ligue-1-Stats" target="_blank">https://fbref.com/en/comps/13/Ligue-1-Stats</a></p>
    <p style='font-size: 12px;'>Web Scrapping : <a href="https://medium.com/analytics-vidhya/web-scraping-with-python-beginner-to-advanced-10daaca021f3" target="_blank">https://medium.com/analytics-vidhya/web-scraping-with-python-beginner-to-advanced-10daaca021f3</a></p>
    <p style='font-size: 12px;'>beautifulsoup : <a href="https://www.youtube.com/watch?v=8dTpNajxaH0" target="_blank">https://www.youtube.com/watch?v=8dTpNajxaH0</a></p>
    <p style='font-size: 12px;'>statsbomb : <a href="https://statsbomb.com/fr/" target="_blank">https://statsbomb.com/fr/</a></p>
    <p style='font-size: 12px;'>Scikit-learn : <a href="https://scikit-learn.org/stable/" target="_blank">https://scikit-learn.org/stable/</a></p>
    <p style='font-size: 12px;'>Streamlit : <a href="https://streamlit.io" target="_blank">https://streamlit.io</a></p>
    """, unsafe_allow_html=True)


 


    st.markdown("""
    <p style='font-size: 12px;'>
        <span style="color: red;">Rapport interactif</span> sur Notion (auquel vous avez été préalablement ajouté avec votre adresse Dauphine): 
        <a href="https://www.notion.so/Projet-Machine-Learning-d007da3b64594341936d70775d80922d?pvs=4" target="_blank">Open in Notion (Link)</a>
    </p>
    """, unsafe_allow_html=True)

# code 
    
    st.markdown("""
    <h2 style="color: red; font-size: smaller;">Code</h2>
    """, unsafe_allow_html=True)
  
 
    st.markdown("""
        <p style='font-size: 12px;'>
            Code de récupération des données : 
            <span style='color: blue;'>Data.ipynb</span>
        </p>
        """, unsafe_allow_html=True)


    st.markdown("""
        <p style='font-size: 12px;'>
            Code du modèle de prédiction : 
            <span style='color: blue;'>Model.ipynb</span>
        </p>
        """, unsafe_allow_html=True)
        

 

    # les data set csv à telechager

    st.markdown("""
    <h2 style="color: green; font-size: smaller;"> Fichiers CSV :</h2>
    """, unsafe_allow_html=True)
   
    # crapping Data Set 

    if st.button(" cliquer pour télécharger le data Set du Scrapping matchesLigue1"):

        csv = datascrapp.to_csv(index=False)
        st.download_button(
        label="Télécharger le fichier CSV",
        data=csv,
        file_name="matchesLigue1.csv",
        mime="text/csv",
        )

    # Data Set Final

    if st.button(" cliquer pour télécharger le data Set Final"):

        csv = data.to_csv(index=False)
        st.download_button(
        label="Télécharger le fichier CSV",
        data=csv,
        file_name="data_set_ligue_1.csv",
        mime="text/csv",
        )

