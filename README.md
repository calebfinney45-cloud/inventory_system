# Inventory Management System Admin Portal

System Documentation & Deployment Manual

A robust, enterprise-grade Python command-line interface (CLI) and REST API system engineered using Flask. The platform offers comprehensive, real-time tracking of item quantities, product pricing configurations, and automatic external database asset enrichment via direct asynchronous integration with the **OpenFoodFacts API**.

## Installation & System Environment Setup

Follow these exact steps to initialize, configure, and boot up the system architecture locally inside your environment:

1. **Core Resource Installations:**
   Ensure your local python environment has the core dependencies installed:

   ```bash
   pip install flask requests pytest
   ```

2. **Boot up the Flask REST API Server Engine:**

   ```bash
   python app.py
   ```

   *Note: The system will run locally on your interface via `http://127.0.0.1:5555`.*

3. **Launch the Administrative Frontend Control Portal:**
   Open an alternate terminal tab or window configuration and run:

   ```bash
   python cli.py
   ```

## API Architecture Reference Mapping

The system follows RESTful conventions mapping the tracking schema across these routing methods:

| HTTP Method | Route Configuration | Purpose Description | Target Status |
|---|---|---|---|
| GET | `/inventory` | Fetches full database array records | 200 OK |
| GET | `/inventory/<id>` | Fetches single tracked record matching ID | 200 / 404 |
| POST | `/inventory` | Appends new item (Auto-enriches details) | 201 / 400 |
| PATCH | `/inventory/<id>` | Modifies existing asset metrics (Price/Stock) | 200 / 404 |
| DELETE | `/inventory/<id>` | Clears target tracking item out of data | 204 / 404 |

## Administrative CLI Portal Command Actions

When running `cli.py`, managers are greeted with an interactive terminal interface shell offering the following actions:

1. **View Full Inventory:** Iterates through records, generating formatted tables tracking ID, Barcode, Prices, Total Quantities, and pulled Product Brand Names.
2. **Add New Product:** Captures user numerical entries and handles out-of-band external API requests to OpenFoodFacts to store item properties automatically.
3. **Update Product:** Modifies records selectively by item IDs without clearing unrelated fields.
4. **Delete Product:** Executes removals cleanly.

## Operational Unit Testing Suites

Verification scripts utilize isolation techniques via mock engines to secure environment network integrity:

```bash
pytest
```

```
======= 4 passed in 0.18s =======
```