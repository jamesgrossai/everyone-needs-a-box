# What I run

The tools behind my box, what each one does for me, what it costs, and
whether you need it on day one. Most people need four things to start. The
rest gets added when a job asks for it, not before.

Prices are what I paid or saw in December 2026. Check them before you buy.

## First, three words

Every AI employee is three things:

| Part | What it is | Mine |
|---|---|---|
| **The computer** | Where it lives and works, day and night | A rented server (VPS) in my name |
| **The harness** | The program that lets the AI do things: read files, run commands, check its own work, try again | Claude Code |
| **The model** | The brain that thinks | Claude |

**What does "agentic" mean?** A chat app answers you and stops. An agent
takes a goal and works through the steps on its own: it opens the files,
runs the commands, sees what broke and fixes it, then tells you what it
did. The model alone can't do that. The harness is what gives it hands.

Harnesses you will hear about: **Claude Code** (Anthropic), **Codex**
(OpenAI), **Hermes Agent** (open source, runs with almost any model). They
all do the same basic job. Pick the one that fits how you work; you can
switch later.

**Why own the computer?** Your rules, your memory, your records and your
jobs live in plain files on a machine in your name. When a better harness
or model shows up (one will), you swap it and keep everything you built.
Rent the brain, own the box.

## Day one: the four things

| Tool | What it does for me | Cost |
|---|---|---|
| **A VPS** (I use Hostinger, KVM 2; [my referral link](https://www.hostinger.com?REFERRALCODE=VUKJAMESIL1F)) | The computer. Runs all night, so jobs happen while I sleep. 2 CPU and 8 GB is plenty. | About $15 a month on a 24 month term |
| **Claude Code** | The harness. I talk to it in plain English and it builds, fixes and runs everything on the server. | Comes with a Claude plan |
| **A Claude plan** | The model. Start on Pro; move to Max when you're in it every day. | Pro $20 a month, Max from $100 |
| **GitHub** | Keeps every version of every file. Nothing gets lost, and every change can be undone. | Free (private repos included) |

Plus one file that costs nothing: your **rules file** (`CLAUDE.md`). Who
approves what, what the AI must never do, where things are. It's the most
valuable thing on the box. This repo starts you with one.

**About that link.** It's a referral link: you get a discount on your
first purchase and I get a cut of it, at no extra cost to you. Any VPS with
2 CPU and 8 GB of RAM running Ubuntu works the same with this repo. Use
whichever host you like.

## How I use it every day

**The Claude Code desktop app.** I open a session on my server from my
laptop, or from my phone, and talk to it like a new hire who has read every
note I ever wrote. It uses my Claude plan, not pay per use, so I don't
watch a meter.

## Added later, when a job needed it

| Tool | What it does for me | Cost | Add it when |
|---|---|---|---|
| **n8n** (self hosted on the VPS) | Scheduled automations and webhooks, like Zapier. Claude Code builds the workflows for me. | Free when you host it yourself | Something should run on a schedule or when another app sends an event |
| **Supabase** | A database. My CRM's contacts, calls and texts get copied there every night, so my records don't live only inside the CRM. | Free tier to start | You want your data in one place you own and can query |
| **Fathom** | Records and transcribes my calls. The box backs up every transcript, so it can read what was said. | Free plan available | You want the box to learn from your calls |
| **Slack** | Where the box reports to me and asks before it does anything that matters. | Free | You want alerts and approvals on your phone |
| **Cloudflare** | Hosts simple web pages the box builds and keeps my domains. | Free for what I use | You want a page or a site |

## What I would skip at first

- **A second harness or model.** Get one working job before you compare
  tools. Already run several? See `docs/more-than-one-ai.md`.
- **A local AI computer** (a big graphics card at home). The thinking
  happens in the cloud either way; a $15 server does the rest.
- **Write access to anything.** Start read only. The box earns write
  access one tool at a time, after it passes the tests in `docs/tests.md`.

## Where to go next

Follow `SETUP.md`. It walks through the four day one things in order, then
your rules file, memory, and one job that runs every night.
