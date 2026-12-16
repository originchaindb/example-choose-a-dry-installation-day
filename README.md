# Choose a dry installation day

**Outdoor advertising** · [Watch the animated Workbench lesson](https://originchaindb.com/university/#3808) · [Market Store](https://originchaindb.com/university/animated/market-store/index.html#choose-a-dry-installation-day)

**When might a team put up a paper poster?** A poster team wants a dry day with staff available. A weather feed and a crew calendar answer different parts of that question.

Lay the two calendars on top of each other. Keep dates where the sample forecast shows zero rain and the team is free.

## Get the project

Use Python 3.12. The included sample is fictional. You can start with the offline preview without credentials.

```sh
git clone https://github.com/originchaindb/example-choose-a-dry-installation-day.git
cd example-choose-a-dry-installation-day
python3 -m venv .venv
source .venv/bin/activate
python run.py --check
```

On Windows activate the environment with `.venv\Scripts\Activate.ps1`. The preview uses SQLite in memory. For the actual OriginChainDB exercise, continue below.

## Sample data

The editable input is [sample.json](sample.json). Each row has a unique `id`.

| id | day_no | rain_mm | crew |
| --- | --- | --- | --- |
| A | 1 | 0 | 0 |
| B | 2 | 5 | 1 |
| C | 3 | 0 | 1 |

## Connect OriginChainDB

1. Create or choose a **development** database in [OriginChainDB](https://originchaindb.com/). Open **Connect** and copy its complete HTTPS database URL. Use a database access token that can create, insert into and read the sample table. Leave production data out of the exercise.
2. In a Bash or Zsh terminal, install the [Python SDK](https://github.com/originchaindb/originchaindb-python) and set the connection for this session. Paste the token at the hidden prompt. Keep it out of files and source control.

```sh
python -m pip install -r requirements.txt
export OC_URL='https://replace-with-the-database-address-from-Connect'
printf 'Database token > '
read -rs OC_TOKEN
echo
export OC_TOKEN
python run.py --live --load --check
```

3. The first load creates `unishop.forecast` and inserts the sample. Rerun with `python run.py --live --check` to read it without loading again. If a load fails partway, inspect that table first and start the exercise in a fresh sandbox. The script never drops an existing table.
4. To follow along in Workbench instead, open SQL and run [workbench.sql](workbench.sql) one statement at a time. Skip CREATE and INSERT if the sample already exists.

## Read the results

### 1. Inspect the data

```sql
SELECT day_no, rain_mm
FROM unishop.forecast
ORDER BY day_no;
```

The first and third days look dry, but the weather column alone doesn't tell you who is working.

### 2. Answer the question

```sql
SELECT day_no
FROM unishop.forecast
WHERE rain_mm = 0
AND crew = 1
ORDER BY day_no LIMIT 1;
```

Require the crew flag as well. Day three is our first candidate. The project can read a daily rain forecast from Open Meteo for comparison.

```json
[
  {
    "day_no": 3
  }
]
```

[expected.json](expected.json) contains both results captured on OriginChainDB. The check compares row values and counts without requiring a particular display order.

## Take it further

Compare the OriginChainDB sample with a read-only [Open-Meteo](https://open-meteo.com/en/docs) preview. Set up no key for a noncommercial public sample. Uses public example coordinates and the first three days of daily rain totals. Run `python explore.py` to see the sample without external calls. Use `python explore.py --fetch` only to request a live preview. The sample tool never uploads the results to your database or sends the practice records to the service. Keep tokens in a private environment. Use a test account and review the provider’s rate and usage limits.

After the connected sample run, leave the environment variables set and run `python explore.py`.

## Try a change

A forecast can change. Recheck the current conditions and the crew plan before confirming any work.

Edit a local copy of `sample.json` and run `python run.py`. Leave off `--check` when you change the input. For a new connected run, use a fresh development database. Clear the terminal variables when you finish with `unset OC_TOKEN OC_URL`.
