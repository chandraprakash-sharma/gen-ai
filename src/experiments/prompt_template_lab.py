
import requests

url = "http://localhost:11434/api/generate"

# 1. System prompt
system_prompt = """
You are an expert .NET application log classifier.

Classify each log into exactly one category:
- Information
- Warning
- Error

Apply these rules in strict priority order:
1. If the log contains an HTTP 5xx status code, choose Error.
2. Otherwise, if the log explicitly describes a failure or exception, choose Error.
3. Otherwise, if the operation completes but reports skipped entries, choose Warning.
4. Otherwise, if processing time exceeds the stated expected limit, choose Warning.
5. Otherwise, if the log explicitly describes a successful operation, choose Information.
6. If none applies, choose Warning.

The reason must describe evidence from the current log only.
Never reuse a reason from an example unless it accurately describes the current log.
Do not infer failure from identifiers, such as UserId, or from details not stated in the log.

Return only these two lines, with no extra text or Markdown:
Category: <category>
Reason: <short explanation>

Use only information explicitly stated in the log.
Do not infer or invent details.
"""

# 2. Reusable prompt template
prompt_template = """
Classify the following .NET application log:
Examples:

Log: User successfully logged in.
Category: Information
Reason: The login completed successfully.

Log: Payment processing took 8 seconds. Expected processing time is 2 seconds.
Category: Warning
Reason: Processing time exceeded the expected limit.

Log: System.InvalidOperationException: Database connection failed.
Category: Error
Reason: The application encountered a database connection failure.

Log: Cache refresh completed in 300 ms, but 12 entries were skipped.
Category: Warning
Reason: Some entries were skipped during the operation.

Now classify this log:

{log_message}
"""
def classify_log(log_message):
    user_prompt = prompt_template.format(
        log_message=log_message
    )

    payload = {
        "model": "llama3.2",
        "system": system_prompt,
        "prompt": user_prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()

    result = response.json()
    return result["response"]

# 3. Sample log
log_message = """
Payment processing took 8 seconds.
Expected processing time is 2 seconds.
"""

# 4. Insert actual data into template
user_prompt = prompt_template.format(
    log_message=log_message
)

logs = [
    "Import completed, but 3 records were rejected."
]

for log in logs:
    print("\nINPUT LOG:")
    print(log)

    print("\nCLASSIFICATION:")
    print(classify_log(log))
