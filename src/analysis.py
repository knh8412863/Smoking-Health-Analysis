"""Analysis helper functions for hypothesis testing and correlation checks."""

import pandas as pd
import scipy.stats as stats


def summarize_missing_values(df):
    """Return missing value counts and ratios by column."""
    missing_count = df.isna().sum()
    missing_ratio = missing_count / len(df)

    return pd.DataFrame(
        {
            "missing_count": missing_count,
            "missing_ratio": missing_ratio,
        }
    ).sort_values("missing_count", ascending=False)


def get_numeric_correlation(df, columns=None, method="pearson"):
    """Calculate a correlation matrix for selected numeric columns."""
    if columns is None:
        data = df.select_dtypes(include="number")
    else:
        data = df[columns]

    return data.corr(method=method)


def test_group_mean_difference(df, value_col, group_col="label", group_a=0, group_b=1):
    """Run an independent t-test between two groups."""
    values_a = df.loc[df[group_col] == group_a, value_col].dropna()
    values_b = df.loc[df[group_col] == group_b, value_col].dropna()
    statistic, p_value = stats.ttest_ind(values_a, values_b, equal_var=False)

    return {
        "value_col": value_col,
        "group_col": group_col,
        "group_a": group_a,
        "group_b": group_b,
        "statistic": statistic,
        "p_value": p_value,
        "is_significant": p_value < 0.05,
    }


def test_correlation(df, x_col, y_col):
    """Run Pearson correlation analysis for two numeric columns."""
    valid_data = df[[x_col, y_col]].dropna()
    correlation, p_value = stats.pearsonr(valid_data[x_col], valid_data[y_col])

    return {
        "x_col": x_col,
        "y_col": y_col,
        "correlation": correlation,
        "p_value": p_value,
        "is_significant": p_value < 0.05,
    }


def test_categorical_association(df, col_a, col_b):
    """Run a chi-square test for two categorical variables."""
    contingency_table = pd.crosstab(df[col_a], df[col_b])
    statistic, p_value, dof, expected = stats.chi2_contingency(contingency_table)

    return {
        "col_a": col_a,
        "col_b": col_b,
        "statistic": statistic,
        "p_value": p_value,
        "degrees_of_freedom": dof,
        "expected": expected,
        "is_significant": p_value < 0.05,
    }
