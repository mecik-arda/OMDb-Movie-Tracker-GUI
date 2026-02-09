\# Movie Information \& Tracking System



This repository contains a Python desktop application developed as an assignment to demonstrate API integration, database management, and GUI development. The app allows users to search for movies, view detailed information, and store their search history locally.



\## Why This Project? (Project Reflection)

The goal was to create a functional tool that interacts with external web services while providing a localized experience for Turkish users. 

\* \*\*API Integration:\*\* I utilized the OMDb API to fetch live cinematic data.

\* \*\*Localization:\*\* Integrated the `googletrans` library to automatically translate movie plots from English to Turkish, making the information accessible to local users.

\* \*\*UX/UI Design:\*\* Developed a user-friendly interface using `Tkinter` with custom styling and image processing (PIL) to display movie posters dynamically.



\## Challenges Faced

\* \*\*SSL/TLS Certificates:\*\* Faced issues with HTTPS connections on certain environments, which I bypassed using the `ssl` library to ensure consistent API communication.

\* \*\*Translation Latency:\*\* Translating long plots in real-time can sometimes cause UI lag; I managed this by optimizing the translation function calls.

\* \*\*Image Handling:\*\* Downloading and resizing posters from URLs required careful management of `BytesIO` and `PIL` to prevent memory leaks and ensure images fit the GUI layout.



\## Memory \& Data Management

\* \*\*Persistent Storage:\*\* I implemented `sqlite3` to create a local database (`filmler.db`). This ensures that every successful search is logged permanently, allowing for offline access to previously searched movies.

\* \*\*Dynamic Resource Loading:\*\* Posters are fetched via `requests` and processed in-memory using `io.BytesIO`, ensuring no unnecessary temp files are created on the hard drive during the search process.

\* \*\*Safety \& Stability:\*\* Integrated comprehensive `try-except` blocks and JSON decode error handling to manage unstable internet connections or faulty API responses without crashing the app.



\## Technical Stack

\* \*\*Language:\*\* Python 3.10

\* \*\*GUI:\*\* Tkinter

\* \*\*API:\*\* OMDb API

\* \*\*Database:\*\* SQLite3

\* \*\*Libraries:\*\* `pillow` (Image processing), `googletrans` (Translation), `requests` (HTTP requests).



\## Installation

To run this project, you need to install the following dependencies:

```bash

pip install googletrans==4.0.0-rc1

pip install pillow

pip install requests

