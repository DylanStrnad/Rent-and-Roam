# Rent & Roam

A Flask car-rental website project. Database schema is in `CarRental.sql`; the sample data dump is intentionally not included.

Configure `DB_NAME`, `DB_USER`, `DB_PASSWORD`, and `DB_HOST` in the environment for PostgreSQL. Set `FLASK_SECRET_KEY` to a persistent random value before deployment; without it, the app generates an ephemeral key at startup.
