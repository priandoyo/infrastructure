# Infrastructure Discovery

A lightweight system information and infrastructure discovery application built with **Python**, **Streamlit**, and **psutil**. It provides a simple web interface for inspecting the host environment on which the application is running.

## Live Demo

**[Open Infrastructure Discovery](https://infra-anjar.streamlit.app/)**

The live application is deployed using **Streamlit Community Cloud** and connected to this GitHub repository. Open the link in a browser to view the system information dashboard without installing or running the application locally.

> **Note:** The metrics describe the host machine running the Streamlit application. They do not describe your own computer or a separate cloud environment.

## Features

- **CPU Information** — Displays the number of available CPU cores.
- **Memory Information** — Displays the host's total physical memory.
- **Disk Usage** — Displays the percentage of disk space used.
- **Operating System** — Reports the operating system name and release.
- **System Details** — Displays machine architecture, Python version, hostname, and working directory.
- **Web Interface** — Presents the information through a simple Streamlit dashboard.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Streamlit |
| System Monitoring | psutil |
| Hosting | Streamlit Community Cloud |
| Source Code | GitHub |

## Project Structure

```text
infrastructure/
├── app.py
├── requirements.txt
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/priandoyo/infrastructure.git
cd infrastructure
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit, usually `http://localhost:8501`.

## Deployment

This project is deployed on **Streamlit Community Cloud**.

Deployment workflow:

1. Source code is maintained in GitHub.
2. Streamlit Community Cloud connects to the repository.
3. Dependencies are installed from `requirements.txt`.
4. Streamlit executes `app.py`.
5. The application becomes publicly accessible through the live URL.

When changes are pushed to the connected branch, Streamlit Community Cloud can automatically update the deployed application.

The displayed CPU, memory, disk, hostname, operating system, and Python information belong to the hosting environment, not necessarily your personal computer.

## Dependencies

- `streamlit` — Web application framework.
- `psutil` — Retrieves system and process information.

## Scope and Limitations

This is an infrastructure discovery and system-information demonstration.

It reads selected information from the machine hosting the Python process.

It does not provision or manage virtual machines, start or stop Docker containers, or manage Kubernetes clusters.

The project is intended for learning and demonstration rather than production infrastructure monitoring.

## License

No license is currently specified in this repository. Reuse and redistribution remain subject to applicable copyright rules.
