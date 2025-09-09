import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import numpy as np



def Vizualisation(data, datascrapp):

    st.markdown(
        """
        <h2 style='text-align: center; color: darkslateblue; font-family: "Lucida Grande", "DejaVu Sans", "Arial", sans-serif; font-size: 24px;'>
            Analyse de données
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
    

#intro
    st.markdown("""
    <p style="font-size: smaller;">Nous allons maintenant procéder à l'analyse de nos données à travers différentes visualisations. Cette étape est cruciale car elle nous permet de mieux comprendre les tendances, les patterns et les anomalies présents dans notre jeu de données. En explorant visuellement les données, nous pouvons identifier des insights significatifs qui guideront nos décisions de modélisation et amélioreront nos stratégies de prédiction. Ces visualisations serviront également à communiquer de manière efficace et transparente les caractéristiques clés et les relations au sein des données, facilitant ainsi la compréhension globale du projet pour toutes les parties prenantes.</p>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)

    st.markdown("""
        <div style="text-align: center; font-size: 14px; text-decoration: underline;">
        Ratio de Victoires à Domicile par Tranche D’affluence
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)


#image 1

    
    df = data[['attendance', 'result']].copy()
    df.columns = ['Affluence', 'Résultat']

    result_map = {'Home Win': 1, 'Away Win': -1, 'Draw': 0}
    df['Résultat'] = df['Résultat'].map(result_map)

     
    bins = [0, 10000, 20000, 30000, 40000, 50000, 60000]
    labels = ['0-10k', '10k-20k', '20k-30k', '30k-40k', '40k-50k', '50k-60k']
    df['Tranche Affluence'] = pd.cut(df['Affluence'], bins=bins, labels=labels, right=False)

     
    grouped = df.groupby('Tranche Affluence')
    ratio_victoires = grouped.apply(lambda x: np.mean(x['Résultat'] == 1))

     
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(ratio_victoires.index, ratio_victoires.values, c='green', label='Ratio de victoires à domicile')

    ax.axhline(y=0, color='gray', linestyle='--')   
    ax.set_xlabel('Tranche d\'Affluence', fontsize=12)
    ax.set_ylabel('Ratio de Victoires à Domicile', fontsize=12)
    ax.set_title('Ratio de Victoires à Domicile par Tranche d\'Affluence', fontsize=14)
    ax.set_ylim(0, 1)  
    ax.legend()

    st.pyplot(fig)   

    
# commentaire image 1
    
    st.markdown("""
    <h2 style="color: green; font-size: 10px;">Analyse de l'Impact de l'Affluence sur les Résultats des Matchs à Domicile - Diagramme de Dispersion : Influence de l'Affluence sur les Victoires à Domicile (Image 1)</h2>
    """, unsafe_allow_html=True)

    
    st.markdown(
        """ 
        """)


    st.markdown("""
        <p style="font-size: smaller;">Le premier graphique, un diagramme de dispersion, illustre la relation entre l'affluence de spectateurs et les résultats des matches à domicile pour différentes tranches d'affluence. Pour chaque tranche, allant de 0 à 10 000 jusqu'à 50 000 à 60 000 spectateurs, nous avons calculé le ratio de victoires à domicile par rapport au nombre total de matchs joués. Ce diagramme révèle une tendance intéressante : le ratio de victoires à domicile est plus élevé lorsque l'affluence est faible. On observe donc un avantage de jouer à domicile pour les équipes avec une grande capacité d’accueil dans son stade. Cependant, un point semble contredire cette tendance. Les matchs disputés dans un stade accueillant de 0 a 10 000 supporters se soldent plus souvent par une victoire que ceux disputés devant des publics de 10 000 à 30 000 spectateurs. Nous allons voir pourquoi le positionnement de ce point n’est pas si étonnant.   </p>
        """, unsafe_allow_html=True)




    st.markdown("""
        <p style="font-size: smaller;">Pour essayer de comprendre ce phénomène, nous allons maintenant examiner de plus près la relation entre l'affluence de spectateurs et les résultats des matches à domicile, notamment dans la tranche de 0 à 10 000 spectateurs. Le premier graphique nous a révélé une tendance surprenante où les matches avec une faible affluence semblent se solder par davantage de victoires à domicile, en particulier pour les équipes jouant devant moins de 10 000 spectateurs.</p>
        """, unsafe_allow_html=True)


    st.markdown(
        """ 
        """)
    




    st.markdown(
        """ 
        """)

    st.markdown("""
    <div style="text-align: center; font-size: 14px; text-decoration: underline;">
        Victoires à Domicile pour une affluence entre 0 et 10 000
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)



# image 2


  
    df_0_10k = data[(data['attendance'] >= 0) & (data['attendance'] <= 10000)]

 
    result_map = {'Home Win': 1, 'Away Win': 0, 'Draw': 0}
    df_0_10k['Résultat'] = df_0_10k['result'].map(result_map)
 
    home_wins = df_0_10k.groupby('home_team')['Résultat'].sum().reset_index()

    
    home_wins = home_wins[home_wins['Résultat'] > 0]   
    home_wins = home_wins.sort_values('Résultat', ascending=False)

    
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ['blue' if x == max(home_wins['Résultat']) else 'gray' for x in home_wins['Résultat']]
    ax.bar(home_wins['home_team'], home_wins['Résultat'], color=colors)
    ax.set_xlabel('Équipe à domicile', fontsize=12, color='blue')
    ax.set_ylabel('Nombre de victoires à domicile', fontsize=12, color='blue')
    ax.set_title('Victoires à domicile pour une affluence entre 0 et 10 000', fontsize=14)
    plt.xticks(rotation=45, ha='right')

   
    st.pyplot(fig)


        
# commentaire image 2


    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)

    st.markdown("""
        <p style="font-size: smaller;">Pour approfondir cette observation, un diagramme à barres met en lumière le nombre significatif de victoires à domicile de l'AS Monaco dans cette catégorie d'affluence. Monaco, malgré sa stature de grand club français avec une histoire riche en succès, attire rarement plus de 10 000 spectateurs pour ses matches à domicile. Cette situation est principalement due à la petite taille de la principauté et à un intérêt local modéré pour les événements sportifs populaire.</p>
        """, unsafe_allow_html=True)


    st.markdown("""
        <p style="font-size: smaller;">En excluant les matchs à domicile de l'AS Monaco, en raison de leur contexte particulier, nous obtenons un nouveau graphique (ci-dessous). Cette visualisation illustre encore plus clairement la tendance selon laquelle une plus grande affluence est corrélée à un meilleur ratio de victoires à domicile. Cette observation confirme l'idée que l'enthousiasme et le soutien d'un large public peuvent effectivement jouer un rôle positif sur les performances des équipes à domicile.</p>
    """, unsafe_allow_html=True)



    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)


    st.markdown(
        """ 
        """)

    st.markdown("""
    <div style="text-align: center; font-size: 14px; text-decoration: underline;">
        Ratio de Victoires à Domicile par Tranche D’affluence (sans Monaco à domicile )
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)
    

# image 3




    
    data = data[(data['home_team'] != 'AS Monaco')]
    
    df = data[['attendance', 'result']].copy()
    df.columns = ['Affluence', 'Résultat']

     
    result_map = {'Home Win': 1, 'Away Win': -1, 'Draw': 0}
    df['Résultat'] = df['Résultat'].map(result_map)

    
    bins = [0, 10000, 20000, 30000, 40000, 50000, 60000]
    labels = ['0-10k', '10k-20k', '20k-30k', '30k-40k', '40k-50k', '50k-60k']
    df['Tranche Affluence'] = pd.cut(df['Affluence'], bins=bins, labels=labels, right=False)

    
    grouped = df.groupby('Tranche Affluence')
    ratio_victoires = grouped.apply(lambda x: np.mean(x['Résultat'] == 1))

    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(ratio_victoires.index, ratio_victoires.values, color='green', label='Ratio de victoires à domicile')
    ax.axhline(y=0, color='gray', linestyle='--')  
    ax.set_xlabel('Tranche d\'Affluence', fontsize=12)
    ax.set_ylabel('Ratio de Victoires à Domicile', fontsize=12)
    ax.set_title('Ratio de Victoires à Domicile par Tranche d\'Affluence', fontsize=14)
    ax.set_ylim(0, 1)  
    ax.legend()

    
    st.pyplot(fig)

    



    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)
    

    
# commentaire image 3


    st.markdown("""
        <p style="font-size: smaller;">Nous avons mis en place un affichage des statistiques moyennes normalisées pour les matchs à domicile et à l'extérieur de diverses équipes de football, mettant en lumière trois indicateurs clés:</p>
        """, unsafe_allow_html=True)



    st.markdown("""
    <p style="font-size: smaller;"><span style="color: green;">Expected Goals (Buts Attendus)</span> : Cette statistique représente le nombre de buts qu'une équipe était censée marquer en moyenne lors d'un match, basé sur les occasions créées. Elle offre une mesure avancée de l'efficacité offensive de l'équipe.</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;"><span style="color: green;">Dribble Success Percentage (% de Réussite des Dribbles)</span> : Ce pourcentage indique la moyenne de dribbles réussis par l'équipe. Un dribble est considéré réussi lorsque le joueur parvient à dépasser son adversaire direct avec le ballon. Cette statistique reflète les compétences techniques et de dribble des joueurs.</p>
    """, unsafe_allow_html=True)

    st.markdown("""
    <p style="font-size: smaller;"><span style="color: green;">Pass Success Percentage (% de Réussite des Passes)</span> : Il s'agit du pourcentage moyen de passes réussies par l'équipe. Une précision élevée dans les passes est cruciale pour la construction du jeu offensif et facilite la création d'occasions de but.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
    <p style="font-size: smaller;">L'analyse de ces statistiques est vitale pour prédire les performances des équipes. Les <span style="color: green;">buts attendus</span> quantifient directement la menace offensive, tandis que les compétences en <span style="color: green;">dribble</span> et la qualité du jeu de <span style="color: green;">passes</span> sont des aspects fondamentaux qui permettent à une équipe de progresser sur le terrain et de générer des opportunités de but.</p>
    """, unsafe_allow_html=True)


    
    st.markdown(
        """ 
        """)


    st.markdown(
        """ 
        """)

    st.markdown("""
    <div style="text-align: center; font-size: 14px; text-decoration: underline;">
        Voici quelques exemples de visualisation
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)




# image 4
 
    def team_specific_min_max_normalization(df, team_col, feature):
        teams = df[team_col].unique()
        for team in teams:
            team_mask = df[team_col] == team
            min_val = df.loc[team_mask, feature].min()
            max_val = df.loc[team_mask, feature].max()
            df.loc[team_mask, feature + '_normalized'] = (df.loc[team_mask, feature] - min_val) / (max_val - min_val)
        return df

    
    attributes = ['ht_xgs', 'ht_succeded_dribbles_percent', 'ht_succeded_pass_percent',
                'at_xgs', 'at_succeded_dribbles_percent', 'at_succeded_pass_percent',]
                
    for attr in attributes:
        data = team_specific_min_max_normalization(data, 'home_team' if 'ht' in attr else 'away_team', attr)

    
    teams = sorted(data['home_team'].unique())
    team_selection = st.selectbox('Veuillez sélectionner une équipe:', teams, key='unique_team_selector')

    
    home_data = data[data['home_team'] == team_selection]
    away_data = data[data['away_team'] == team_selection]

        
    stats_df = pd.DataFrame({
        'Home': [
            home_data['ht_xgs_normalized'].mean(),
            home_data['ht_succeded_dribbles_percent_normalized'].mean(),
            home_data['ht_succeded_pass_percent_normalized'].mean(),
 
        ],
        'Away': [
            away_data['at_xgs_normalized'].mean(),
            away_data['at_succeded_dribbles_percent_normalized'].mean(),
            away_data['at_succeded_pass_percent_normalized'].mean(),

        ],
    }, index=['Expected Goals', 'Dribble Success %', 'Pass Success %'])

   
    fig, ax = plt.subplots(figsize=(10, 6))
    stats_df.plot(kind='bar', ax=ax, color=['blue', 'green'], alpha=0.7, width=0.8)

    ax.set_title(f'Normalized Statistics Averages for {team_selection}')
    ax.set_xlabel('Statistics')
    ax.set_ylabel('Normalized Values')
    ax.set_xticks(range(len(stats_df)))
    ax.set_xticklabels(stats_df.index, rotation=45, ha="right")
    plt.legend(['Home Match Stats', 'Away Match Stats'])
    plt.tight_layout()

    st.pyplot(fig) 


# commentaire image 4


    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)

        
            
    st.markdown("""
    <p style="font-size: smaller;">L'analyse des statistiques moyennes des équipes lors des matchs à domicile et à l'extérieur révèle des tendances intéressantes et met en lumière l'impact significatif du facteur <span style="color: blue;">"terrain"</span> sur les performances. Certaines équipes vont mieux performer devant leur public, tandis que d’autres équipes seront plus à l’aise en déplacement.</p>
    """, unsafe_allow_html=True)


    st.markdown("""
        <p style="font-size: smaller;">Par exemple, Lille présente une activité offensive réduite à domicile, avec des buts attendus inférieurs et un taux de réussite des dribbles plus faible, bien qu'il excelle dans la précision des passes. En contraste, Montpellier et Marseille affichent de meilleures performances en termes de buts attendus et de réussite des passes lorsqu'ils jouent à domicile.</p>
        """, unsafe_allow_html=True)


    st.markdown("""
        <p style="font-size: smaller;">Le Havre, pour sa part, montre une meilleure efficacité offensive lors des déplacements, alors que Lyon manifeste une constance dans les buts attendus mais observe une baisse de performance en dribbles et en passes à domicile. Ces variations illustrent clairement l'influence de jouer à domicile ou à l’extérieur sur les performances des équipes, tendance qu’on retrouvera probablement dans notre modèle.</p>
        """, unsafe_allow_html=True)

    st.markdown("""
        <p style="font-size: smaller;">Il est donc crucial de considérer la différence de performance entre les matchs à domicile et à l'extérieur dans notre modèle de machine learning. Cette distinction peut révéler des insights significatifs sur l'impact du contexte sur les performances des équipes, améliorant ainsi la précision de nos prédictions.</p>
        """, unsafe_allow_html=True)

    st.markdown(
        """ 
        """)
    
    st.markdown("""
        <p style="font-size: smaller;">Pour passer d’une analyse détaillée des performances des équipes à domicile et à l'extérieur à une visualisation concrète des impacts de ces performances sur les résultats des matchs, observons maintenant une représentation graphique qui éclaire davantage ces dynamiques. Cette transition de l'analyse statistique à la visualisation graphique nous permet d'examiner de manière plus intuitive comment les différences entre les buts attendus et le pourcentage de dribbles réussis influencent les issues des rencontres, renforçant ainsi notre compréhension des facteurs déterminants dans les victoires ou défaites des équipes.</p>
        """, unsafe_allow_html=True)




    st.markdown(
        """ 
        """)
    
    st.markdown(
        """ 
        """)

    st.markdown(
        """ 
        """)



# image 5 : offensive stats  


     
    data['xg_diff'] = data['ht_xgs'] - data['at_xgs']

    
    data['dribbles_diff'] = data['ht_succeded_dribbles_percent'] - data['at_succeded_dribbles_percent']
 
    fig = px.scatter(data, x='xg_diff', y='dribbles_diff', color='result',
                    title='Différence des Expected Goals vs Pourcentage de Dribbles Réussis à Domicile',
                    labels={
                        'xg_diff': 'Différence des Expected Goals (Domicile - Extérieur)',
                        'ht_succeded_dribbles_percent': 'Pourcentage de Dribbles Réussis (Domicile)'
                    },
                    color_discrete_map={
                        "Home Win": "blue",  

                        "Away Win": "red",   
 
                        "Draw": "yellow"      
                    })


    st.plotly_chart(fig)



# commentaire image 5

    st.markdown("""
        <h2 style="color: green; font-size: 10px;">-> Visualisation animée</h2>
        """, unsafe_allow_html=True)


    
    st.markdown("""
        <p style="font-size: smaller;">L'image montre un nuage de points représentant la différence entre les expected goals (xG) et le pourcentage de dribbles réussis à domicile par rapport à l'extérieur. Les points sont colorés selon le résultat du match : bleu pour une victoire à domicile, rouge pour une victoire à l'extérieur et jaune pour un match nul.</p>
        """, unsafe_allow_html=True)
                

                

    st.markdown("""
        <p style="font-size: smaller;">On peut observer que lorsque la différence des xG et le pourcentage de dribbles réussis sont négatifs (l'équipe à domicile a des statistiques inférieures à l'équipe extérieure), il y a une concentration de points rouges, indiquant que l'équipe à l'extérieur a plus de chances de gagner. Inversement, lorsque ces différences sont positives, on voit davantage de points bleus, suggérant une plus grande probabilité de victoire pour l'équipe à domicile.</p>
        """, unsafe_allow_html=True)
                

                
    st.markdown("""
    <p style="font-size: smaller;">Cette visualisation met en évidence l'importance de l'impact <span style="color: blue;">“offensif”</span>, mesuré par les xG et le pourcentage de dribbles réussis, sur le résultat du match. Notre modèle d'apprentissage automatique pourrait donc identifier une tendance similaire, où une équipe avec de meilleures statistiques offensives à domicile aurait plus de chances de gagner le match.</p>
    """, unsafe_allow_html=True)

                

    st.markdown(
        """ 
        """)

    st.markdown("""
        <p style="font-size: smaller;">Nous vous invitons maintenant à vous rendre à la suite du rapport dans la section <span style="color: green;">Rapport projet</span> pour explorer nos résultats.</p>
        """, unsafe_allow_html=True)