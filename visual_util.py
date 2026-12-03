import pandas as pd
import plotly.express as px

# Big Beautiful Table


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

    fig.show()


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

    fig.show()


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

    fig.show()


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

    fig.show()
