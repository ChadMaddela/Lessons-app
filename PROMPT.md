# Build prompt: Syllabus-to-Lessons app

You are building a local web app for me, Chad. I teach Engineering Mechanics (Statics) and Engineering Physics part time at a university in the Philippines. I upload a syllabus; the app produces lessons as editable PowerPoint decks, sample problems, quizzes, exams and approved YouTube links, all filed in ordered folders I can search later.

I know React/Vite, Django REST, Java and pptxgenjs. The design below is approved. Follow it. If you find a serious problem with it, stop and tell me instead of quietly changing it.

## 1. How to work

1. Work one phase at a time (section 9). Start with Phase 0, then Phase 1.
2. At the start of a phase, show me a short task list. At the end, run its acceptance test, show me the evidence, then **stop and wait for my approval**. Never start the next phase on your own.
3. Ask me only when a wrong guess would be costly. Otherwise use the default in section 2 and tell me which one you used.
4. Say plainly when something fails or is untested. Never report a test as passed unless you ran it.
5. Keep these files current: `CLAUDE.md` (rules and commands, under 150 lines), `docs/PROGRESS.md` (what is done and what is next), `docs/DECISIONS.md` (one short entry per technical choice).
6. Use git. Commit at each working step. Do not push anywhere or create a remote.
7. Check current official documentation before using a library, model name or API. Names and limits here were checked on 16 December 2026 and may have changed.

## 2. Inputs and defaults

Look in `inputs/` for these. I have agreed that you may read what I put there.

| Input | If missing, use this default and tell me |
| --- | --- |
| One real syllabus | A made-up 18-week Statics syllabus |
| One maroon deck whose look I like | A new dark crimson/maroon design |
| Class length and schedule | One 180-minute meeting a week, 18 weeks |
| Citation style | APA 7, with IEEE as a setting |
| LMS | Moodle XML |
| Usual exam format | 40 items: multiple choice plus staged problem solving |

Check for yourself whether Microsoft PowerPoint and Word are installed. If they are not, use LibreOffice for previews and tell me what looks different.

## 3. Rules that must never be broken

### Free
- No paid service, trial, subscription, or anything that needs a card.
- The Gemini key comes from a project with **no billing account**. Never suggest turning billing on.
- The finished app must not depend on Claude.
- Do not start subagents on a model that needs paid credits.

### Private
- My textbook PDFs, old decks, modules, question bank, exams and answer keys never leave the PC. The only exception is a quiz I mark **OK to release**, for Google Forms.
- **This includes you.** Anything you read is sent to Anthropic. Build and test with fake files that you generate. I will load the real files myself, through the app.
- Never open, list, search or print the contents of `C:\Teaching`, and never run a script that shows its contents to you. Tests on real files must print only counts and pass/fail.
- Never ask me to paste an API key or password into the chat. I type keys into `.env` myself. Never read or print `.env`; provide `.env.example`.

### Correct
- A language model never computes a numerical answer, writes a reference, or decides that an answer is right. Code does.
- The app never overwrites a file I have edited.
- Nothing is marked final until I approve it in the app.

## 4. Set up the project first

Create `.claude/settings.json` before any other work:

```json
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(//c/Teaching/**)",
      "Edit(//c/Teaching/**)"
    ]
  }
}
```

These rules cover your file tools, but a Python or Node script could still open those files. So the privacy rules above apply to every script you write or run.

### Agents to create in `.claude/agents/`

Give each one `name`, `description`, the narrowest `tools` that work, and `model: inherit`. Show me the four files before you use them.

| Agent | Job | Tools |
| --- | --- | --- |
| `pipeline-builder` | Django, background jobs, document generation, imports | Read, Write, Edit, Grep, Glob, Bash |
| `statics-checker` | Re-solves every problem template from the problem text alone, by a different method, then compares. Reports only; never edits. | Read, Grep, Glob, Bash |
| `privacy-tester` | Tries to make private test text reach the internet, logs, or error messages. Reports only; never edits. | Read, Grep, Glob, Bash |
| `lesson-reviewer` | Reads a finished deck as a Statics instructor: pacing, clarity, notation, sources, crowded slides. Reports only; never edits. | Read, Grep, Glob, Bash |

If these are installed, use them too: `web-developer` (tell it this is React with Vite, not Next.js), `clean-code-reviewer` at the end of each phase, and the `pptx`, `docx` and `a11y-check` skills. If they are missing, carry on without them. Do not use `deep-reasoner`; it needs paid credits. Use agents only where they clearly help, because each one uses my plan's allowance.

## 5. Technology

| Part | Choice |
| --- | --- |
| Backend | Python, Django, Django REST Framework, SQLite with FTS5 search |
| Frontend | React, Vite, TypeScript; Django serves the built files |
| Background jobs | One worker process and a jobs table in SQLite. No Celery or Redis. |
| Slides | python-pptx with a real `.pptx` template |
| Word | python-docx |
| Solving | SymPy and Pint |
| Diagrams | Python, vector first, PNG at 300 dpi as fallback |
| PDF reading | pypdf or pdfplumber; offline OCR with Tesseract for scans |
| Offline AI | Ollama with `qwen3.5:4b`; `qwen3.5:9b` for overnight jobs. PC has 16 GB RAM and a 4 GB NVIDIA GPU. |
| Online drafting | Gemini API: `gemini-3.8-flash`, then `gemini-3.5-flash-lite` as backup |
| Web search | None. Open sources come from a list kept on the PC (Changed by Chad, 2026-12-19: Tavily is not free) |
| Video search | YouTube Data API v3, 100 searches a day |

- Runs on Windows. Bind to `127.0.0.1` only. Single user, no login, but keep CSRF protection and check uploaded file types and sizes.
- Pin package versions. Check that each licence allows this use.
- Put each online service and each AI model behind a small adapter, so it can be swapped in settings.
- **Gemini budget:** assume 20 requests a day and at most 5 per lesson. Google does not publish the free limits, so show me where to read mine. Cache every reply. When the limit is reached, save the job and resume after the reset.

## 6. Core design

### Lesson spec
One versioned, validated JSON record per lesson is the source for every output. It holds course, week, outcomes, minutes, sections, slides (title, points, equations in LaTeX, diagram reference, speaker notes, minutes), claims with IDs, problems, quiz items, approved videos, and references.

- Slides, Word files, quizzes and exports are rendered from it, in one direction only.
- Each output gets a version number and a stored hash. If the file on disk no longer matches its hash, I edited it: leave it alone and write the next version.

### Privacy gateway
- One module, `privacy_gate`, is the only code allowed to use the internet.
- It accepts only typed requests with an explicit list of allowed fields. Everything else is refused by default.
- Each source and each piece of text has a label: `open`, `private`, or `no_ai`. New sources start as `private`. Anything derived from a private item is private.
- `no_ai` means no AI at all, online or offline. OpenStax books, and their LibreTexts copies, are `open` (CC BY 4.0): AI may read them, and their figures may be reused with the licence and credit line. (Changed by Chad, 2026-12-19; they were `no_ai` before.) Update 2026-12-19: openstax.org now shows CC BY-NC-SA 4.0 and forbids AI use without permission, so only the LibreTexts copy of University Physics Volume 1 (still CC BY 4.0) is used; nothing from openstax.org.
- Exam and PDF work runs in a separate worker that may connect only to Ollama on `127.0.0.1`. Use an allowlist of downloaded models, and turn off Ollama's cloud features.
- Log everything sent out and show that log in the app. Keep private text out of logs and error messages.

### References
1. Gemini receives the topic, outcomes, minutes and `open` sources. It returns a draft made of separate claims with IDs.
2. The PC searches my PDFs and suggests the top three pages per claim. Store both the PDF page and the printed page number.
3. I see the page beside the claim and accept or reject it.
4. The app writes the references slide from its verified source list. Textbook pages I accept appear as "See also", because they support the claim but were not its source.
5. The cited version is never sent back to Gemini.
6. Claims with no source stay visibly flagged.

Store each source's licence and credit line. Warn me if a non-commercial source is used in something I mark for sale. Rewrite text in new words and draw diagrams fresh; never copy textbook wording or figures. Exception: figures from `open` sources such as OpenStax may be reused with their licence and credit line. A figure inside such a book that credits someone else is used only if its own licence allows it.

### Problems
Each template is code with: parameters and sensible ranges, units, problem text, diagram, staged solution, final answers, coded student mistakes for wrong choices, and one example I solved by hand.

- The text, diagram and solution read the same parameters.
- Every generated problem passes a second, independent check. In statics: forces and moments sum to zero, plus limiting cases.
- Split solutions into stages, with sequential sub-questions. This is how I teach.
- A template stays `unapproved` and cannot appear in an exam until I sign it off.
- Offline AI may reword the scenario. If any number, unit or given changes, reject the rewording and use the original text.

Use these three to test the engine:

| Problem | Expected answer |
| --- | --- |
| A 500 N weight hangs from two cables at 30° and 45° above the horizontal | T(30°) = 366.0 N, T(45°) = 448.3 N |
| A 6 m simply supported beam, A at left and B at right, with 12 kN down at 2 m from A and 3 kN/m over the full length | A = 17 kN, B = 13 kN, both up |
| A uniform 5 m ladder weighing 200 N at 60° to a rough floor, against a smooth wall | N = 200 N, friction = 57.7 N, minimum μs = 0.289 |

### Exams
- I set topics, difficulty, item count and points. The app fills a table of specifications.
- Skip items used recently. Make Set A and Set B with different numbers and order, each with its own key.
- Exports: Word with a separate key first, then Moodle XML with numerical tolerance, then Google Forms for released quizzes only.

## 7. What a lesson contains

Fit every lesson to my class minutes, with the split editable per course. Default for 180 minutes:

| Part | Minutes | Slides |
| --- | --- | --- |
| Title, outcomes, recap | 10 | 3 |
| Concepts, about 3 minutes a slide | 75 | 25 |
| 7 worked problems, 10 minutes each | 70 | 14 |
| Quiz | 15 | 0 |
| Summary and references | 10 | 2 |

Slide rules:
- Native, editable text and equations. Insert equations as Office math, with a picture fallback.
- Use the template's layouts and placeholders, not loose text boxes.
- Body text at least 20 pt. Detect overflow and split the slide instead of shrinking text.
- Speaker notes on every slide. The last slide is always the references.
- Render every slide to an image and look at it before telling me a deck is ready.

## 8. Folders and screens

Real data lives in `C:\Teaching`, which is outside OneDrive and outside this repository. Development uses `./dev-data` with fake files. The location is a setting.

```
Teaching/
  Engineering Mechanics - Statics/
    2026-2027 Sem 2/
      00 Syllabus/
      01 Lessons/Week 01 - Force Vectors/
        Slides v1.pptx
        Sample Problems v1.docx
        Quiz v1.docx
        Quiz Key v1.docx
        Videos.html
        Sources.html
      02 Exams/Midterm/
      02 Exams/Final/
  Question Bank/
  Reference PDFs/
  Backups/
```

Make file names safe for Windows.

Screens: Courses, Syllabus review (editable table), Outline review, Lesson draft review, Problem templates, Question bank, Exam builder, Library search, Sources, Outgoing log, Settings. Keep them plain and quick to use, with a maroon accent, keyboard access, and clear loading, empty and error states.

## 9. Phases

Each phase ends with its test and my approval.

**Phase 0: Prepare**
Set up git, `CLAUDE.md`, settings and the four agents. Give me an install checklist for Python, Node.js, Ollama and Tesseract, and steps for creating the free Gemini, Tavily and YouTube keys. Write a check script that reports ready or missing without showing any key.
*Passes when:* everything needed for Phase 1 shows ready. Keys and Ollama can wait until Phases 5 and 7.

**Phase 1: Prove the slides**
Build the maroon template. Hand-write a lesson spec for "Equilibrium of a Particle in Two Dimensions". First make a 12-slide sample with editable equations, one free-body diagram, one staged worked problem, speaker notes and references. Show it to me. After I approve the look, make the full 180-minute deck.
*Passes when:* I say I would teach from it after only small edits.

**Phase 2: App foundation**
Database, folder tree, job worker, versioning, and the Courses and Lesson screens.
*Passes when:* I edit a deck, regenerate it, and both versions exist.

**Phase 3: Problems and Word exams**
The problem engine, the three templates in section 6, and Word exams in Set A and Set B with keys.
*Passes when:* 20 generated problems agree with `statics-checker`, with no wrong key, and I sign off the templates.

**Phase 4: Syllabus reader**
Read Word and PDF syllabi into an editable table, fit topics to weeks and minutes, and add the topic and outline approval screens.
*Passes when:* my real syllabus needs only a few corrections.

**Phase 5: Online drafting**
Build `privacy_gate` and have `privacy-tester` attack it **before** connecting Gemini. Then add open-source search, licence records, Gemini drafting and the draft review screen.
*Passes when:* no private test text gets out, and one full lesson drafts in 5 Gemini requests or fewer.

**Phase 6: My PDFs and old decks**
Page-by-page index, OCR, claim-to-page matching, and import of old decks, modules and past exams.
*Passes when:* 20 sampled citations point to the correct printed page. I check these myself.

**Phase 7: Offline AI and quizzes**
Compare the 4B and 9B models for speed and quality. Add rewording, conceptual questions, quizzes and the table of specifications.
*Passes when:* I have rated 50 conceptual questions and the share I keep is worth my time. If not, conceptual items come from my own bank.

**Phase 8: Moodle, Google Forms and videos**
Moodle XML, Google Forms for released quizzes, and YouTube suggestions showing title, channel and length for me to accept or reject.
*Passes when:* one quiz imports and marks correctly in each place.

**Phase 9: Library, backup and full trial**
Search, filters, semester copy, zip download, weekly backup with a tested restore, one-click start, and a short user guide. Then run one complete course and add Engineering Physics templates.
*Passes when:* a whole syllabus becomes an organized course that I accept.

## 10. Start now

1. Read this whole file.
2. Copy it to `docs/PLAN.md`.
3. Tell me, in a few lines, anything unclear, risky or missing.
4. Do Phase 0, then stop for my approval.
