# The Human Upgrade source intake

## Interface

Run from the biotech-knowledge-services repository root. The same command runs the initial reconciliation and subsequent daily updates.

```sh
uv run --locked --python 3.13 --script packages/source-intake/sync.py --plan
uv run --locked --python 3.13 --script packages/source-intake/sync.py
```

The first command compares every WordPress post ID and modification time with Postgres. It also lists historical chapter exports awaiting end times. The second downloads changed episodes and retries missing or disputed publisher transcripts. Its final JSON line reports the run ID, episode counts, review flags, Storage uploads and errors. A partial run exits nonzero. Completed episode transactions survive a retry. Each sync writes an audit row to `source_intake.sync_run`.

For cron, set the repository working directory and use absolute paths to the checkout and the `uv` executable. For example, on a Linux runner with the checkout at `/srv/biotech-knowledge-services` and uv at `/usr/local/bin/uv`, this runs at 05:30 in the scheduler's timezone.

```cron
30 5 * * * cd /srv/biotech-knowledge-services && /usr/local/bin/uv run --locked --python 3.13 --script packages/source-intake/sync.py
```

On Windows, `scripts/source-intake-due.ps1` also runs this importer and logs its output under `runs/source-intake/schedule/`. If the full multi-publisher Node CLI is installed in the same checkout, that launcher uses its original source-set workflow. The uv command above always targets Dave Asprey's podcast.

## Connection

Use the existing biotech Postgres schema and private Storage buckets. The runner loads process variables, then missing values from the module's ignored `.env`, then the repository's ignored `.env`. It uses `BKS_BIOTECH_DB_PROJECT_REF`, `BKS_BIOTECH_DB_URL`, `BKS_BIOTECH_DB_SECRET_KEY` and `BKS_BIOTECH_DB_ADMIN_DSN`. The SQL role needs read/write access to the intake tables and read access to Storage object metadata. Use a libpq-compatible DSN for this project. IPv4-only hosts can use its Supabase pooler with `sslmode=verify-full` and `PGSSLROOTCERT`. The current Windows checkout has an ignored module-local pooler configuration.

Apply `chapter_ranges.sql` once when provisioning an existing intake database. The view uses invoker permissions. Each episode write takes a transaction-scoped advisory lock, and the stream index has a separate lock.

## Source and custody

The listing is WordPress category 160, paginated 100 posts at a time. The post ID is the asset's external ID. The public episode HTML supplies the full show notes, resources, sponsor offers, transcript link, quotes and timestamp descriptions. The ART19 RSS enclosure supplies the audio URL and duration, joined by embedded ART19 episode ID or by the canonical page link. The work record retains both the site and feed episode numbers. [Publisher catalog](https://daveasprey.com/wp-json/wp/v2/posts?categories=160&per_page=5) · [ART19 feed](https://rss.art19.com/human-upgrade)

- `source-intake/sha256/<digest>` holds the original WordPress post, page HTML and downloaded transcript bytes. `source_intake.blob`, `capture` and `asset_revision` identify the evidence for each episode.
- `source_intake.asset` stores the WorkRecord and episode identity. `asset_link`, `asset_sponsor`, `asset_party` and `asset_chapter` expose its components. `transcript` stores normalized full text and `chunk` stores text spans with offsets and available media times.
- `media-streams/dave-asprey/dave-asprey-human-upgrade/` contains the stream index and dated work folders. Open an episode's `work.json`, `description.md`, `chapters.json` or `transcript/` folder. The latter contains the verified source, normalized text, chunk JSONL and transcript metadata for prepared episodes. A disputed attachment stays in the raw bucket, with a review note on the episode.
- `source_intake.asset_chapter_range` and each episode's chapter export include the next start as the exclusive end. The final chapter uses the matched audio duration. An unknown duration or a non-increasing boundary yields a null end. Historical work records and hash-addressed captures retain their original contents.

To inspect the example episode:

```sql
select c.ordinal, c.start_seconds, c.end_seconds, c.title, c.description
from source_intake.asset_chapter_range c
join source_intake.asset a on a.id = c.asset_id
where a.stream_id = 'dave-asprey-human-upgrade' and a.external_id = '69382'
order by c.ordinal;
```

## Verified baseline

On December 4, 2026, the WordPress catalog, Postgres stream and published index contained 1,480 episodes. Of 884 episodes with a publisher transcript link, 883 had a prepared publisher transcript. Episode 1460 linked to Richard Dolan's transcript, also used on episode 1458. Its original attachment is captured and the importer retries the flagged link on subsequent runs.

The final Windows launcher run (`8ac5e89b-2c8c-4228-b089-13ba2cf328f8`) changed zero episodes, uploaded zero objects and exited successfully. Episode 1450's stored DOCX and normalized text passed hash verification. Its 11 chapter descriptions matched the original export, with intervals from 00:00–01:32 through 45:50–51:32.

To run the focused tests in an environment containing the script dependencies:

```sh
python -m unittest discover -s packages/source-intake
```

