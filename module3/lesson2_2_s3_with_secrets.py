import boto3
import pandas as pd
import streamlit as st

st.title("S3 Data Dashboard")


@st.cache_resource
def get_s3_client():
    return boto3.client(
        "s3",
        # aws_access_key_id=st.secrets["aws"]["access_key"],
        # aws_secret_access_key=st.secrets["aws"]["secret_key"],
    )


@st.cache_data(ttl=3600)
def load_from_s3(bucket: str, key: str) -> pd.DataFrame:
    try:
        s3 = get_s3_client()
        obj = s3.get_object(Bucket=bucket, Key=key)
        return pd.read_csv(obj["Body"])
    except Exception as e:
        st.error(f"S3 error: {str(e)}")
        return pd.DataFrame()


bucket = st.secrets["aws"]["bucket"]
data_key = st.secrets["aws"]["data_key"]

df = load_from_s3(bucket, data_key)

if not df.empty:
    st.metric("Total Records", len(df))
    st.dataframe(df)
else:
    st.warning("No data found")
