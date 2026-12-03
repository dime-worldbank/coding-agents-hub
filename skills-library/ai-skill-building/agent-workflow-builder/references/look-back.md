# Look back: learning from earlier sessions

The user has already done this task with an agent a few times, in earlier
chats. What they asked for and corrected there is the best starting point for
a workflow: it is their own words, and what they said more than once is what
matters most.

## 1. Find the logs

Ask the user which task you are looking for, in a few words, if they have not
said. Then find the earlier sessions. If the user named a folder, use that one
and look nowhere else. Otherwise ask before reading anything outside the
project folder, and say which folder you want to read and why.

| Tool | Where earlier sessions usually are |
|---|---|
| Claude Code | A folder per project under `~/.claude/projects/`, named after the project's path with `/` replaced by `-`. One `.jsonl` file per session |
| GitHub Copilot in VS Code | Not in the project folder. Ask the user to export the chats they remember (Command Palette, **Chat: Export Chat...**) into a folder such as `chat-exports/` in the project |
| Anything else, or not found | Ask the user. Pasted chats or notes saved as `.md` or `.txt` files work as well |

Read only logs of this project. Session logs can contain anything the user
ever pasted, so do not copy content from them into files, and do not repeat
passwords, keys, personal data or anything unrelated to the task in your reply.

## 2. Read what the user wrote, not everything

Session logs are long, and most of it is tool output. Run:

```
python3 <this skill's folder>/scripts/user_messages.py <folder with the logs>
```

It prints only what the user typed, by session and date. Use `--contains WORD`
to narrow to sessions about the task. If Python is not available, write the
same small extraction in a language that is, or read the exported files
directly if they are short.

Open a full log only to see what the agent had done just before a correction
that you cannot understand on its own.

## 3. Collect what repeats

Go through the user's messages and collect, for this task only:

| Kind | What to look for |
|---|---|
| **The ask** | How the user asked for the task each time. What they always included |
| **Repeated corrections** | Something the user corrected in two or more sessions. This is the strongest signal: the agent keeps getting it wrong without being told |
| **One-time corrections** | Said once. May be a rule, may be a fix for one case |
| **Decisions** | Answers to "is this A or B?" |
| **Checks the user asked for** | "Did you verify...", "show me the...", "run the test" |
| **Stops** | Places the user interrupted, or said "ask me first" |
| **Facts about the project** | Where things are, what must not be changed |
| **Changes of mind** | A rule given in one session and reversed later. The later one counts |

For each entry keep the user's wording, the number of sessions it appeared in,
and the date of the most recent one.

## 4. Report and confirm

Show the user a short list, most repeated first:

```text
Said in 3 of 4 sessions
- "Quotes must be copied exactly, do not fix the spacing." (last: 12 Nov)
Said in 2 of 4 sessions
- "One sentence per lesson." (last: 20 Nov)
Said once
- "Theme 2 for anything about audit." (5 Nov)  ← rule, or a one-off?
Changed
- 5 Nov: "split do and don't into two rows". 20 Nov: "one row per passage". I take the later one.
```

Say how many sessions you read and how many were about this task; you judge
that from what the user asked for in each. Count "said in N of M" over the
sessions about this task only. Then ask:

1. Is anything on the list wrong, or no longer what you want?
2. For the entries said once: is each a rule, or a fix for that one case?
3. Is there anything you always do afterwards by hand that never made it into a chat?

## 5. Hand over

What the user confirms is the starting list for **Capture** (Part 2): go on to
`references/capture.md` at step 2 with this list, adding anything from the
current chat. Tell the user that the resulting skill is untested until a new
chat has run it on cases it has not seen.
