



import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------
# 1. Streamlit Page Configuration
# -----------------------------------------

st.set_page_config(
    page_title="Premier League Head-to-Head",
    page_icon="⚽",
    layout="wide"
)

# -----------------------------------------
# 2. Custom Background and Styling
# -----------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #050B08 0%,
        #09291D 48%,
        #123D2A 100%
    );
    color: #FFFFFF;
}

h1 {
    color: #E8C76A !important;
    text-align: center;
    font-size: 38px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #E8C76A !important;
    font-weight: 700 !important;
}

[data-testid="stMetric"] {
    background: rgba(20, 44, 32, 0.9);
    border: 1px solid #A8893C;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}

[data-testid="stMetricValue"] {
    color: #E8C76A !important;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #142C20;
    border-radius: 10px;
}

.stRadio {
    background: rgba(20, 44, 32, 0.8);
    padding: 12px;
    border-radius: 10px;
    border: 1px solid rgba(168, 137, 60, 0.5);
}

[data-testid="stDataFrame"] {
    border: 1px solid #A8893C;
    border-radius: 12px;
}

hr {
    border-color: #A8893C;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# League-wide graph preparation and chart functions
# -----------------------------------------

def create_df(url):
    df_premier = pd.read_csv(url)       # read csv url

    teams = sorted(
        set(df_premier["HomeTeam"]) |
        set(df_premier["AwayTeam"])
    )                                   # sort teams

    records = []                        # blank records

    for team in teams:
        # for records usage
        home_games = df_premier[df_premier["HomeTeam"] == team]

        home_wins = (home_games["FTR"] == "H").sum()
        home_losses = (home_games["FTR"] == "A").sum()
        home_draws = (home_games["FTR"] == "D").sum()

        away_games = df_premier[df_premier["AwayTeam"] == team]

        away_wins = (away_games["FTR"] == "A").sum()
        away_losses = (away_games["FTR"] == "H").sum()
        away_draws = (away_games["FTR"] == "D").sum()

        # for shots usage
        home_goals_for = home_games["FTHG"].sum()
        home_shots_for = home_games["HS"].sum()

        away_goals_for = away_games["FTAG"].sum()
        away_shots_for = away_games["AS"].sum()

        # for shots against usage
        home_goals_against = home_games["FTAG"].sum()
        home_shots_against = home_games["AS"].sum()

        away_goals_against = away_games["FTHG"].sum()
        away_shots_against = away_games["HS"].sum()

        # for shots on target usage
        home_sot = home_games["HST"].sum()
        away_sot = away_games["AST"].sum()

        # for shots on target against usage
        home_sot_against = home_games["AST"].sum()
        away_sot_against = away_games["HST"].sum()

        # for corner usage
        home_corn = home_games["HC"].sum()
        home_corn_allowed = home_games["AC"].sum()

        away_corn = away_games["AC"].sum()
        away_corn_allowed = away_games["HC"].sum()

        # for foul usage
        home_fouls = home_games["HF"].sum()
        home_yellows = home_games["HY"].sum()
        home_reds = home_games["HR"].sum()

        away_fouls = away_games["AF"].sum()
        away_yellows = away_games["AY"].sum()
        away_reds = away_games["AR"].sum()

        records.append({
            "Team": team,
            "Wins": home_wins + away_wins,
            "Losses": home_losses + away_losses,
            "Draws": home_draws + away_draws,
            "Games": len(home_games) + len(away_games),
            "Home Games": len(home_games),
            "Home Win Percentage": (home_wins / (home_wins + home_draws + home_losses)).round(3),
            "Home Point Percentage": ((home_wins + home_draws) / (home_wins + home_draws + home_losses)).round(3),
            "Road Games": len(away_games),
            "Road Win Percentage": (away_wins / (away_wins + away_draws + away_losses)).round(3),
            "Road Point Percentage": ((away_wins + away_draws) / (away_wins + away_draws + away_losses)).round(3),
            "Shots Home": home_shots_for,
            "Goals Home": home_goals_for,
            "Home Shots per Goal": home_shots_for / home_goals_for if home_goals_for > 0 else 0,
            "Home Shots per Game": home_shots_for / (len(home_games) if len(home_games) > 0 else 1),
            "Shots Away": away_shots_for,
            "Goals Away": away_goals_for,
            "Away Shots per Goal": away_shots_for / away_goals_for if away_goals_for > 0 else 0,
            "Away Shots per Game": away_shots_for / (len(away_games) if len(away_games) > 0 else 1),
            "Shots Allowed Home": home_shots_against,
            "Goals Allowed Home": home_goals_against,
            "Home Opp Shots per Goal": home_shots_against / home_goals_against if home_goals_against > 0 else 0,
            "Home Opp Shots per Game": home_shots_against / (len(home_games) if len(home_games) > 0 else 1),
            "Shots Allowed Away": away_shots_against,
            "Goals Allowed Away": away_goals_against,
            "Away Opp Shots per Goal": away_shots_against / away_goals_against if away_goals_against > 0 else 0,
            "Away Opp Shots per Game": away_shots_against / (len(away_games) if len(away_games) > 0 else 1),
            "Shots on Target Home": home_sot,
            "Percent SOT Home": home_sot / home_shots_for if home_shots_for > 0 else 0,
            "Shots on Target Away": away_sot,
            "Percent SOT Away": away_sot / away_shots_for if away_shots_for > 0 else 0,
            "SOT Allowed Home": home_sot_against,
            "Percent SOT Allowed Home": home_sot_against / home_shots_against if home_shots_against > 0 else 0,
            "SOT Allowed Away": away_sot_against,
            "Percent SOT Allowed Away": away_sot_against / away_shots_against if away_shots_against > 0 else 0,
            "Corners Home": home_corn,
            "Corners Home per Game": home_corn / len(home_games) if len(home_games) > 0 else np.nan,
            "Corners Away": away_corn,
            "Corners Away per Game": away_corn / len(away_games) if len(away_games) > 0 else np.nan,
            "Corners Allowed Home": home_corn_allowed,
            "Corners Allowed Home per Game": home_corn_allowed / len(home_games) if len(home_games) > 0 else np.nan,
            "Corners Allowed Away": away_corn_allowed,
            "Corners Allowed Away per Game": away_corn_allowed / len(away_games) if len(away_games) > 0 else np.nan,
            "Fouls": home_fouls + away_fouls,
            "Yellows": home_yellows + away_yellows,
            "Yellows per Game": (home_yellows + away_yellows) / (len(home_games) + len(away_games)) if (len(home_games) + len(away_games)) > 0 else np.nan,
            "Reds": home_reds + away_reds,
            "Reds per Game": (home_reds + away_reds) / (len(home_games) + len(away_games)) if (len(home_games) + len(away_games)) > 0 else np.nan,
            "Booking Points": (home_yellows + away_yellows) * 10 + (home_reds + away_reds) * 25,
            "Booking Points per Game": ((home_yellows + away_yellows) * 10 + (home_reds + away_reds) * 25) / (len(home_games) + len(away_games)) if (len(home_games) + len(away_games)) > 0 else np.nan
        })

    df = pd.DataFrame(records)

    # Only show teams with at least 260 matches in league-wide analytics.
    df = df.loc[df["Games"] >= 260].copy()

    # round shots per goal
    df["Home Shots per Goal"] = df["Home Shots per Goal"].round(2)
    df["Home Shots per Game"] = df["Home Shots per Game"].round(2)
    df["Away Shots per Goal"] = df["Away Shots per Goal"].round(2)
    df["Away Shots per Game"] = df["Away Shots per Game"].round(2)

    # round opponent shots per goal
    df["Home Opp Shots per Goal"] = df["Home Opp Shots per Goal"].round(
        2)
    df["Home Opp Shots per Game"] = df["Home Opp Shots per Game"].round(
        2)
    df["Away Opp Shots per Goal"] = df["Away Opp Shots per Goal"].round(
        2)
    df["Away Opp Shots per Game"] = df["Away Opp Shots per Game"].round(
        2)

    # round shots on target
    df["Percent SOT Home"] = df["Percent SOT Home"].round(2)
    df["Percent SOT Away"] = df["Percent SOT Away"].round(2)

    # round shots on target against
    df["Percent SOT Allowed Home"] = df["Percent SOT Allowed Home"].round(
        2)
    df["Percent SOT Allowed Away"] = df["Percent SOT Allowed Away"].round(
        2)

    # round corners
    df["Corners Home per Game"] = df["Corners Home per Game"].round(
        1)
    df["Corners Away per Game"] = df["Corners Away per Game"].round(
        1)
    df["Corners Allowed Home per Game"] = df["Corners Allowed Home per Game"].round(
        1)
    df["Corners Allowed Away per Game"] = df["Corners Allowed Away per Game"].round(
        1)

    # round fouls
    df["Yellows per Game"] = df["Yellows per Game"].round(2)
    df["Reds per Game"] = df["Reds per Game"].round(2)
    df["Booking Points per Game"] = df["Booking Points per Game"].round(
        2)

    return df


# Creating the graph code

# Record Splits With One Bar
def record_splits_graph(df):
    df = df.sort_values(
        "Wins",
        ascending=False
    ).reset_index(drop=True)

    fig = px.bar(
        df,
        x="Team",
        y=["Wins", "Losses", "Draws"],
        title="Premier League Record Splits, 2019 - 2026",
        labels={
            "Team": "Team",
            "value": "Games Played",
            "variable": "Result"
        },
        barmode="relative"
    )

    fig.update_traces(
        hovertemplate="<b>%{fullData.name}</b><br>" +
        "%{y}" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_title="Team",
        yaxis_title="Games Played",
        xaxis_tickangle=-45,
        legend_title="Result",
        width=1100,
        height=650,
        hovermode="x unified"
    )

    return fig


# Record splits with three separate bars

def record_splits_single_graph(df):
    df = df.sort_values(
        "Wins",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=["Wins", "Losses", "Draws"],
        var_name="Result",
        value_name="Number of Games"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Number of Games",
        color="Result",
        barmode="group",
        title="Premier League Wins/Losses/Ties, 2019 - 2022",
        category_orders={
            "Team": df["Team"].tolist(),
            "Result": ["Wins", "Draws", "Losses"]
        },
        color_discrete_map={
            "Wins": "#2E8B57",
            "Losses": "#D9534F",
            "Draws": "#F0AD4E"
        }
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_title="Team",
        yaxis_title="Number of Games",
        xaxis_tickangle=-45,
        width=1100,
        height=650,
        legend_title="Match Result",
        template="plotly_white"
    )

    return fig


# Home vs Road win percentage graph
def win_percentage_graph(df):
    df = df.sort_values(
        "Home Win Percentage",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=["Home Win Percentage", "Road Win Percentage"],
        var_name="Location",
        value_name="Win Percentage"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Win Percentage",
        color="Location",
        barmode="group",
        title="Home vs Road Win Percentage",
        category_orders={
            "Team": df["Team"].tolist(),
            "Location": ["Home Win Percentage", "Road Win Percentage"]
        },
        color_discrete_map={
            "Home Win Percentage": "#2a459a",
            "Road Win Percentage": "#d73c23"
        },
        labels={
            "Team": "Team",
            "Win Percentage": "Win Percentage",
            "Location": "Match Location"
        },
        hover_data={
            "Win Percentage": ":.1%",
            "Team": True
        }
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.1%}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        yaxis_tickformat=".0%",
        yaxis_title="Win Percentage",
        xaxis_title="Team",
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# Home vs Road point percentage graph
def point_percentage_graph(df):
    df = df.sort_values(
        "Home Point Percentage",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=["Home Point Percentage", "Road Point Percentage"],
        var_name="Location",
        value_name="Point Percentage"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Point Percentage",
        color="Location",
        barmode="group",
        title="Home vs Road Point Percentage",
        category_orders={
            "Team": df["Team"].tolist(),
            "Location": ["Home Point Percentage", "Road Point Percentage"]
        },
        color_discrete_map={
            "Home Point Percentage": "#2a459a",
            "Road Point Percentage": "#d73c23"
        },
        labels={
            "Team": "Team",
            "Point Percentage": "Point Percentage",
            "Location": "Match Location"
        },
        hover_data={
            "Point Percentage": ":.1%",
            "Team": True
        }
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.1%}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        yaxis_tickformat=".0%",
        yaxis_title="Point Percentage",
        xaxis_title="Team",
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# Shots graph
def shots_graph(df):
    df = df.sort_values(
        "Home Shots per Game",
        ascending=False
    ).reset_index(drop=True)

    fig = go.Figure()

    # Home: Shots per Goal (bottom)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Home Shots per Goal"],
        name="Home Shots per Goal",
        marker_color="#274bfc",
        offsetgroup="Home"
    ))

    # Home: Shots per Game (top)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Home Shots per Game"] - df["Home Shots per Goal"],
        base=df["Home Shots per Goal"],
        name="Home Shots per Game",
        marker_color="#648fff",
        offsetgroup="Home"
    ))

    # Away: Shots per Goal (bottom)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Away Shots per Goal"],
        name="Away Shots per Goal",
        marker_color="#98165d",
        offsetgroup="Away"
    ))

    # Away: Shots per Game (top)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Away Shots per Game"] - df["Away Shots per Goal"],
        base=df["Away Shots per Goal"],
        name="Away Shots per Game",
        marker_color="#ff007d",
        offsetgroup="Away"
    ))

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.2f}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        barmode="group",
        title="Premier League Shots 2019 - 2026",
        xaxis_title="Team",
        yaxis_title="Shots",
        xaxis_tickangle=-45,
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# Shots allowed graph
def shots_against_graph(df):
    df = df.sort_values(
        "Home Opp Shots per Game",
        ascending=True
    ).reset_index(drop=True)

    fig = go.Figure()

    # Home: Shots per Goal (bottom)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Home Opp Shots per Goal"],
        name="Home Opp Shots per Goal",
        marker_color="#274bfc",
        offsetgroup="Home"
    ))

    # Home: Shots per Game (top)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Home Opp Shots per Game"] - df["Home Opp Shots per Goal"],
        base=df["Home Opp Shots per Goal"],
        name="Home Opp Shots per Game",
        marker_color="#648fff",
        offsetgroup="Home"
    ))

    # Away: Shots per Goal (bottom)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Away Opp Shots per Goal"],
        name="Away Opp Shots per Goal",
        marker_color="#98165d",
        offsetgroup="Away"
    ))

    # Away: Shots per Game (top)
    fig.add_trace(go.Bar(
        x=df["Team"],
        y=df["Away Opp Shots per Game"] - df["Away Opp Shots per Goal"],
        base=df["Away Opp Shots per Goal"],
        name="Away Opp Shots per Game",
        marker_color="#ff007d",
        offsetgroup="Away"
    ))

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.2f}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        barmode="group",
        title="Premier League Shots Against 2019 - 2026",
        xaxis_title="Team",
        yaxis_title="Shots",
        xaxis_tickangle=-45,
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# shots on target graph
def sot_graph(df):
    df = df.sort_values(
        "Percent SOT Home",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=["Percent SOT Home", "Percent SOT Away"],
        var_name="Location",
        value_name="Shots on Target Percentage"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Shots on Target Percentage",
        color="Location",
        barmode="group",
        title="Home vs Road Percentage of Shots on Target",
        category_orders={
            "Team": df["Team"].tolist(),
            "Location": ["Percent SOT Home", "Percent SOT Away"]
        },
        color_discrete_map={
            "Percent SOT Home": "#6314b5",
            "Percent SOT Away": "#f25050"
        },
        labels={
            "Team": "Team",
            "Shots on Target Percentage": "Shots on Target Percentage",
            "Location": "Match Location"
        },
        hover_data={
            "Shots on Target Percentage": ":.1%",
            "Team": True
        }
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.1%}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        yaxis_tickformat=".0%",
        yaxis_title="Shots on Target Percentage",
        xaxis_title="Team",
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# shots on target against graph
def sot_against_graph(df):
    df = df.sort_values(
        "Percent SOT Allowed Home",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=[
            "Percent SOT Allowed Home",
            "Percent SOT Allowed Away"
        ],
        var_name="Location",
        value_name="Shots on Target Percentage"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Shots on Target Percentage",
        color="Location",
        barmode="group",
        title="Home vs Road Percentage of Shots on Target Allowed",
        category_orders={
            "Team": df["Team"].tolist(),
            "Location": [
                "Percent SOT Allowed Home",
                "Percent SOT Allowed Away"
            ]
        },
        color_discrete_map={
            "Percent SOT Allowed Home": "#6314b5",
            "Percent SOT Allowed Away": "#f25050"
        },
        labels={
            "Team": "Team",
            "Shots on Target Percentage": "Shots on Target Percentage",
            "Location": "Match Location"
        },
        hover_data={
            "Shots on Target Percentage": ":.1%",
            "Team": True
        }
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.1%}<br>" +
        "<extra></extra>"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        yaxis_tickformat=".0%",
        yaxis_title="Shots on Target Percentage",
        xaxis_title="Team",
        width=1100,
        height=650,
        template="plotly_white",
        showlegend=False
    )

    return fig


# corner kicks graph
def home_corners_graph(df):
    df = df.sort_values(
        "Corners Home per Game",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=[
            "Corners Home per Game",
            "Corners Allowed Home per Game"
        ],
        var_name="Category",
        value_name="Corners per Game"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Corners per Game",
        color="Category",
        barmode="group",
        color_discrete_map={
            "Corners Home per Game": "#6314b5",
            "Corners Allowed Home per Game": "#f25050"
        },
        title="Corners Had vs Allowed at Home",
        labels={
            "Category": "",
            "Corners per Game": "Corners per Game"
        }
    )

    fig.update_layout(
        width=1100,
        height=600,
        xaxis_tickangle=-45,
        showlegend=False,
        template="plotly_white"
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.2f}<br>" +
        "<extra></extra>"
    )

    return fig


# corners allowed graph
def away_corners_graph(df):
    df = df.sort_values(
        "Corners Away per Game",
        ascending=False
    ).reset_index(drop=True)

    # Convert DataFrame to long format
    df_long = df.melt(
        id_vars="Team",
        value_vars=[
            "Corners Away per Game",
            "Corners Allowed Away per Game"
        ],
        var_name="Category",
        value_name="Corners per Game"
    )

    # Create grouped bar chart
    fig = px.bar(
        df_long,
        x="Team",
        y="Corners per Game",
        color="Category",
        barmode="group",
        color_discrete_map={
            "Corners Away per Game": "#6314b5",
            "Corners Allowed Away per Game": "#f25050"
        },
        title="Corners Had vs Allowed Away",
        labels={
            "Category": "",
            "Corners per Game": "Corners per Game"
        }
    )

    fig.update_layout(
        width=1100,
        height=600,
        xaxis_tickangle=-45,
        showlegend=False,
        template="plotly_white"
    )

    fig.update_traces(
        hovertemplate="<b>%{x}</b><br>" +
        "%{fullData.name}: %{y:.2f}<br>" +
        "<extra></extra>"
    )

    return fig


# booking points graph
def booking_points_graph(df):
    average = df["Booking Points per Game"].mean()

    df = df.copy()
    df["Difference"] = df["Booking Points per Game"] - average

    # Sort teams by difference
    df_sorted = df.sort_values(
        "Difference"
    )

    # Create horizontal bar chart
    fig = px.bar(
        df_sorted,
        x="Difference",
        y="Team",
        orientation="h",
        color="Difference",
        color_continuous_scale=[
            "#2E8B57",  # Below average
            "#D9534F"   # Above average
        ],
        color_continuous_midpoint=0,
        title="Booking Points Difference from League Average",
        labels={
            "Difference": "Difference from League Average",
            "Team": ""
        }
    )

    fig.update_layout(
        width=1000,
        height=800,
        coloraxis_showscale=False,
        template="plotly_white"
    )

    fig.update_traces(
        hovertemplate="<b>%{y}</b><br>" +
        "Difference: %{x:+.2f}<br>" +
        "<extra></extra>"
    )

    # Add league-average reference line
    fig.add_vline(
        x=0,
        line_color="black",
        line_width=1
    )

    return fig


# yellow card graph
def yellow_card_graph(df):
    average = df["Yellows per Game"].mean()

    df = df.copy()
    df["Difference"] = df["Yellows per Game"] - average

    # Sort teams by difference
    df_sorted = df.sort_values(
        "Difference"
    )

    # Create horizontal bar chart
    fig = px.bar(
        df_sorted,
        x="Difference",
        y="Team",
        orientation="h",
        color="Difference",
        color_continuous_scale=[
            "#2E8B57",  # Below average
            "#D9534F"   # Above average
        ],
        color_continuous_midpoint=0,
        title="Yellows Difference from League Average",
        labels={
            "Difference": "Difference from League Average",
            "Team": ""
        }
    )

    fig.update_layout(
        width=1000,
        height=800,
        coloraxis_showscale=False,
        template="plotly_white"
    )

    fig.update_traces(
        hovertemplate="<b>%{y}</b><br>" +
        "Difference: %{x:+.2f}<br>" +
        "<extra></extra>"
    )

    # Add league-average reference line
    fig.add_vline(
        x=0,
        line_color="black",
        line_width=1
    )

    return fig

@st.cache_data(show_spinner="Loading league-wide statistics...")
def load_league_stats():
    url = "https://raw.githubusercontent.com/hankike/Premier_Prediction/refs/heads/main/data/cleaned_premier.csv"
    return create_df(url)


# -----------------------------------------
# 3. Load Dataset
# -----------------------------------------

@st.cache_data
def load_data():

    url = "https://raw.githubusercontent.com/kkathait/D501_Final_Project/refs/heads/main/combined_data.csv"

    return pd.read_csv(url)


df = load_data()


# -----------------------------------------
# 4. Convert Date Column
# -----------------------------------------

df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True,
    errors="coerce"
)

# Remove rows with missing dates
df = df.dropna(subset=["Date"]).copy()


# -----------------------------------------
# 5. Identify Starting Year of Each Season
# -----------------------------------------

season_start = np.where(
    df["Date"].dt.month >= 8,
    df["Date"].dt.year,
    df["Date"].dt.year - 1
)

season_start = pd.Series(
    season_start,
    index=df.index
)


# -----------------------------------------
# 6. Create Season Labels
# -----------------------------------------

df["Season"] = (
    season_start.astype(str) + "/" +
    (season_start + 1).astype(str).str[-2:]
)


# -----------------------------------------
# 7. Check Season Counts and Date Ranges
# -----------------------------------------

season_counts = df.groupby("Season").size()

season_date_ranges = df.groupby("Season")["Date"].agg(
    ["min", "max"]
)

# Display in terminal / console
print("\nNumber of matches per season:")
print(season_counts)

print("\nDate ranges for each season:")
print(season_date_ranges)


# -----------------------------------------
# 8. Separate Dataset by Season
# -----------------------------------------

seasons = {
    season: data.copy()
    for season, data in df.groupby("Season")
}


# -----------------------------------------
# 9. Application Title
# -----------------------------------------

st.title("Premier League Head-to-Head Match History")


# -----------------------------------------
# 10. Season Overview
# -----------------------------------------

st.subheader("Premier League Season Overview")

season_overview = season_date_ranges.copy()

season_overview["Matches"] = season_counts

season_overview = season_overview.reset_index()

season_overview = season_overview.rename(
    columns={
        "min": "Start Date",
        "max": "End Date"
    }
)

season_overview = season_overview.sort_values(
    "Season",
    ascending=False
)

st.dataframe(
    season_overview,
    use_container_width=True,
    hide_index=True
)


# -----------------------------------------
# 11. Team Selection
# -----------------------------------------

# Count each team's home and away appearances across all seasons.
MIN_TEAM_MATCHES = 260
team_match_counts = (
    df["HomeTeam"].value_counts().add(
        df["AwayTeam"].value_counts(), fill_value=0
    )
)

teams = sorted(
    team_match_counts[team_match_counts >= MIN_TEAM_MATCHES].index.tolist()
)

if len(teams) < 2:
    st.error("Fewer than two teams have played at least 260 matches.")
    st.stop()

st.caption("Only teams with at least 260 matches across all seasons are available for selection.")

col1, col2 = st.columns(2)

with col1:

    team1 = st.selectbox(
        "Select Team 1",
        teams
    )

with col2:

    team2_options = [
        team for team in teams
        if team != team1
    ]

    team2 = st.selectbox(
        "Select Team 2",
        team2_options
    )


# -----------------------------------------
# 12. Home Team Selection
# -----------------------------------------

home_team = st.radio(
    "Who is the Home Team?",
    [team1, team2]
)

away_team = (
    team2 if home_team == team1 else team1
)

st.write(f"**Home Team:** {home_team}")

st.write(f"**Away Team:** {away_team}")


# ==============================================================
# MODEL INTEGRATION: LIGHTGBM AND XGBOOST MATCH PREDICTIONS
# Original head-to-head and league-wide analytics remain unchanged.
# MODEL 1: LightGBM code lives in modelpredictive.py.
# MODEL 2: XGBoost code lives in xgboost_model.py.
# XGBoost imports shared pre-match features from modelpredictive.py.
# ==============================================================

from modelpredictive import train_model as train_lightgbm_model
from modelpredictive import predict_match as predict_lightgbm_match
from model import train_model as train_xgboost_model
from model import predict_match as predict_xgboost_match


# MODEL 1: LightGBM - train once per dataset; reuse across Streamlit reruns.
@st.cache_resource(show_spinner="Training LightGBM match prediction model...")
def load_lightgbm_model():
    return train_lightgbm_model(load_data())


# MODEL 2: XGBoost - train once per dataset; reuse across Streamlit reruns.
@st.cache_resource(show_spinner="Training XGBoost match prediction model...")
def load_xgboost_model():
    return train_xgboost_model(load_data())


# STREAMLIT INTEGRATION: use the existing home_team / away_team selectors.
st.divider()
st.header("Premier League Match Predictions")
st.caption("Both models use historical completed matches to estimate home win, draw, and away win probabilities.")
st.write(f"**Selected fixture:** {home_team} (Home) vs {away_team} (Away)")

prediction_model_choice = st.selectbox(
    "Select prediction model",
    ["Both Models", "Model 1: LightGBM", "Model 2: XGBoost"],
)

if st.button("Predict Match", type="primary"):
    requested_models = (
        ["LightGBM", "XGBoost"] if prediction_model_choice == "Both Models"
        else ["LightGBM"] if prediction_model_choice == "Model 1: LightGBM"
        else ["XGBoost"]
    )
    for model_name in requested_models:
        try:
            if model_name == "LightGBM":
                # MODEL 1: LightGBM prediction (modelpredictive.py)
                fitted_model, metrics, team_states, model_teams = load_lightgbm_model()
                prediction = predict_lightgbm_match(
                    fitted_model, home_team, away_team, team_states, model_teams
                )
            else:
                # MODEL 2: XGBoost prediction (xgboost_model.py)
                fitted_model, metrics, team_states, model_teams = load_xgboost_model()
                prediction = predict_xgboost_match(
                    fitted_model, home_team, away_team, team_states, model_teams
                )

            st.subheader(f"{model_name} Prediction")
            outcome_text = {
                "H": f"{home_team} win",
                "D": "Draw",
                "A": f"{away_team} win",
            }
            st.write(f"**Most likely result:** {outcome_text[prediction['outcome']]}")
            p1, p2, p3 = st.columns(3)
            p1.metric(f"{home_team} Win", f"{prediction['home_win_probability']:.1%}")
            p2.metric("Draw", f"{prediction['draw_probability']:.1%}")
            p3.metric(f"{away_team} Win", f"{prediction['away_win_probability']:.1%}")
            st.caption(
                f"Chronological holdout: accuracy {metrics['accuracy']:.1%} | "
                f"macro F1 {metrics['macro_f1']:.3f} | "
                f"log loss {metrics['log_loss']:.3f} | "
                f"test matches {int(metrics['test_matches'])}"
            )
        except (ValueError, KeyError) as exc:
            st.error(f"{model_name} could not predict this fixture: {exc}")
        except Exception as exc:
            st.error(f"{model_name} could not be loaded or trained: {exc}")




# -----------------------------------------
# 13. Season Selection
# -----------------------------------------

st.subheader("Select Season")

available_seasons = sorted(
    df["Season"].dropna().unique(),
    reverse=True
)

selected_season = st.selectbox(
    "Choose a Season",
    ["All Seasons"] + available_seasons
)


# -----------------------------------------
# 14. Filter Matches
# -----------------------------------------

matches = df[
    (df["HomeTeam"] == home_team) &
    (df["AwayTeam"] == away_team)
].copy()


if selected_season != "All Seasons":

    matches = matches[
        matches["Season"] == selected_season
    ]


# -----------------------------------------
# 15. Match Summary
# -----------------------------------------

st.subheader("Match Summary")

st.write(
    f"These teams have played **{len(matches)}** times "
    f"with **{home_team} at home** and "
    f"**{away_team} away** "
    f"during **{selected_season}**."
)


if len(matches) == 0:

    st.warning(
        "No matches found for this selection."
    )

else:

    # -----------------------------------------
    # 16. Determine Match Winner
    # -----------------------------------------

    def winner(row):

        if row["FTR"] == "H":
            return row["HomeTeam"]

        elif row["FTR"] == "A":
            return row["AwayTeam"]

        else:
            return "Draw"


    matches["Winner"] = matches.apply(
        winner,
        axis=1
    )


    # -----------------------------------------
    # 17. Identify Red Card Columns
    # -----------------------------------------

    home_red_col = None
    away_red_col = None

    for col in ["HR", "HomeRedCards"]:

        if col in matches.columns:

            home_red_col = col
            break


    for col in ["AR", "AwayRedCards"]:

        if col in matches.columns:

            away_red_col = col
            break


    # -----------------------------------------
    # 18. Match History
    # -----------------------------------------

    st.subheader("Match History")

    display_cols = [
        "Season",
        "Date",
        "HomeTeam",
        "AwayTeam",
        "FTHG",
        "FTAG",
        "Winner"
    ]

    if home_red_col:
        display_cols.append(home_red_col)

    if away_red_col:
        display_cols.append(away_red_col)


    rename_dict = {
        "FTHG": "Home Goals",
        "FTAG": "Away Goals",
        "HR": "Home Red Cards",
        "AR": "Away Red Cards",
        "HomeRedCards": "Home Red Cards",
        "AwayRedCards": "Away Red Cards"
    }


    st.dataframe(
        matches[display_cols]
        .sort_values(
            "Date",
            ascending=False
        )
        .rename(columns=rename_dict),
        use_container_width=True,
        hide_index=True
    )


    # -----------------------------------------
    # 19. Head-to-Head Statistics
    # -----------------------------------------

    st.subheader("Head-to-Head Statistics")

    home_team_goals = matches["FTHG"].sum()

    away_team_goals = matches["FTAG"].sum()

    home_wins = (
        matches["FTR"] == "H"
    ).sum()

    away_wins = (
        matches["FTR"] == "A"
    ).sum()

    draws = (
        matches["FTR"] == "D"
    ).sum()


    col1, col2, col3 = st.columns(3)

    col1.metric(
        f"{home_team} Wins",
        home_wins
    )

    col2.metric(
        "Draws",
        draws
    )

    col3.metric(
        f"{away_team} Wins",
        away_wins
    )


    # -----------------------------------------
    # 20. Goal Totals
    # -----------------------------------------

    st.subheader("Goal Totals")

    goal_col1, goal_col2 = st.columns(2)

    goal_col1.metric(
        f"{home_team} Goals",
        home_team_goals
    )

    goal_col2.metric(
        f"{away_team} Goals",
        away_team_goals
    )


    # -----------------------------------------
    # 21. Red Card Statistics
    # -----------------------------------------

    if home_red_col and away_red_col:

        st.subheader("Red Cards")

        red1, red2 = st.columns(2)

        red1.metric(
            f"{home_team} Red Cards",
            matches[home_red_col].sum()
        )

        red2.metric(
            f"{away_team} Red Cards",
            matches[away_red_col].sum()
        )


    # -----------------------------------------
    # 22. Season-by-Season Statistics
    # -----------------------------------------

    st.subheader("Season-by-Season Comparison")

    season_stats = matches.groupby("Season").agg(

        Matches=("FTR", "count"),

        Home_Wins=(
            "FTR",
            lambda x: (x == "H").sum()
        ),

        Draws=(
            "FTR",
            lambda x: (x == "D").sum()
        ),

        Away_Wins=(
            "FTR",
            lambda x: (x == "A").sum()
        ),

        Home_Goals=("FTHG", "sum"),

        Away_Goals=("FTAG", "sum")

    ).reset_index()


    season_stats = season_stats.sort_values(
        "Season",
        ascending=False
    )


    st.dataframe(
        season_stats,
        use_container_width=True,
        hide_index=True
    )


    # -----------------------------------------
    # 23. End of Application
    # -----------------------------------------

    st.success(
        "Head-to-head analysis completed successfully!"
    )


# -----------------------------------------
# 24. League-Wide Analytics
# -----------------------------------------
st.divider()
st.header("Premier League-Wide Analytics")
st.caption("These charts use cleaned_premier.csv and include only teams with at least 260 matches in that dataset, independently of the head-to-head selections above.")

chart_functions = {
    "Record Splits (Stacked)": record_splits_graph,
    "Record Splits (Grouped)": record_splits_single_graph,
    "Home vs Away Win Percentage": win_percentage_graph,
    "Home vs Away Point Percentage": point_percentage_graph,
    "Shots For": shots_graph,
    "Shots Against": shots_against_graph,
    "Shots on Target Percentage": sot_graph,
    "Shots on Target Allowed Percentage": sot_against_graph,
    "Home Corners": home_corners_graph,
    "Away Corners": away_corners_graph,
    "Booking Points vs League Average": booking_points_graph,
    "Yellow Cards vs League Average": yellow_card_graph,
}

selected_chart = st.selectbox("Choose a league-wide graph", list(chart_functions))
try:
    league_df = load_league_stats()
    chart = chart_functions[selected_chart](league_df)
    chart.update_layout(
        autosize=True,
        width=None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E8C76A"),
        title_font=dict(color="#E8C76A"),
        legend=dict(font=dict(color="#E8C76A")),
    )
    st.plotly_chart(chart, use_container_width=True)
    with st.expander("View league-wide team statistics"):
        st.dataframe(league_df, use_container_width=True, hide_index=True)
except Exception as exc:
    st.error(f"Unable to load league-wide analytics: {exc}")


