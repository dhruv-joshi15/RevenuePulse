import pandas as pd
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "skygeni_sales_data.csv"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df


def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["created_date"] = pd.to_datetime(df["created_date"])
    df["closed_date"] = pd.to_datetime(df["closed_date"])

    df["closed_month"] = df["closed_date"].dt.to_period("M").astype(str)
    df["is_won"] = (df["outcome"] == "Won").astype(int)

    return df


def compute_monthly_win_rate(df: pd.DataFrame) -> pd.DataFrame:
    monthly = (
        df
        .groupby("closed_month")
        .agg(
            win_rate=("is_won", "mean"),
            deals=("deal_id", "count"),
        )
        .reset_index()
        .sort_values("closed_month")
    )
    return monthly


def select_driver_features(df: pd.DataFrame) -> pd.DataFrame:
    features = df[
        [
            "industry",
            "region",
            "product_type",
            "lead_source",
            "deal_stage",
            "sales_cycle_days",
            "deal_amount",
            "is_won",
        ]
    ].copy()

    return features


def build_driver_model() -> Pipeline:
    categorical_cols = [
        "industry",
        "region",
        "product_type",
        "lead_source",
        "deal_stage",
    ]

    numeric_cols = [
        "sales_cycle_days",
        "deal_amount",
    ]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
            ("num", "passthrough", numeric_cols),
        ]
    )

    model = LogisticRegression(max_iter=1000)

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    return pipeline


def extract_win_rate_drivers(
    pipeline: Pipeline, X: pd.DataFrame, y: pd.Series
) -> pd.DataFrame:
    pipeline.fit(X, y)

    model = pipeline.named_steps["model"]
    encoder = pipeline.named_steps["preprocessor"].named_transformers_["cat"]

    feature_names = list(encoder.get_feature_names_out()) + [
        "sales_cycle_days",
        "deal_amount",
    ]

    coefficients = model.coef_[0]

    drivers = (
        pd.DataFrame(
            {
                "feature": feature_names,
                "coefficient": coefficients,
            }
        )
        .sort_values("coefficient")
        .reset_index(drop=True)
    )

    return drivers


def write_driver_summary(drivers: pd.DataFrame) -> None:
    negative = drivers.head(5)
    positive = drivers.tail(5)

    lines = []
    lines.append("Win Rate Driver Summary\n")
    lines.append("Top Factors Hurting Win Rate:\n")

    for _, row in negative.iterrows():
        lines.append(f"- {row['feature']} (impact: {row['coefficient']:.3f})")

    lines.append("\nTop Factors Improving Win Rate:\n")

    for _, row in positive.iterrows():
        lines.append(f"- {row['feature']} (impact: +{row['coefficient']:.3f})")

    summary_path = OUTPUTS_DIR / "driver_summary.md"
    summary_path.write_text("\n".join(lines))


def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()
    df = prepare_features(df)

    print(f"Loaded {len(df)} rows and prepared features")

    monthly = compute_monthly_win_rate(df)
    monthly.to_csv(OUTPUTS_DIR / "monthly_win_rate.csv", index=False)
    print("Wrote outputs/monthly_win_rate.csv")

    driver_df = select_driver_features(df)
    X = driver_df.drop(columns=["is_won"])
    y = driver_df["is_won"]

    pipeline = build_driver_model()
    drivers = extract_win_rate_drivers(pipeline, X, y)
    drivers.to_csv(OUTPUTS_DIR / "win_rate_drivers.csv", index=False)
    print("Wrote outputs/win_rate_drivers.csv")

    write_driver_summary(drivers)
    print("Wrote outputs/driver_summary.md")


if __name__ == "__main__":
    main()
