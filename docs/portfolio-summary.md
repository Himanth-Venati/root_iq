# RootIQ — Portfolio Summary

## One-line summary

RootIQ is a modular AI + IoT plant-monitoring concept focused on understanding plant needs, monitoring growing conditions and enabling cautious, human-overridable care automation.

## Current status

RootIQ is at the product-definition and prototype-planning stage. The repository documents the product direction, initial MVP, system architecture, technology choices, safety principles and development workflow. It does not claim production-ready hardware, trained plant models or a deployed service.

## Product direction

The initial MVP is designed for 5–20 home or balcony plants. It aims to combine plant profiles, environmental sensing, historical readings, conservative irrigation rules, alerts and manual controls.

The longer-term direction considers nurseries and greenhouses, but those are future validation targets rather than current capabilities.

## Technical direction

- **Edge:** ESP32 using C++ / ESP-IDF for sensor acquisition and bounded actuator control.
- **Messaging:** MQTT with authenticated device communication.
- **Backend:** Python, FastAPI and Pydantic.
- **Data:** PostgreSQL, SQLAlchemy and migrations.
- **Frontend:** Vue and Quasar.
- **AI/CV:** OpenCV and PyTorch after a labelled, consented dataset is available.
- **Operations:** Docker and GitHub Actions.

These are documented initial choices and remain subject to prototype validation.

## Engineering principles

- Safety and reliability before autonomy.
- Plant-specific context rather than universal moisture thresholds.
- Explainable recommendations and auditable actuation history.
- Safe local fallback when connectivity or backend services are unavailable.
- Manual override and bounded irrigation behaviour.
- Nutrient dosing and automated diagnosis remain outside the initial MVP until validated.

## Portfolio wording

Describe RootIQ as an **independent AI + IoT product concept under development**. Emphasise product definition, architecture planning and safety-first system design. Do not describe it as a completed deployed product until the hardware and software prototype has been built and tested.
