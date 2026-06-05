{
  "rows": {
    "students_grading": 5000,
    "oulad_registrations_with_scores": 5000
  },
  "best_models": [
    {
      "Dataset": "OULAD",
      "Model": "ExtraTrees",
      "MAE": 10.26565565082142,
      "RMSE": 13.441471929088781,
      "R2": 0.26290119788793287
    },
    {
      "Dataset": "StudentsGrading",
      "Model": "Ridge",
      "MAE": 3.775540033081172,
      "RMSE": 4.361610777191676,
      "R2": 0.6243509310315606
    }
  ],
  "neural_training": {
    "students_grading": {
      "best_validation_loss": 0.1846877783536911
    },
    "oulad": {
      "best_validation_loss": 0.2979814410209656
    }
  },
  "output_files": [
    "model_metrics.csv",
    "feature_importance_top20.csv",
    "recommendation_metrics.csv",
    "management_simulation.csv",
    "robustness_check.csv",
    "studentsgrading_predictions.csv",
    "oulad_predictions.csv"
  ]
}