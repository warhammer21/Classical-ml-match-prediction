from unittest import TestCase
from matchpredictor.evaluation.evaluator import Evaluator
from matchpredictor.matchresults.results_provider import training_results, validation_results
from matchpredictor.predictors.svm_predictor import SupportVectorPredictor,train_svm_predictor
from test.predictors import csv_location
#

from unittest import TestCase
from matchpredictor.evaluation.evaluator import Evaluator
from matchpredictor.matchresults.results_provider import training_results, validation_results
from matchpredictor.predictors.alphabet_predictor import AlphabetPredictor,train_alphabet_predictor
from test.predictors import csv_location
#
#
import time
from typing import Iterable, Tuple

class TestSVMPredictor(TestCase):
    def test_accuracy(self) -> None:
        training_data = training_results(csv_location, 2019, result_filter=lambda result: result.season >= 2015)
        validation_data = validation_results(csv_location, 2019)
        # print(training_data[:5])
        # print('xx' * 20)
        # print(validation_data[:5])

        #print('alphatbet predictor object',predictor)
        predictor = train_svm_predictor(training_data)
        # print(predictor)
        #
        accuracy, _ = Evaluator(predictor).measure_accuracy(validation_data)
        #
        self.assertGreaterEqual(accuracy, .33)
