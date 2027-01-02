# NFL Win Probability Model

## Question
This model predicts the chance that the team with possession of the ball will win, given the score difference, time remaining, down, yards to go, field position and timeouts left for both teams.

## Data
The data is nflverse play-by-play data loaded with `nflreadpy`. I trained the models on the 2015–2022 seasons, validated them on the 2023 season, and ran the final test on the 2024 and 2025 seasons.

## Method
I used seven features: score difference, time remaining, down, yards to go, field position, and each team's remaining timeouts.

I compared three models:
- A baseline logistic regression using all seven features
- A slightly modified logistic regression that combines score and time remaining, to account for large leads being worth more as time runs out
- A gradient boosting model using the original seven features

Gradient boosting won because it had the lowest log loss on the 2023 season.

## Results
| Metric | 2024–2025 test |
|---|---|
| Log loss | 0.487 |
| Brier score | 0.165 |
| Accuracy | 73.8% |

## Limitations
The model doesn't know external factors like weather and stadium, or the talent level of the players. It also judges each play on its own, with no memory of earlier plays.
