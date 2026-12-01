
import streamlit as st
import pandas as pd
import folium
import json

from datetime import datetime
from PIL import Image
from streamlit_folium import st_folium

from agents.vision_agent import analyse_image
from agents.damage_agent import analyse_damage
from agents.priority_agent import calculate_priority
from agents.response_agent import generate_response


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ResQVision AI",
    page_icon="🚨",
    layout="wide"
)


# ==================================================
# CHENNAI DEMONSTRATION REGION
# ==================================================

CHENNAI_CENTER = [13.0827, 80.2707]

CHENNAI_BOUNDS = [
    [12.85, 80.05],
    [13.25, 80.35]
]


# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "detections": None,
    "annotated_image": None,
    "damage_result": None,
    "priority_result": None,
    "response_actions": [],
    "uploaded_filename": None,
    "image_latitude": 13.0827,
    "image_longitude": 80.2707,
    "analysis_timestamp": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

[data-testid="stHeader"] {
    background-color: #0b1120;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

h1, h2, h3, h4 {
    color: #f8fafc !important;
}

p, label, li {
    color: #e2e8f0;
}

[data-testid="stMetric"] {
    background-color: #172033;
    border: 1px solid #334155;
    padding: 16px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

.stButton button {
    background-color: #0284c7;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #0369a1;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# NOTICE BOX
# ==================================================

def show_notice(message):

    st.markdown(
        f"""
        <div style="
            background-color: #172033;
            color: #FFFFFF;
            padding: 18px;
            border: 1px solid #38BDF8;
            border-left: 5px solid #38BDF8;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 500;
            line-height: 1.8;
            margin: 12px 0;
        ">
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# AGENT STATUS
# ==================================================

def display_agent(name, description, implemented=True):

    with st.container(border=True):

        st.markdown(f"### {name}")

        st.write(description)

        if implemented:

            st.markdown("""
            <div style="
                background-color: #064e3b;
                color: white;
                padding: 12px;
                border-radius: 8px;
                border: 2px solid #34d399;
                font-weight: bold;
                font-size: 16px;
            ">
                ✓ IMPLEMENTED AND WORKING
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown("""
            <div style="
                background-color: #713f12;
                color: white;
                padding: 12px;
                border-radius: 8px;
                border: 2px solid #facc15;
                font-weight: bold;
                font-size: 16px;
            ">
                ◷ PLANNED FOR NEXT DEVELOPMENT STAGE
            </div>
            """, unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("🚨 ResQVision AI")

st.sidebar.markdown("""
<div style="
    background-color: #172033;
    padding: 14px;
    border-radius: 10px;
    color: white;
    border: 1px solid #38bdf8;
    line-height: 1.8;
">
    <b>DEMONSTRATION REGION</b><br>
    Chennai, Tamil Nadu
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Disaster Analysis",
        "Agent Intelligence",
        "Response Planning"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "AI-assisted disaster assessment prototype"
)


# ==================================================
# MAIN HEADER
# ==================================================

st.title("🚨 ResQVision AI")

st.markdown(
    "### Multi-Agent Disaster Intelligence and Emergency Response Platform"
)

show_notice(
    "Demonstration region: Chennai, Tamil Nadu. "
    "This prototype uses uploaded images and demonstration data. "
    "It does not currently receive live satellite, drone or NavIC feeds."
)


# ==================================================
# PAGE 1: OVERVIEW
# ==================================================

if page == "Overview":

    st.subheader("📊 System Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("AI Agents Implemented", "4")

    with col2:
        st.metric("Demonstration Region", "Chennai")

    with col3:
        st.metric("Image Analysis", "YOLO AI")

    with col4:
        st.metric("Map Platform", "OpenStreetMap")

    st.markdown("---")

    st.subheader("🗺️ Chennai Demonstration Map")

    demo_map = folium.Map(
        location=CHENNAI_CENTER,
        zoom_start=11,
        tiles="OpenStreetMap"
    )

    folium.Marker(
        CHENNAI_CENTER,
        popup="Illustrative Chennai demonstration location",
        tooltip="Demonstration marker",
        icon=folium.Icon(
            color="red",
            icon="warning-sign"
        )
    ).add_to(demo_map)

    folium.Rectangle(
        bounds=CHENNAI_BOUNDS,
        color="blue",
        fill=True,
        fill_opacity=0.05,
        tooltip="Approximate demonstration viewing area"
    ).add_to(demo_map)

    st_folium(
        demo_map,
        width=None,
        height=450,
        returned_objects=[]
    )

    show_notice(
        "Map marker and viewing area are illustrative. "
        "They do not represent a verified disaster location "
        "or a live GNSS position."
    )

    st.markdown("---")

    st.subheader("⚙️ Platform Workflow")

    st.markdown("""
    1. Upload a disaster-related image.
    2. Vision Agent detects visible objects using YOLO.
    3. Damage Agent generates a preliminary assessment.
    4. Priority Agent calculates an illustrative priority score.
    5. Response Agent suggests possible response actions.
    6. Detection records can be exported as CSV and GeoJSON.
    """)


# ==================================================
# PAGE 2: DISASTER ANALYSIS
# ==================================================

elif page == "Disaster Analysis":

    st.subheader("🖼️ AI Disaster Image Analysis")

    st.write(
        "Upload an image to analyse visible objects "
        "using the Vision Agent."
    )

    uploaded_file = st.file_uploader(
        "Upload disaster image",
        type=["jpg", "jpeg", "png"]
    )

    # IMAGE REFERENCE LOCATION

    st.markdown("---")

    st.subheader("📍 Image Reference Location")

    col1, col2 = st.columns(2)

    with col1:

        image_latitude = st.number_input(
            "Latitude",
            min_value=-90.0,
            max_value=90.0,
            value=13.0827,
            format="%.6f"
        )

    with col2:

        image_longitude = st.number_input(
            "Longitude",
            min_value=-180.0,
            max_value=180.0,
            value=80.2707,
            format="%.6f"
        )

    show_notice(
        "Enter the approximate location associated with the uploaded image. "
        "These coordinates are manually supplied. They are not automatically "
        "detected from the image and do not identify each detected object's "
        "exact geographic position."
    )

    # IMAGE DISPLAY

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded demonstration image",
            width="stretch"
        )

        if st.button("🚀 Run AI Detection"):

            with st.spinner(
                "AI agents are analysing the image..."
            ):

                try:

                    # VISION AGENT

                    annotated_image, detection_df = analyse_image(
                        image.copy()
                    )

                    # DAMAGE AGENT

                    damage_result = analyse_damage(
                        detection_df
                    )

                    # PRIORITY AGENT

                    priority_result = calculate_priority(
                        detection_df,
                        damage_result
                    )

                    # RESPONSE AGENT

                    response_actions = generate_response(
                        priority_result["priority"]
                    )

                    # TIMESTAMP

                    analysis_timestamp = (
                        datetime.now()
                        .astimezone()
                        .isoformat(timespec="seconds")
                    )

                    # SAVE RESULTS

                    st.session_state.detections = detection_df

                    st.session_state.annotated_image = annotated_image

                    st.session_state.damage_result = damage_result

                    st.session_state.priority_result = priority_result

                    st.session_state.response_actions = response_actions

                    st.session_state.uploaded_filename = uploaded_file.name

                    st.session_state.image_latitude = image_latitude

                    st.session_state.image_longitude = image_longitude

                    st.session_state.analysis_timestamp = analysis_timestamp

                    st.success(
                        "AI image analysis completed successfully!"
                    )

                except Exception as error:

                    st.error(
                        f"Analysis failed: {error}"
                    )

    # DISPLAY RESULTS

    if st.session_state.detections is not None:

        st.markdown("---")

        st.subheader("🔍 Vision Agent Results")

        if st.session_state.annotated_image is not None:

            st.image(
                st.session_state.annotated_image,
                caption="YOLO object detection result",
                channels="BGR",
                width="stretch"
            )

        detection_df = st.session_state.detections

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Objects Detected",
                len(detection_df)
            )

        with col2:

            people_count = (
                detection_df["Object"].str.lower() == "person"
            ).sum()

            st.metric(
                "People Detected",
                int(people_count)
            )

        st.subheader("📋 Detection Details")

        if detection_df.empty:

            st.info(
                "No objects were detected in this image."
            )

        else:

            st.dataframe(
                detection_df,
                width="stretch",
                hide_index=True
            )

        # ANALYSIS INFORMATION

        st.markdown("---")

        st.subheader("📍 Analysis Information")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Reference Latitude",
                f'{st.session_state.image_latitude:.6f}'
            )

        with col2:

            st.metric(
                "Reference Longitude",
                f'{st.session_state.image_longitude:.6f}'
            )

        st.write(
            "**Analysis Timestamp:**",
            st.session_state.analysis_timestamp
        )

        st.write(
            "**Uploaded Image:**",
            st.session_state.uploaded_filename
        )

        # CSV EXPORT

        st.markdown("---")

        st.subheader("📥 Export Detection Records")

        csv_data = detection_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Detection CSV",
            data=csv_data,
            file_name="resqvision_detections.csv",
            mime="text/csv"
        )

        # GEOJSON EXPORT

        geojson_data = {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "geometry": {
                        "type": "Point",
                        "coordinates": [
                            st.session_state.image_longitude,
                            st.session_state.image_latitude
                        ]
                    },
                    "properties": {
                        "image": st.session_state.uploaded_filename,
                        "timestamp": st.session_state.analysis_timestamp,
                        "location_source": "Manually supplied image reference",
                        "location_note": (
                            "This is the image reference location, "
                            "not the exact location of individual detections."
                        ),
                        "detections": detection_df.to_dict(
                            orient="records"
                        )
                    }
                }
            ]
        }

        st.download_button(
            "🌍 Download GeoJSON",
            data=json.dumps(
                geojson_data,
                indent=4
            ),
            file_name="resqvision_detections.geojson",
            mime="application/geo+json"
        )

        # DAMAGE AGENT

        st.markdown("---")

        st.subheader("🏚️ Damage Assessment Agent")

        damage = st.session_state.damage_result

        if damage:

            st.metric(
                "Preliminary Assessment",
                damage["damage_level"]
            )

            st.write(
                "**Reason:**",
                damage["reason"]
            )

            show_notice(
                damage["recommendation"]
            )

        # PRIORITY AGENT

        st.markdown("---")

        st.subheader("🎯 Priority Assessment Agent")

        priority = st.session_state.priority_result

        if priority:

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Illustrative Priority",
                    priority["priority"]
                )

            with col2:

                st.metric(
                    "Priority Score",
                    f'{priority["score"]}/100'
                )

            show_notice(
                priority["reason"]
            )

        # RESPONSE AGENT

        st.markdown("---")

        st.subheader("🚑 Response Planning Agent")

        for action in st.session_state.response_actions:

            st.markdown(f"- {action}")

        show_notice(
            "Priority scores and response suggestions are "
            "rule-based prototype examples. They are not "
            "validated emergency decisions or dispatch instructions."
        )


# ==================================================
# PAGE 3: AGENT INTELLIGENCE
# ==================================================

elif page == "Agent Intelligence":

    st.subheader("🤖 Multi-Agent Intelligence")

    st.write(
        "ResQVision AI uses specialised agents "
        "to process uploaded disaster imagery."
    )

    st.markdown("---")

    display_agent(
        "👁️ Vision Agent",
        "Uses YOLO AI to detect visible objects in uploaded images.",
        True
    )

    display_agent(
        "🏚️ Damage Assessment Agent",
        "Generates a preliminary assessment using detected objects. "
        "It is not a trained structural damage detection model.",
        True
    )

    display_agent(
        "🎯 Priority Assessment Agent",
        "Calculates a rule-based illustrative priority score "
        "from detected people, vehicles and assessment results.",
        True
    )

    display_agent(
        "🚑 Response Planning Agent",
        "Generates possible response recommendations based "
        "on the illustrative priority level.",
        True
    )

    display_agent(
        "🗺️ Spatial Reasoning Agent",
        "Advanced geographic analysis, verified location "
        "processing and spatial reasoning.",
        False
    )

    st.markdown("---")

    show_notice(
        "Four agents are implemented in this prototype. "
        "The Spatial Reasoning Agent is planned for a future "
        "development stage. The current map is a demonstration map."
    )


# ==================================================
# PAGE 4: RESPONSE PLANNING
# ==================================================

elif page == "Response Planning":

    st.subheader("🚑 Emergency Response Planning")

    st.write(
        "Example response planning based on an illustrative "
        "demonstration scenario."
    )

    response_data = pd.DataFrame([
        {
            "Area": "Demonstration Area A",
            "Incident": "Flooding example",
            "Priority": "High",
            "Suggested Action": "Request human assessment"
        },
        {
            "Area": "Demonstration Area B",
            "Incident": "Road access example",
            "Priority": "Medium",
            "Suggested Action": "Verify road accessibility"
        },
        {
            "Area": "Demonstration Area C",
            "Incident": "Monitoring example",
            "Priority": "Low",
            "Suggested Action": "Continue monitoring"
        }
    ])

    st.dataframe(
        response_data,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "⬇️ Download Response Planning CSV",
        data=response_data.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="resqvision_response_plan.csv",
        mime="text/csv"
    )

    show_notice(
        "These are fictional demonstration records, "
        "not verified incidents or actual emergency assignments."
    )


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align: center;
        color: #cbd5e1;
        padding: 10px;
        font-size: 14px;
    ">
        ResQVision AI | Multi-Agent Disaster Intelligence Prototype
    </div>
    """,
    unsafe_allow_html=True
)
