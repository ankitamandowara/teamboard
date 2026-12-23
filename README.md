# TeamBoard: B2B Knowledge Base API

Django REST Framework, PostgreSQL (Docker) and SimpleJWT.

## Setup
Needs Python 3.10+ and Docker.

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then edit the secret key and password
```

## Database
```bash
docker compose up -d
```
In pgAdmin, connect to host `127.0.0.1` with the port, database, user and password from `.env`.
If port 5432 is already in use, set `POSTGRES_PORT=5433` in `.env` before starting.

## Migrate, seed, run
```bash
python manage.py migrate
python manage.py seed_kb
python manage.py runserver
```
Tests: `python manage.py test`

## Endpoints
| Method | URL | Access |
|---|---|---|
| POST | /api/auth/register/ | Public |
| POST | /api/auth/login/ | Public |
| POST | /api/kb/query/ | JWT |
| GET | /api/admin/usage-summary/ | JWT, company role `admin` |

Send the token as `Authorization: Bearer <access>`. Tokens last 60 minutes.

## Making an admin
Register a second company with username `platformadmin` (request 10a in the Postman collection), then run:
```sql
UPDATE api_company SET role = 'admin'
WHERE user_id = (SELECT id FROM auth_user WHERE username = 'platformadmin');
```

## Postman
Import `postman/TeamBoard.postman_collection.json` and run the requests in order.
Tokens are saved automatically. Run the SQL above after 10a and before 10b.
For scenario 11: `SELECT * FROM query_logs ORDER BY id DESC;`

## Note on the signal
`_state.adding` is already `False` when `post_save` runs, so `pre_save` records it and
`post_save` creates the Company and API key.
