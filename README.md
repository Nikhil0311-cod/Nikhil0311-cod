<div align="center">

<!-- Row 1: Editorial Identity + Worldspan Dotted Globe -->
<img src="./assets/hero-row.svg" width="100%" alt="Nikhil — Student, Systems & AI Builder" />

<br/>

<!-- Row 2: Signature Wordmark + Discipline Pills -->
<img src="./assets/wordmark.svg" width="100%" alt="Nikhil — Love crafting, but crave building even more." />

<br/>

<!-- Row 3: Releases Bento (each card links directly to its repository) -->
<a href="https://github.com/Nikhil0311-cod/Thodar-releases"><img src="./assets/card-thodar.svg" width="32.6%" alt="Thodar Releases" /></a>&nbsp;<a href="https://github.com/Nikhil0311-cod/Pathivu"><img src="./assets/card-pathivu.svg" width="32.6%" alt="Pathivu" /></a>&nbsp;<a href="https://github.com/Nikhil0311-cod/Neram-Releases"><img src="./assets/card-neram.svg" width="32.6%" alt="Neram Releases — Flux-style Depth & Liquid Glass Clock" /></a>

<br/>

<!-- Row 4: Flagship AI System Showcase (Coming Soon) -->
<img src="./assets/vision-robust.svg" width="100%" alt="VISION ROBUST — Coming Soon: AI-Based Multi-Classroom Attendance & Security System" />

<br/>

<!-- Row 5: Contact Card + Craft Telemetry (Wavy Progress & Neon Radar) -->
<a href="mailto:learnnikhil123@gmail.com"><img src="./assets/card-contact.svg" width="32.6%" alt="Contact Nikhil — learnnikhil123@gmail.com" /></a>&nbsp;<img src="./assets/card-telemetry.svg" width="66.4%" alt="Craft Mileage & Skill Radar" />

<br/>

<!-- Row 6: Minimal 4-Column Stack & OS Expertise -->
<img src="./assets/stack-bento.svg" width="100%" alt="Tech Stack & Linux/Android OS Expertise" />

<br/>

<!-- Row 7: Optional Live Contribution Snake (activated after pushing .github/workflows/snake.yml) -->
<!-- Uncomment once the GitHub Action runs for the first time:
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Nikhil0311-cod/Nikhil0311-cod/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Nikhil0311-cod/Nikhil0311-cod/output/github-contribution-grid-snake.svg" />
  <img alt="Contribution Snake" src="https://raw.githubusercontent.com/Nikhil0311-cod/Nikhil0311-cod/output/github-contribution-grid-snake-dark.svg" width="100%" />
</picture>
-->

<!-- Footer Segmented Pill Dock -->
<a href="https://github.com/Nikhil0311-cod?tab=repositories"><img src="./assets/footer-dock.svg" width="100%" alt="Dashboard & Projects" /></a>

</div>

---

<details>
<summary><b>VISION ROBUST (Coming Soon) — Full Architecture Breakdown</b></summary>
<br/>

- **Student Portal** (`student_portal.py`, `app.py`, `od_service.py`)
  - Auth & Google OAuth sign-in, dedicated student host routing (`student.demonstrate.website`), forgot-password flow.
  - Real-time attendance status via **Server-Sent Events** (`/api/student/live-stream`), active period lookup, in-app notifications & web push.
  - Period-wise history with **75% attendance eligibility tracker**, attendance disputes, and class-scoped timetable matrix.
  - Multi-stage **On-Duty (OD)** workflow with validated `.pdf`/image/`.doc`/`.docx` evidence preview (`Pending Teacher → Forwarded to HOD → Approved / Rejected`).

- **Admin Portal** (`vision.html`, `core/security.py`, `od_service.py`)
  - **RBAC**: Superuser, Dean, HOD, Class Teacher, and Technical User roles with delegation keys & class scoping.
  - Two-tier OD approval queue automatically crediting approved OD attendance.
  - Bulk CSV timetable import, biometric face enrollment management, RTSP camera & interactive ROI box configuration (`core/stream_manager.py`).
  - Class-targeted Alert Centre (Unknown Exit, Multiple Unknown Entries `>5` with snapshots, Unverified Exit / Short Stay).
  - Superuser **Isolated Test Run** DB mode (`vision_faces_test.db` without mutating production `vision_faces.db`) and in-place role simulation.

- **Core AI & Distributed Engine** (`live_entry_exit.py`, `core/engine.py`, `core/db.py`, `database2.py`)
  - **OpenVINO** SCRFD face detection (NMS) + **ArcFace 512-D** embeddings (CPU/GPU) with localized class-partition gallery consensus & dynamic temp sample buffering.
  - **Anti-Spoofing**: MiniFASNet PAD model + 3D parallax check.
  - **Tracking & Guards**: ByteTrack + interactive Entry/Exit ROI boxes, 3.0s dwell hybrid unknown finalizer (10s cooldown), `UNVERIFIED_EXIT` & minimum 60-second `SHORT_STAY` guards, and OD overwrite protection.
  - **Distributed Node Sync**: HMAC-signed remote node APIs (`X-Node-Id`, timestamp, nonce, signature), `OfflineNodeQueue` SQLite buffering with automatic flush, 3-day FIFO transit snapshot logger, and staged syntax-checked **OTA updates** with rollback backups & non-destructive DB merging.

</details>
