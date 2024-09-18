import streamlit as st
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import plotly.graph_objects as go

# Carregar dados
df = pd.read_csv('../../notebooks/data/tratado/matches_tratado.csv')

# Criando a coluna de resultado
df['result'] = np.where(df['home_team_goal_count'] > df['away_team_goal_count'], 2, 
                        np.where(df['home_team_goal_count'] < df['away_team_goal_count'], 1, 
                                 0)) 

# Definindo a variável alvo e os preditores
y = df['result']
X = df[['home_team_encoded', 'away_team_encoded', 'Pre-Match PPG (Home)', 'Pre-Match PPG (Away)', 
        'home_ppg', 'away_ppg', 'home_team_goal_count', 'away_team_goal_count', 'home_team_corner_count', 
        'away_team_corner_count', 'home_team_yellow_cards', 'home_team_red_cards', 
        'away_team_yellow_cards', 'away_team_red_cards', 'home_team_shots', 'away_team_shots', 
        'home_team_shots_on_target', 'away_team_shots_on_target', 'home_team_shots_off_target', 
        'away_team_shots_off_target', 'home_team_fouls', 'away_team_fouls', 'home_team_possession', 
        'away_team_possession', 'Home Team Pre-Match xG', 'Away Team Pre-Match xG', 'team_a_xg', 
        'team_b_xg', 'average_goals_per_match_pre_match', 'btts_percentage_pre_match', 
        'average_corners_per_match_pre_match', 'average_cards_per_match_pre_match']]

# Imputação e padronização
imputer = SimpleImputer(strategy='mean')
scaler = StandardScaler()
X_imputed = imputer.fit_transform(X)
X_scaled = scaler.fit_transform(X_imputed)

# Dividindo dados em treino e teste
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

# Criando e treinando o modelo
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)

# Função para categorizar a probabilidade
def categorize_win_probability(prob):
    if prob < 0.2:
        return "Baixíssimas chances de ganhar"
    elif 0.2 <= prob < 0.4:
        return "Baixas chances de ganhar"
    elif 0.4 <= prob < 0.6:
        return "Médias chances de ganhar"
    elif 0.6 <= prob < 0.8:
        return "Muitas chances de ganhar"
    else:
        return "Grandes chances de ganhar"

def predict_match_result_with_averages(home_team, away_team):
    global imputer, scaler, rf

    # Verificando se o input foi um ID ou nome e buscando o código correspondente
    if isinstance(home_team, str):
        home_team_encoded = df[df['home_team_name'] == home_team]['home_team_encoded'].values[0]
        home_team_name = home_team
    else:
        home_team_encoded = home_team
        home_team_name = df[df['home_team_encoded'] == home_team_encoded]['home_team_name'].values[0]

    if isinstance(away_team, str):
        away_team_encoded = df[df['away_team_name'] == away_team]['away_team_encoded'].values[0]
        away_team_name = away_team
    else:
        away_team_encoded = away_team
        away_team_name = df[df['away_team_encoded'] == away_team_encoded]['away_team_name'].values[0]

    # Continuando com a lógica de previsão
    match_data = df[(df['home_team_encoded'] == home_team_encoded) & (df['away_team_encoded'] == away_team_encoded)].copy()

    if match_data.empty:
        # Cálculo das médias se não houver correspondência de dados exatos
        home_team_stats = df[df['home_team_encoded'] == home_team_encoded].select_dtypes(include=[np.number]).mean()
        away_team_stats = df[df['away_team_encoded'] == away_team_encoded].select_dtypes(include=[np.number]).mean()
        
        match_data = pd.DataFrame({
            'Pre-Match PPG (Home)': [home_team_stats['Pre-Match PPG (Home)']],
            'Pre-Match PPG (Away)': [away_team_stats['Pre-Match PPG (Away)']],
            'home_ppg': [home_team_stats['home_ppg']],
            'away_ppg': [away_team_stats['away_ppg']],
            'home_team_corner_count': [home_team_stats['home_team_corner_count']],
            'away_team_corner_count': [away_team_stats['away_team_corner_count']],
            'home_team_yellow_cards': [home_team_stats['home_team_yellow_cards']],
            'home_team_red_cards': [home_team_stats['home_team_red_cards']],
            'away_team_yellow_cards': [away_team_stats['away_team_yellow_cards']],
            'away_team_red_cards': [away_team_stats['away_team_red_cards']],
            'home_team_shots': [home_team_stats['home_team_shots']],
            'away_team_shots': [away_team_stats['away_team_shots']],
            'home_team_shots_on_target': [home_team_stats['home_team_shots_on_target']],
            'away_team_shots_on_target': [away_team_stats['away_team_shots_on_target']],
            'home_team_shots_off_target': [home_team_stats['home_team_shots_off_target']],
            'away_team_shots_off_target': [away_team_stats['away_team_shots_off_target']],
            'home_team_fouls': [home_team_stats['home_team_fouls']],
            'away_team_fouls': [away_team_stats['away_team_fouls']],
            'home_team_possession': [home_team_stats['home_team_possession']],
            'away_team_possession': [away_team_stats['away_team_possession']],
            'Home Team Pre-Match xG': [home_team_stats['Home Team Pre-Match xG']],
            'Away Team Pre-Match xG': [away_team_stats['Away Team Pre-Match xG']],
            'team_a_xg': [home_team_stats['team_a_xg']],
            'team_b_xg': [away_team_stats['team_b_xg']],
            'average_goals_per_match_pre_match': [(home_team_stats['average_goals_per_match_pre_match'] + away_team_stats['average_goals_per_match_pre_match']) / 2],
            'btts_percentage_pre_match': [(home_team_stats['btts_percentage_pre_match'] + away_team_stats['btts_percentage_pre_match']) / 2],
            'average_corners_per_match_pre_match': [(home_team_stats['average_corners_per_match_pre_match'] + away_team_stats['average_corners_per_match_pre_match']) / 2],
            'average_cards_per_match_pre_match': [(home_team_stats['average_cards_per_match_pre_match'] + away_team_stats['average_cards_per_match_pre_match']) / 2],
            'home_team_goal_count': [0],  
            'away_team_goal_count': [0],  
            'home_team_encoded': [home_team_encoded],
            'away_team_encoded': [away_team_encoded]
        })

    match_data = match_data[X.columns]
    match_data_imputed = imputer.transform(match_data)
    match_data_scaled = scaler.transform(match_data_imputed)

    probabilities = rf.predict_proba(match_data_scaled)[0]
    home_win_prob = probabilities[2]
    draw_prob = probabilities[0]
    away_win_prob = probabilities[1]

    home_team_chance = categorize_win_probability(home_win_prob)
    away_team_chance = categorize_win_probability(away_win_prob)

    result = {
        'home_team_name': home_team_name,
        'away_team_name': away_team_name,
        'Probabilidade de Vitória da Casa': home_win_prob * 100,
        'Chance de Vitória da Casa': home_team_chance,
        'Probabilidade de Empate': draw_prob * 100,
        'Probabilidade de Vitória do Visitante': away_win_prob * 100,
        'Chance de Vitória do Visitante': away_team_chance
    }

    return result


# Interface Streamlit
st.title("Previsão de Resultado da Partida")
st.markdown("Este aplicativo preve os resultados de partidas de futebol com base em dados históricos.")

st.sidebar.header("Configurações da Partida")

# Inputs para time ou ID
home_team_input = st.sidebar.text_input("Nome do time da casa ou código do time:")
away_team_input = st.sidebar.text_input("Nome do time visitante ou código do time:")

if st.sidebar.button('Prever Resultado'):
    try:
        # Convertendo para int se for um código
        home_team = int(home_team_input) if home_team_input.isdigit() else home_team_input
        away_team = int(away_team_input) if away_team_input.isdigit() else away_team_input
        
        resultado = predict_match_result_with_averages(home_team, away_team)
        
        st.subheader(f"Resultado da Previsão: {resultado['home_team_name']} vs {resultado['away_team_name']}")
        
        # Exibição de métricas e probabilidades em formato estilizado
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(label=f"🏠 Vitória do {resultado['home_team_name']}", 
                      value=f"{resultado['Probabilidade de Vitória da Casa']:.2f}%", 
                      delta=resultado['Chance de Vitória da Casa'])

        with col2:
            st.metric(label="⚖️ Empate", value=f"{resultado['Probabilidade de Empate']:.2f}%")

        with col3:
            st.metric(label=f"✈️ Vitória do {resultado['away_team_name']}", 
                      value=f"{resultado['Probabilidade de Vitória do Visitante']:.2f}%", 
                      delta=resultado['Chance de Vitória do Visitante'])

            st.subheader("Distribuição das Probabilidades")
        fig_pizza = go.Figure(data=[go.Pie(
            labels=["Vitória da Casa", "Empate", "Vitória do Visitante"],
            values=[resultado['Probabilidade de Vitória da Casa'], 
                    resultado['Probabilidade de Empate'], 
                    resultado['Probabilidade de Vitória do Visitante']],
            hole=0.3,
            marker=dict(colors=["#1f77b4", "#ff7f0e", "#2ca02c"])  # Alterando as cores
        )])
        fig_pizza.update_layout(title_text="Distribuição das Probabilidades")
        st.plotly_chart(fig_pizza)


    except Exception as e:
        st.error(f"Erro: {str(e)}")
