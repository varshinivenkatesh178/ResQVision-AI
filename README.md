# 🚨 ResQVision AI
## Multi-Agent AI-Based Disaster Intelligence and Emergency Response Platform

### 1. Project Overview
ResQVision AI is a prototype platform that uses AI-based image object detection and specialised software agents to support preliminary disaster image assessment and response planning.

The demonstration region is Chennai, Tamil Nadu.

### 2. Key Features
- YOLO-based object detection from uploaded images.
- Preliminary rule-based assessment.
- Rule-based incident priority scoring.
- Automated response recommendations.
- OpenStreetMap visualisation using Folium.
- CSV and GeoJSON export.
- Streamlit interactive dashboard.

### 3. Technology Stack
- Python
- Streamlit
- YOLO (Ultralytics)
- Pandas
- Folium
- OpenStreetMap
- GeoJSON

### 4. Multi-Agent Architecture
| Agent | Responsibility |
|---|---|
| Vision Agent | Detects visible objects in images |
| Damage Assessment Agent | Generates preliminary rule-based assessment |
| Priority Agent | Calculates an illustrative priority score |
| Response Agent | Suggests possible response actions |
| Spatial Reasoning Agent | Planned future development |

### 5. Project Structure
```text
ResQVision-AI/
├── agents/
│   ├── vision_agent.py
│   ├── damage_agent.py
│   ├── priority_agent.py
│   └── response_agent.py
├── app.py
├── test_agents.py
├── requirements.txt
├── packages.txt
└── .gitignore
```

### 6. Installation and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

### 7. Run Automated Tests

```bash
python -m unittest test_agents.py -v
```

### 8. Current Prototype Limitations
- Object detection identifies visible objects; it does not independently identify structural damage.
- Damage assessment and priority scoring use rule-based logic.
- Image reference coordinates are entered manually.
- The Chennai map is illustrative.
- Live satellite, drone and NavIC feeds are not integrated.
- Spatial reasoning is planned for future development.

### 9. Future Enhancements
- Specialised disaster damage detection models.
- Advanced spatial reasoning.
- Verified georeferenced image processing.
- Integration with authorised real-time disaster data sources.
- Improved emergency response planning.

### 10. Disclaimer
ResQVision AI is an experimental demonstration prototype. Its assessments and recommendations must not be treated as verified emergency information or a replacement for professional assessment.
