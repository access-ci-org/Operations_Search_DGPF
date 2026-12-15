# HPC-ED Django Globus Portal Framework 1

HPC-ED Customized Django Globus Portal Framework 1

Used in https://search-pilot.operations.access-ci.org

## Development

### 1. Python environment

Use **Python 3.10** (the `Pipfile` pins it; 3.10 is the version tested here). Newer interpreters such as 3.15 fail to build the `screen` package pulled in by `django-admin`.

With [uv](https://docs.astral.sh/uv/) (tested):

```bash
uv venv --python 3.10 .venv
source .venv/bin/activate
uv pip install django-admin django-globus-portal-framework "psycopg2==2.9.*" pytz pandas
```

Or with pipenv, but only if it is not already inside another virtualenv and it uses Python 3.10:

```bash
pipenv install --python 3.10
```

`psycopg2` may need the PostgreSQL client libraries to build (`brew install postgresql` on macOS).

### 2. Local settings

The app reads a JSON config file named by the `APP_CONFIG` environment variable. Create `dgpf1/local_settings.py` (it is gitignored, so never commit it):

```json
{
    "DJANGO_SECRET_KEY": "insecure-test-key",
    "DEBUG": true,
    "ALLOWED_HOSTS": ["*"],
    "DB_DATABASE": "postgres",
    "DJANGO_USER": "postgres",
    "DJANGO_PASS": "postgres",
    "SOCIAL_AUTH_GLOBUS_KEY": "<your Globus client id>",
    "SOCIAL_AUTH_GLOBUS_SECRET": "<your Globus client secret>"
}
```

Optional keys: `DB_HOSTNAME_WRITE`, `DB_PORT`, `APP_VERSION`. The `PGHOST` and `PGPORT` environment variables override the database host and port.

From `dgpf1/`, point the app at the file (use an absolute path):

```bash
export APP_CONFIG=$PWD/local_settings.py
```

### 3. Database

The `default` database is PostgreSQL, using the schema `ed_dgpf1`. The host defaults to `db` (the container hostname), so for a local database set:

```bash
export PGHOST=localhost
```

Then create the schema and run the migrations:

```bash
psql -h localhost -U postgres -d postgres -c "CREATE SCHEMA IF NOT EXISTS ed_dgpf1;"
python manage.py migrate
```

Notes:
- The user, password and database come from `DJANGO_USER`, `DJANGO_PASS` and `DB_DATABASE` above. A Homebrew PostgreSQL only has a superuser named after your macOS user, so create the role first if needed: `psql -h localhost -d postgres -c "CREATE ROLE postgres WITH SUPERUSER LOGIN PASSWORD 'postgres';"`.
- `settings.py` also defines a `sqlite3` alias, but nothing uses it by default. To test with SQLite, point `DATABASES['default']` at it yourself.

### 4. Fixtures

Provider data is not populated by default and must be loaded manually:

```bash
python manage.py loaddata initial_providers
```

### 5. Run

```bash
python manage.py runserver
```

Open http://localhost:8000. Search needs network access to Globus Search; signing in uses Globus Auth.

### Static files

`STATIC_ROOT` is `dgpf1/static`. It is empty until you run `python manage.py collectstatic`, which a deployment behind a web server needs. For local development `runserver` serves the files in `dgpf1/staticfiles` directly.

## Search indexes

Indexes are configured in `SEARCH_INDEXES` in `dgpf1/dgpf1/settings.py`. Each is served at `/<index-name>/`.

| Index | Description |
|---|---|
| `access-software-v4` | ACCESS Software Catalog (beta v4), Globus Search index `3cc4aeec-55a5-4cd6-96d1-8531aef88e83` |

(The file defines other indexes as well.)

### Per-index templates

An index can override the framework templates with `template_override_dir`. For `access-software-v4` the templates are in `dgpf1/templates/access-software-v4/globus-portal-framework/v2/`:

- `components/search-results.html` — result cards
- `detail-overview.html` — detail page

Other indexes are unaffected: the framework falls back to `dgpf1/templates/globus-portal-framework/v2/` when an index has no override. The templates target the Bootstrap 4.0 that the framework bundles, not Bootstrap 5.

### Fields, facets and facet modifiers

- `fields` in an index entry map each Globus Search record to template variables (`title`, `general_info`, `detail_result_display_fields`). The software index uses `software_title` and `software_detail_result_display_fields` from `dgpf1/dgpf1/fields.py`.
- `facets` define the filters on the left of the results page (name, field, `size`, and `type` such as `date_histogram`).
- `facet_modifiers` are functions applied to the facets before rendering (see the [DGPF docs](https://django-globus-portal-framework.readthedocs.io/en/stable/tutorial/search/facet-modifiers.html)). Custom ones are in `dgpf1/dgpf1/facet_modifiers.py`; `software_v4_facets` drops empty and `undefined` values and orders the software index's facets.

### Template tag

`templatetags/custom_tags.py` provides the `urldecode` filter. It is registered under the library name `urldecode` in `TEMPLATES['OPTIONS']['libraries']` and loaded in templates with `{% load urldecode %}`.

## Data quality

See [data-quality-report.md](data-quality-report.md) for a review of the `access-software-v4` index data (empty descriptions, keyword issues, malformed names and versions).
