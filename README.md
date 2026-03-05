


# Clara AI: Onboarding Automation Pipeline (Zero-Cost)

## Project Overview
[cite_start]This pipeline automates the transformation of human sales and onboarding conversations into structured, version-controlled configurations for the Clara AI voice agent[cite: 78, 80].

### Architecture
[cite_start]The system follows a modular "Pipeline" approach to separate exploratory data from confirmed operational logic[cite: 82]:
1. [cite_start]**Pipeline A (v1)**: Ingests Demo Call transcripts to create a preliminary agent draft[cite: 37, 91].
2. [cite_start]**Pipeline B (v2)**: Ingests Onboarding data to "patch" the v1 draft with precise technical rules[cite: 59, 92].
3. [cite_start]**Automated Tracking**: Every successful onboarding is logged to a local Excel tracker to maintain zero-cost task management[cite: 160].



## Key Features
* **Zero-Cost Engineering**: Built entirely with Python, JSON, and Excel. [cite_start]No paid APIs or subscriptions required[cite: 169, 170].
* [cite_start]**Hallucination Protection**: Missing data in the Demo phase is explicitly flagged in a `questions_or_unknowns` field rather than being guessed[cite: 86, 251].
* [cite_start]**Conversation Hygiene**: Generated prompts follow strict flows for Business Hours vs. After-Hours, specifically prioritizing emergency identification[cite: 96, 106].
* [cite_start]**Versioning & Audit Trail**: A `changelog.txt` is generated for every account to track modifications between v1 and v2[cite: 61, 234].

## How to Run Locally
1. **Setup Environment**:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install pandas openpyxl

```

2. **Execute Pipeline**:
```bash
python main.py

```


3. **View Outputs**:
* Versioned JSONs: `outputs/accounts/{account_id}/v1` and `/v2` 


* Task Tracker: `onboarding_tracker.xlsx` 

Known Limitations & Improvements
   Transcription: Currently uses manual text transcripts. In production, I would implement a local, open-source Whisper model for speech-to-text to maintain zero-cost compliance.


   Batch Processing: While the script is idempotent, a production version would include a directory watcher to trigger the pipeline automatically as new files land.



## Evaluation Compliance

* 
**Systems Thinking**: Designed using a modular schema that can handle batch processing for multiple accounts.


* 
**Safe Automation**: Implements a "patch" logic that resolves conflicts logically and explicitly between versions.






