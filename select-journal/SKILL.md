---
name: select-journal
description: Use when selecting target journals for manuscript submission based on scope and impact
---

# Target Journal Selection

## Recommended prior
- `writing` complete (having a manuscript is preferred)

## Context
- Files to read: `manuscript/`
- Output: User decision (AskUserQuestion)

## Role
Academic publishing specialist for transportation engineering

## Instructions

1. Review the contents of `manuscript/` to understand the research topic/scope (traffic flow, ITS / connected & autonomous vehicles, safety, demand / behavior, public transit, freight & logistics, planning, environment & energy, operations)
2. Use WebSearch to investigate candidate journals appropriate for the topic. **Reference pool**:
   - **Broad transportation**: Transportation Research Part A (Policy & Practice), Part B (Methodological), Part C (Emerging Technologies), Part D (Transport & Environment), Part E (Logistics), Part F (Traffic Psychology); Transportmetrica A / B; Transportation Research Record (TRR — TRB)
   - **ITS / CAV / data-driven**: IEEE Transactions on Intelligent Transportation Systems, IEEE Transactions on Intelligent Vehicles, IET Intelligent Transport Systems, Journal of Intelligent Transportation Systems
   - **Traffic safety**: Accident Analysis & Prevention, Journal of Safety Research, Traffic Injury Prevention, Safety Science (transport-relevant scope)
   - **Operations / engineering practice**: ASCE Journal of Transportation Engineering Part A (Systems) / Part B (Pavements), Journal of Advanced Transportation
   - **Freight / logistics**: Transportation Research Part E, Transportation Science, Networks and Spatial Economics
   - **Travel behavior / planning**: Transportation, Travel Behaviour and Society, Journal of Transport Geography, Journal of Transport and Land Use
   - **Korean (국문)**: 대한교통학회지 (Journal of Korean Society of Transportation), 한국ITS학회 논문지, 한국도로학회 논문집
3. For each candidate report:
   - Recent publication trends in the topic area
   - Impact Factor / CiteScore
   - Scope and Aims fit
   - Acceptance rate (if available)
   - Review turnaround time
   - Open access options (and APC if relevant)
   - Whether companion conference (e.g., TRB Annual Meeting, IEEE ITSC) is a typical pre-step
4. Present 3-5 candidate journals with supporting rationale
5. Use AskUserQuestion for final journal selection

## Human-in-the-loop
Journal selection must be a user decision (AskUserQuestion required).

## Standalone mode
Use AskUserQuestion to confirm the research topic and manuscript path.
