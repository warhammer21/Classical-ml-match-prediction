# Classical ML Match Prediction Platform

A full-stack football match prediction platform built with Python, Flask, React, and classical machine learning models.

The project was designed as a modular software system rather than a collection of isolated ML notebooks or scripts. The focus is on clean architecture, interchangeable prediction strategies, object-oriented domain modeling, and maintainable engineering design.

The platform supports multiple prediction approaches — including Linear Regression, SVM-based predictors, simulation models, and heuristic baselines — exposed through backend APIs and visualized through a typed React frontend.

---

# Project Goals

The primary goal of this project is to explore how machine learning systems can be structured using production-oriented engineering principles.

The repository emphasizes:
- modular architecture
- separation of concerns
- extensibility
- reusable prediction pipelines
- clean API boundaries
- typed frontend/backend communication
- evaluation and benchmarking workflows

rather than simply training a single prediction model.

---

# Engineering Design

## Predictor Abstraction Layer

Prediction strategies are implemented behind a shared predictor interface.

```text
predictors/
    predictor.py
    linear_regression_predictor.py
    svm_predictor.py
    simulation_predictor.py
    past_results_predictor.py
    alphabet_predictor.py
    home_predictor.py
```

This architecture allows new prediction models to be added without modifying the API or frontend layers.

The backend can evaluate multiple prediction strategies interchangeably while maintaining a consistent contract between components.

---

## Object-Oriented Domain Modeling

Instead of passing loosely structured dictionaries throughout the application, the backend models football concepts as explicit domain objects.

Examples include:
- match results
- forecast requests
- predictor responses
- team entities
- evaluation reports

This improves:
- maintainability
- readability
- extensibility
- testing isolation
- separation between infrastructure and prediction logic

The system avoids tightly coupled procedural code by separating:
- data providers
- forecasting APIs
- prediction engines
- evaluation/reporting workflows

into independent modules.

---

## Separation of Concerns

The repository is divided into focused layers:

```text
Frontend UI
    ↓
API Layer
    ↓
Prediction Services
    ↓
Predictor Implementations
    ↓
Evaluation & Reporting
```

Each layer has clearly scoped responsibilities.

For example:
- API modules expose forecasting endpoints
- providers retrieve and prepare data
- predictors focus only on prediction logic
- evaluators benchmark model performance
- frontend components remain independent of ML implementation details

---

## Extensibility

The system was designed so additional predictors can be integrated with minimal changes to surrounding infrastructure.

New models can reuse:
- evaluation tooling
- reporting pipelines
- frontend workflows
- forecasting APIs

without requiring architectural rewrites.

---

## Typed Frontend Architecture

The frontend uses:
- React
- TypeScript
- typed API integrations
- isolated state containers

rather than loosely structured client-side state handling.

This mirrors the backend philosophy of maintaining explicit contracts between layers instead of relying on implicit dynamic structures.

---

# Machine Learning Pipeline

The training workflow:
1. Encodes teams using one-hot encoding
2. Constructs feature vectors for home/away matchups
3. Trains classical ML models
4. Predicts match outcomes:
   - Home Win
   - Away Win
   - Draw

The project includes several prediction strategies:
- Logistic Regression
- SVM-based predictors
- Simulation-based forecasting
- Historical-result predictors
- Baseline heuristic predictors

This enables comparative experimentation between different forecasting approaches.

---

# Backend Architecture

The backend is implemented using Flask and organized into modular service areas.

```text
backend/matchpredictor/
    forecast/
    predictors/
    model/
    teams/
    matchresults/
    evaluation/
    upcominggames/
```

Key backend capabilities:
- forecasting APIs
- upcoming game prediction
- model selection
- evaluation/report generation
- team and result providers

The backend also includes reporting pipelines for evaluating predictors across leagues and seasons.

Example reports:
- Barclays Premier League
- English Championship
- Serie A

---

# Frontend Architecture

The frontend is built using:
- React
- TypeScript
- Vite

Key frontend responsibilities:
- prediction workflows
- model selection
- upcoming game visualization
- forecast result rendering
- API integration

The frontend is intentionally separated from backend prediction logic to maintain clean service boundaries.

---

# Testing Strategy

The repository includes multiple testing layers.

## Backend Tests

```shell
make backend/test
```

## Frontend Tests

```shell
make frontend/test
```

## Integration Tests

Cypress integration tests validate complete end-to-end application behavior.

```shell
make integration/test
```

This testing structure allows:
- isolated unit testing
- API verification
- frontend validation
- full system integration testing

---

# Tech Stack

## Machine Learning
- Python
- NumPy
- Scikit-learn
- Logistic Regression
- SVM models

## Backend
- Flask
- REST APIs
- Typed service architecture

## Frontend
- React
- TypeScript
- Vite

## Testing
- Jest
- Cypress
- React Testing Library

---

# Project Structure

```text
backend/                 Flask APIs and prediction services
frontend/                React + TypeScript frontend
integration-tests/       Cypress end-to-end tests
trainlogic.py            ML training pipeline examples
requests.http            API request examples
Makefile                 Unified development workflows
```

---

# Local Development

## Prerequisites

- Python 3.10+
- Node.js + NPM

---

## Install Dependencies

```shell
make install test
```

---

## View Available Tasks

```shell
make
```

---

# Backend Tasks

## Run backend tests

```shell
make backend/test
```

## Run model measurement tests

```shell
make backend/measure
```

## Start backend server

```shell
make backend/run
```

## Generate accuracy reports

```shell
make backend/report
```

---

# Frontend Tasks

## Run frontend tests

```shell
make frontend/test
```

## Start frontend server

```shell
make frontend/run
```

---

# Integration Testing

## Run integration suite

```shell
make integration/test
```

## Interactive Cypress mode

```shell
make integration/run
```

---

# Why This Project Is Interesting

This repository focuses on the engineering structure surrounding machine learning systems rather than only model training itself.

The project demonstrates:
- modular ML system design
- predictor abstraction patterns
- object-oriented domain modeling
- frontend/backend separation
- evaluation and benchmarking workflows
- API-driven architecture
- extensible prediction infrastructure
- layered testing strategy

The emphasis is on building maintainable and extensible ML-backed software systems using clean engineering principles.
