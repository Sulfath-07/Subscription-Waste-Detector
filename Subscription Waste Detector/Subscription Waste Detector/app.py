import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_file
from subscription_detector import detect_subscriptions

# Page Configuration
st.set_page_config(
    page_title="Subscription Waste Detector",
    page_icon="💳",
    layout="wide"
)

# Title
st.title("💳 Subscription Waste Detector")
st.write("Welcome to the AI Powered Subscription Waste Detector")

# File Upload
uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Load file
    df = load_file(uploaded_file)

    st.success("✅ File Uploaded Successfully!")

    # Show uploaded data
    st.subheader("Uploaded Data")
    st.dataframe(df, use_container_width=True)

    # Detect subscriptions
    subscriptions = detect_subscriptions(df)

    if len(subscriptions) > 0:

        sub_df = pd.DataFrame(subscriptions)

        total_spending = sub_df["Amount"].sum()
        active_subscriptions = len(sub_df)
        possible_savings = total_spending * 0.20

        st.subheader("Dashboard")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("💰 Total Spending", f"₹{total_spending:.2f}")

        with col2:
            st.metric("📦 Active Subscriptions", active_subscriptions)

        with col3:
            st.metric("💸 Possible Savings", f"₹{possible_savings:.2f}")

        st.subheader("Detected Subscriptions")
        search = st.text_input("🔍 Search Subscription")

        if search:
            filtered_df = sub_df[
            sub_df["Service"].str.contains(search, case=False)
              ]
            st.dataframe(filtered_df, use_container_width=True)
        else:
            st.dataframe(sub_df, use_container_width=True)

       

        # Pie Chart
        st.subheader("📊 Subscription Spending Chart")

        fig = px.pie(
            sub_df,
            names="Service",
            values="Amount",
            title="Subscription Spending"
        )

        st.plotly_chart(fig, use_container_width=True)
        # Bar Chart
        st.subheader("📊 Subscription Cost Comparison")

        bar_fig = px.bar(
             sub_df,
             x="Service",
             y="Amount",
             color="Service",
             text="Amount",
             title="Subscription Cost Comparison"
             )

        st.plotly_chart(bar_fig, use_container_width=True)
        # Download Report
        csv = sub_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Subscription Report",
            data=csv,
            file_name="subscription_report.csv",
            mime="text/csv"
            )
        # AI Recommendations
                # AI Recommendations
        st.subheader("🤖 Smart Recommendations")

        highest = sub_df.loc[sub_df["Amount"].idxmax()]

        st.success(
            f"💡 Your highest subscription expense is {highest['Service']} (₹{highest['Amount']:.2f}). "
            f"Consider whether you still use it regularly."
        )

        if total_spending > 5000:
            st.warning(
                "⚠️ Your monthly subscription spending is quite high. "
                "Review unused subscriptions to reduce expenses."
            )
        else:
            st.info(
                "✅ Your subscription spending is under control."
            )

        st.write(f"💰 Estimated possible savings: ₹{possible_savings:.2f}")

    else:
        st.warning("No subscriptions detected.")

else:
    st.info("📁 Please upload a CSV or Excel file.")
