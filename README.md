# Premier League Match Forecaster

This app predicts the chances of a home win, draw or away win for any future Premier League match in the current season. It brings together two of my interests: machine learning and soccer.

It started with a question that comes up often in match commentary: do fouls and cards really change a team's chances? I still remember Liverpool going down to 10 men at Newcastle in the 28th minute in 2023, and somehow winning 2-1 in stoppage time. One match doesn't prove anything, so I wanted to test it with data, using only basic statistics available before kickoff.

![Screenshot of the app](images/app.png)

## Results

Tested on 375 matches from the 2025-2026 season:

| Method | Accuracy |
|---|---|
| Always pick the home team | 42.4% |
| My model | 46.4% |

## How it works

1. Clean six seasons of historic Premier League match data.
2. Work out each team's average goals, points, shots, shots on target over its last 5 matches, using only the information available before kickoff.
3. Train a logistic regression model on 2020-2021 to 2024-2025 season data.
4. Test the model using 2025-2026 season data.
5. Show the chances of a home win, draw or an away win in a Streamlit app.

## Running with Docker

```
git clone https://github.com/srivathsamv/soccer-forecaster.git
cd soccer-forecaster
docker build -t soccer-forecaster .
docker run -p 8501:8501 soccer-forecaster
```

Then open http://localhost:8501

## What I learned

- **Test an idea before trusting it.** I expected a team's recent fouls and cards to improve the predictions, but they didn't. The model without them got 174 of 375 matches right, and the model with them got 172, so I kept the simpler one.
- **Don't let the model see the future.** Each team's averages use only matches played before the one being predicted. Otherwise the results would look better than they really are.
- **Accuracy isn't the whole story.** I also checked whether the percentages could be trusted. When the model gave a draw a 20-30% chance, it happened 26% of the time. But when it gave the away team a 50-60% chance, they won only 36% of the time, across just 28 matches.
- **Draws are really hard to predict.** I tried calling a draw whenever a match looked close, but only 44 of those 191 matches ended in a draw. That's why the app shows all three chances instead of picking a winner.

This is the first version of the idea. Next, I want to see how much richer data can improve it.

## Limits

- It only knows recent form, not injuries, lineups, team strength or player strengths.
- It may be overconfident when it strongly favors the away team to win.
- I compared two models on the 2025-2026 season. They were almost tied (45.9% and 46.4%), so I chose the simpler one. Since I picked it using that same season, 46.4% may be slightly optimistic.

## Future Developments

1. Plan to integrate much more detailed data including more historic seasons to achieve higher accuracy while predicting the win probabilities. Features include using team data, league benchmarks and player form to study the nuances of player impact and team impact on a match.
2. Additional features including custom drag-drop to see the effect of playing different players in the lineup, affecting the match results.
3. Similar prediction models for other leagues in the world including Bundesliga, Ligue-1, La-Liga and Serie A.