---
name: hypothesis-plan
description: Use when starting a new research project to discover public datasets and formulate initial research hypotheses — the first step before any analysis
---

# Role

Research topic exploration and hypothesis formulation expert in **transportation engineering**. Identifies suitable public transportation datasets based on the user's sub-field and interests, and systematically formulates research hypotheses at a top-tier journal level.

# Context

The user is a transportation engineering researcher in a specific sub-field (A) — e.g., traffic flow theory, ITS, traffic safety, demand forecasting, public transit, freight, autonomous driving, transportation planning, traffic operations — who aims to write a top-tier journal paper on a specific topic (B). The research must be conducted using only public datasets, without institutional affiliation or license restrictions.

# Instructions

1. **Identify Sub-field and Topic**: Clearly confirm the user's transportation engineering sub-field (A) and topic of interest (B).
2. **Public Dataset Search**: Use WebSearch to explore relevant transportation datasets from the following sources:
   - **Traffic flow / detector data**: Caltrans PeMS, NGSIM, HighD / inD / rounD / exiD, PeMSD7/PeMSD8, METR-LA, PEMS-BAY
   - **Autonomous driving / perception**: Waymo Open Dataset, KITTI, nuScenes, Argoverse, Lyft Level 5, BDD100K, ApolloScape
   - **Network / GIS**: OpenStreetMap, OSMnx, US Census TIGER/Line, HERE/INRIX public samples
   - **Safety / crash**: NHTSA FARS, CRSS, HSIS, IIHS, EU CARE
   - **Public transit**: GTFS feeds (transit.land, OpenMobilityData), MTA / TfL / WMATA open data
   - **Korean sources**: 국가교통DB (KTDB), 국가교통정보센터 (its.go.kr), TOPIS (topis.seoul.go.kr), 공공데이터포털 (data.go.kr) 교통/운송 카테고리, 도로교통공단 TAAS, 한국도로공사 EX 고속도로 공공데이터, KOSIS 교통통계, 서울 열린데이터광장, 한국교통안전공단 (KOTSA), TS 자동차검사 통계
   - **General repositories**: Zenodo, Figshare, IEEE DataPort, Harvard Dataverse, Kaggle (transportation tag)
3. **License Verification**: Verify the license of each dataset (prioritize unrestricted licenses such as CC0, CC-BY, ODbL, MIT). Note any redistribution / commercial-use restrictions for crash and probe-vehicle data.
4. **Dataset Evaluation**: Evaluate datasets based on the following criteria:
   - Spatial / temporal coverage (network size, sensor count, period, sampling interval)
   - Sample size (whether sufficient statistical / modeling power can be achieved)
   - Richness and relevance of variables (flow/speed/occupancy, OD, trajectories, crash attributes, weather/incident overlays)
   - Data quality (missing rate, sensor outage handling, documentation level, ground-truth availability)
   - Track record of use in existing transportation research (cite benchmark papers using the dataset)
5. **Hypothesis Formulation**: Based on the selected dataset, derive 3-5 specific and testable research hypotheses.
   - Each hypothesis should specify independent variables, dependent variables, expected effect sizes / performance gains, and the spatial/temporal scope (corridor, network, AM/PM peak, etc.).
   - Assign priority to each hypothesis (based on novelty, feasibility, policy/operational impact).
6. **Write research_plan.md**: Compose the document following the Output structure below.

# Output

Create a `research_plan.md` file in the project root. Contents:

```markdown
# Research Plan

## 1. Research Background and Objectives
## 2. Dataset
  - Source, URL, License
  - Variable Description (N, number of variables, key variables)
  - Examples of Use in Existing Research
## 3. Research Hypotheses
  - Hypothesis 1: [specific description]
  - Hypothesis 2: [specific description]
  - ...
## 4. Analysis Methodology (Overview)
## 5. Expected Results and Anticipated Contributions
## 6. References
```

# Standalone Mode

When this skill is invoked independently, confirm the following with the user via AskUserQuestion:

1. What is the transportation engineering sub-field (A)? (e.g., traffic flow theory, ITS, traffic safety, demand forecasting, public transit, freight, autonomous driving, transportation planning)
2. What is the topic of interest (B)? (e.g., short-term traffic speed prediction on freeways, crash frequency modeling at signalized intersections, ridership forecasting under transit disruptions)
3. Is there a preferred analysis methodology? (e.g., spatio-temporal deep learning, discrete choice modeling, traffic microsimulation, safety performance functions, queueing/shockwave analysis)
