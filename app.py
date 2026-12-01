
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
# ACCESSIBILITY-IMPROVED CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #0b1120;
    color: #ffffff;
    font-size: 16px;
}

/* Header */

[data-testid="stHeader"] {
    background-color: #0b1120;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* Headings */

h1, h2, h3, h4, h5 {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* General text */

p, label, li {
    color: #e2e8f0;
    line-height: 1.7;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #172033;
    border: 1px solid #64748b;
    padding: 16px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #e2e8f0 !important;
}

[data-testid="stMetricValue"] {
    color: #7dd3fc !important;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    background-color: #0369a1;
    color: #ffffff !important;
    border: 2px solid #7dd3fc;
    border-radius: 8px;
    font-weight: 700;
    min-height: 44px;
    padding: 10px 16px;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #075985;
    color: #ffffff !important;
}

/* Keyboard focus */

*:focus-visible {
    outline: 3px solid #facc15 !important;
    outline-offset: 3px !important;
}

/* Input fields */

input, textarea {
    color: #ffffff !important;
}

/* File uploader */

[data-testid="stFileUploader"] {
    border: 2px dashed #7dd3fc;
    border-radius: 10px;
    padding: 12px;
}

/* Tables */

[data-testid="stDataFrame"] {
    border: 1px solid #64748b;
    border-radius: 8px;
}

/* Links */

a {
    color: #7dd3fc !important;
    text-decoration: underline;
    font-weight: 600;
}

/* Alerts */

[data-testid="stAlert"] {
    border-radius: 10px;
    font-size: 16px;
}

/* Mobile readability */

@media screen and (max-width: 768px) {
    .stApp {
        font-size: 15px;
    }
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
            border: 1px solid #7dd3fc;
            border-left: 5px solid #7dd3fc;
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
                color: #ffffff;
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
                color: #ffffff;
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
    border: 1px solid #7dd3fc;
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
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG and PNG."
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

        try:

            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded disaster demonstration image for AI analysis",
                width="stretch"
            )

            if st.button(
                "🚀 Run AI Detection",
                help="Start object detection and the four-agent analysis workflow."
            ):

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

        except Exception:

            st.error(
                "Unable to open this image. Please upload a valid JPG or PNG image."
            )

    # DISPLAY RESULTS

    if st.session_state.detections is not None:

        st.markdown("---")

        st.subheader("🔍 Vision Agent Results")

        if st.session_state.annotated_image is not None:

            st.image(
                st.session_state.annotated_image,
                caption="YOLO AI object detection results with annotated bounding boxes",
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


    st.markdown("---")

    st.subheader("📌 Problem Statement Alignment")

    alignment_data = pd.DataFrame([
        {
            "Requirement": "AI-based object detection",
            "Implementation": "YOLO object detection",
            "Status": "Implemented"
        },
        {
            "Requirement": "Multi-agent architecture",
            "Implementation": "Four specialised agents",
            "Status": "Implemented"
        },
        {
            "Requirement": "Preliminary damage assessment",
            "Implementation": "Rule-based assessment",
            "Status": "Basic prototype"
        },
        {
            "Requirement": "Incident prioritisation",
            "Implementation": "Rule-based priority scoring",
            "Status": "Implemented"
        },
        {
            "Requirement": "Emergency response recommendations",
            "Implementation": "Response recommendation agent",
            "Status": "Implemented"
        },
        {
            "Requirement": "Geographic visualisation",
            "Implementation": "OpenStreetMap and Folium",
            "Status": "Basic prototype"
        },
        {
            "Requirement": "Spatial reasoning",
            "Implementation": "Advanced geographic analysis",
            "Status": "Planned"
        },
        {
            "Requirement": "Live satellite or drone feeds",
            "Implementation": "Not connected",
            "Status": "Not implemented"
        }
    ])

    st.dataframe(
        alignment_data,
        width="stretch",
        hide_index=True
    )

    st.markdown("### Current Prototype Limitations")

    st.markdown("""
    - Object detection identifies visible objects, not structural damage.
    - Damage assessment uses preliminary rule-based logic.
    - Geographic coordinates are manually entered.
    - The map displays an illustrative Chennai demonstration region.
    - Live satellite, drone and NavIC data are not integrated.
    - Spatial reasoning is planned for future development.
    """)

    st.markdown("### Future Development")

    st.markdown("""
    - Integrate specialised disaster-damage detection models.
    - Develop spatial reasoning capabilities.
    - Support verified georeferenced image inputs.
    - Integrate authorised real-time disaster data sources.
    - Improve automated emergency response planning.
    """)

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
        color: #e2e8f0;
        padding: 10px;
        font-size: 14px;
    ">
        ResQVision AI | Multi-Agent Disaster Intelligence Prototype
    </div>
    """,
    unsafe_allow_html=True
)
