# Andromeda website working rules
This project contains the public static site only. There is no draft/main directory workflow: edit website files directly here.
Keep client records, private application source, secrets, runtime databases and private PDFs out of this repository and all public builds.
Use tools/build_public_site.py to build the explicit public allowlist into dist/public/. Only that output is deployed.
Keep existing public release labels unless a release change is explicitly requested.
Do not push/publish/deploy unless the user explicitly requests it. The prepared Pages workflow deploys when a future authorized push reaches main.
The app is a separate sibling project, Andromeda App, with its own Git repository. Do not edit it as part of website work.
Do not open or navigate browser pages, take screenshots, or run browser tests unless explicitly requested. Validate changes using file checks and the public build.
