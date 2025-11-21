import pandas as pd
import streamlit as st

st.title("Data Validation Dashboard")

uploaded_file = st.file_uploader("Upload Sales Data (CSV)", type=["csv"])


def validate_sales_data(df: pd.DataFrame) -> tuple[bool, list[str]]:
    errors = []

    required_cols = ["date", "product", "sales", "quantity"]
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        errors.append(f"Missing columns: {', '.join(missing_cols)}")

    if len(df) == 0:
        errors.append("File contains no data rows")

    if "sales" in df.columns:
        if not pd.api.types.is_numeric_dtype(df["sales"]):
            errors.append("'sales' must be numeric")
        elif (df["sales"] < 0).any():
            errors.append("'sales' contains negative values")

    return len(errors) == 0, errors


if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.success(f"✅ File loaded: {len(df)} rows")

        is_valid, errors = validate_sales_data(df)

        if not is_valid:
            st.error("❌ Data validation failed:")
            for error in errors:
                st.error(f"  • {error}")
        else:
            st.success("✅ Data validation passed!")
            st.dataframe(df.head())

    except pd.errors.EmptyDataError:
        st.error("❌ The uploaded file is empty")
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
else:
    st.info("👆 Upload a CSV file to get started")
