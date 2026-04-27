import pandas as pd
import streamlit as st
import altair as alt


def load_css(city_mvp):
    with open(city_mvp) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css("styling.css")

#check to see if css working
#import os
#st.write("CSS file exists:", os.path.exists("styling.css"))

st.title("City Comparison Tool")



# Load data
data = pd.read_csv("city_data.csv")

# Pre-add extra criteria if missing
extra_criteria = ["Crime Rate", "Pollution", "Healthcare", "Amenities"]
for col in extra_criteria:
    if col not in data.columns:
        data[col] = 0  # default value



# Edit table table
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("Edit City Data")
data = st.data_editor(data, num_rows="dynamic", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)



#define the options
criteria_options=["Rent", "Salary", "Commute"] + extra_criteria

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("⚙️ Controls")

criteria = st.multiselect(
    "Choose criteria:",
    criteria_options,
    default=["Rent", "Salary", "Commute"]
)

st.subheader("Weights")
weights = {}
for c in criteria:
    weights[c] = st.slider(f"{c}", 0.0, 1.0, 0.33)

st.markdown('</div>', unsafe_allow_html=True)

# NORMALIZATION MATH PART!!
scores = []
for c in criteria:
    if c not in data.columns:
        continue

    if data[c].max() != data[c].min():
        normalized = (data[c] - data[c].min()) / (data[c].max() - data[c].min())
    else:
        normalized = 0

    if c.lower() in ["rent", "commute", "crime rate", "pollution"]:
        normalized = 1 - normalized

    scores.append(normalized * weights[c])

if scores:
    data["Total_score"] = sum(scores)
else:
    data["Total_score"] = 0

ranked = data.sort_values(by="Total_score", ascending=False)




st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("🏆 City Rankings")
st.dataframe(ranked[["City", "Total_score"]], use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

if not ranked.empty:
    best_city = ranked.iloc[0]["City"]
    best_city_data = data[data["City"] == best_city].iloc[0]

    st.markdown(
        f'<div class="best-city">🏆 Best city overall is: {best_city}</div>',
        unsafe_allow_html=True
    )



if not ranked.empty:
    # Insight card
    st.markdown(f"""
    <div class="card">
    <b>Insight:</b> {best_city} performs best overall due to strong scores
    in {", ".join(criteria[:2])}.
    </div>
    """, unsafe_allow_html=True)

    

    # Chart data
    chart_df = pd.DataFrame({
        "Criterion": criteria,
        "Value": [best_city_data[c] for c in criteria]
    })

    # Chart card
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader(f"📊 {best_city} Performance")

    chart = alt.Chart(chart_df).mark_bar(
        cornerRadiusTopLeft=6,
        cornerRadiusTopRight=6
    ).encode(
        x=alt.X("Criterion:N", title=""),
        y=alt.Y("Value:Q"),
        color=alt.value("#b59e7d"),
        tooltip=["Criterion", "Value"]
    )

    st.altair_chart(chart, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)





# Individual colored bar charts with best city highlighted

st.subheader("Criteria Comparison")



chart_data = data.set_index("City")

for c in criteria:
    st.write(f"### {c} Comparison")
    
    # Identify the best city for this criterion
    if c.lower() in ["rent", "commute", "crime rate", "pollution"]:
        best_value = chart_data[c].min()
    else:
        best_value = chart_data[c].max()
    
    chart_data_reset = chart_data.reset_index()
    chart_data_reset['Highlight'] = chart_data_reset[c].apply(lambda x: 'Best' if x == best_value else 'Other')
    
    chart = alt.Chart(chart_data_reset).mark_bar().encode(
        x='City',
        y=c,
        color=alt.Color('Highlight', scale=alt.Scale(domain=['Best','Other'], range=['gold','steelblue']), legend=None),
        tooltip=['City', c]
    )
    
    st.altair_chart(chart, use_container_width=True)