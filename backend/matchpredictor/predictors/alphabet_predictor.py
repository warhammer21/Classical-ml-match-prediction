from matchpredictor.matchresults.result import Fixture, Outcome, Result
from matchpredictor.predictors.predictor import Predictor, Prediction
from typing import List


class AlphabetPredictor(Predictor):
    def predict(self, fixture: Fixture) -> Prediction:
        home = fixture.home_team.name
        away = fixture.away_team.name

        if home < away:
            return Prediction(outcome=Outcome.HOME)
        elif home > away:
            return Prediction(outcome=Outcome.AWAY)
        else:
            return Prediction(outcome=Outcome.DRAW)


def train_alphabet_predictor(results: List[Result]) -> Predictor:
    # We accept results to match the interface
    # but alphabet predictor doesn't need training data!
    return AlphabetPredictor()