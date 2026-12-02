# Sammy's guide

You don't need to write code. Any task in TRACKER.md marked "(steps in SAMMY.md)" has exact steps below. They're the jobs coders skip and judges love: real people, real data, and a submission that doesn't break.

## Step 0: Setup (15 minutes, Tuesday night)
1. Make a GitHub account at [github.com/signup](https://github.com/signup). Text Nick your username.
2. Watch your email for "invited you to collaborate." Click **Accept invitation**.
3. Open the repo link Nick sends you. Click **TRACKER.md**.
4. Click the **pencil icon** at the top right of the file.
5. To claim a task, type your name after `owner:`. To finish one, change `[ ]` to `[x]` and paste a link after `proof:`.
6. Click the green **Commit changes** button, then **Commit changes** again in the popup.

That's how you claim and check off every task.

## Step 1: Start every AI chat with this box
Open ChatGPT or Claude.ai, start a new chat, and paste this first. Then paste the task prompt.

```
CONTEXT: I'm on a 3 person team at a BYU hackathon (Daentra x Quant in Business x OpenAI Student Collective, Dec 1 to 4, 2026). The challenge: use PUBLIC data to build a product or model that helps hospitals understand a population's health or their network of healthcare providers. Judges reward (1) creative use of unexpected data, (2) a model we train ourselves, (3) results that are useful to hospitals. Daentra's mission: "Healthcare runs on what people say happened." They build sensors that create one verified record of each visit, read by everyone who depends on it. An angle we're exploring: hospitals are slow to adopt anything, so instead of selling to them, win the people and places AROUND a hospital (clinics, dentists, pharmacies, nursing homes, schools, EMS) so the hospital has to join. I am not technical. Give me exact steps and real links, no jargon. If you aren't sure a link or fact is real, say so.
```

## Task A: Dataset hunt (due Wednesday noon)
Goal: 10 free public datasets about community health, healthcare providers, or what's happening around hospitals.

1. After the context box, paste:
```
List 15 free, public, downloadable datasets for the United States (Utah if possible) about community health, healthcare providers, or anything happening around hospitals. Think unexpected, not the obvious hospital stats: dental exams, nursing home staffing, people on home medical equipment, power outages, obituaries, school absences, pharmacy data, Medicare billing, provider directories, weather, air quality. For each one give: name, who publishes it, exact URL, how often it updates, the smallest area it covers (county, zip code, or single hospital), and whether you can download a CSV without making an account.
```
2. **Open every link it gives you.** AI makes up links. Only keep the ones that open and have a download button or a data table.
3. Make a Google Sheet called `Daentra datasets` with these columns: Name | Publisher | URL | Updates how often | Smallest area | CSV without login? | Notes.
4. Click **Share**, set it to "Anyone with the link can view," and copy the link.
5. Paste the link after `proof:` on your Task A line in TRACKER.md and check the box.

## Task B: Talk to 2 real people (due Thursday noon)
Why it matters: one real quote from someone who lives the problem beats an extra feature. Most teams never do this.

**Who:** anyone who works in or around a hospital. An ER or floor nurse, a BYU nursing student on clinicals, a pharmacist, a school nurse, an EMT, a clinic front desk worker, a hospital admin, or a dental office manager (dental offices are Daentra's customers).

**How:** text or call and ask for 10 minutes. Ask:
1. What's your job, and where?
2. What do you wish you knew a week earlier than you do now?
3. When does your place get slammed, and how do you find out it's coming?
4. Who outside your building do you count on for information? (Clinics, pharmacies, schools, insurance, anyone.)
5. Nick will add this question Wednesday once the idea is locked.

Write the answers in a Google Doc. Copy their single best sentence word for word. Ask, "Can we quote you by first name and job?" Put the doc link after `proof:` in TRACKER.md.

## Task C: Memo first draft (due Thursday 8pm)
After the context box, paste this and fill in the brackets:
```
Write a memo for hackathon judges, under 400 words, with these sections: What we built. The problem (open with a real person). Data we used (with links). How the model works, in plain English. What we found (lead with one number). Scope (what we did and what we left out on purpose). Here are our notes: [paste README.md, DECISIONS.md, and Kai's results from TRACKER.md]
```
Then read it out loud. If a line sounds like a robot, rewrite it the way you'd text it. Replace any long dashes with commas or periods. Put it in a Google Doc and link it in TRACKER.md.

## Task D: Submission check (due Friday 10am)
1. Open an incognito window (Chrome: **Cmd + Shift + N**).
2. Open the GitHub repo link. Does it load without logging in? It has to be public.
3. Open the Loom link. Does it play? Is it two minutes or shorter?
4. Open the memo. Any typos? Any `[brackets]` left over? Does every link inside it open?
5. Text the group either "submission check passed" or a list of what broke.

## When you're stuck
Stuck for 30 minutes? Text the group. Everyone gets stuck, and waiting quietly is the only wrong move.

At every checkpoint in README.md, post three lines in the group chat: **Done / Next / Stuck**.
