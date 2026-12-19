# Follow-up sequence (touches 2 and 3)

Companion to `messaging.md`, which covers first touch only. Same rules: under 80 words, no em
dashes, no exclamation points, no banned words, plain text, peer tone, sign "Christian" on email
and nothing on LinkedIn.

**One caveat worth stating.** The verified facts file covers products, proof points and message
rules. It does not prescribe a follow-up cadence, so the sequence structure below is my judgment,
not something verified. Every fact and customer claim inside the messages does come from the file.

## Cadence

| Touch | When | Job |
|---|---|---|
| 1 | Day 0 (Jan 5 or 6) | The segment message in `messaging.md` |
| 2 | Day 4 or 5 | Deliver the case study you offered. No new ask |
| 3 | Day 10 to 12 | One direct question with an easy way out |
| 4 | Optional, day 20 | Only if you want the list worked twice. Otherwise stop at 3 |

Reply in the same thread rather than starting a new one. It keeps the subject line, and threaded
replies land better than fresh sends to a cold address.

Most replies to cold outreach arrive on touch 2 or 3, not touch 1. If the September and November
sends were single touches, that alone could explain the silence.

## Touch 2: deliver the proof

The case study follows from whichever one you offered in touch 1. Two ways to play it:

| Option | When to use it |
|---|---|
| **Deliver the one you offered** (recommended) | Default. You said you would send it, so send it. It reads as following through rather than chasing |
| Switch to a different proof | Only if touch 1 went to a segment where you now think the angle was wrong, for example you led on cost to a technical owner who cares about consolidation |

**Manufacturing, utilities, co-ops (InterBel):**

> Here's the InterBel writeup.
>
> One-person IT team, end-of-life UCS and NetApp, about 45 percent off VMware. The lab was built in
> under two hours.
>
> The part most plant IT people care about: storage and networking sit in the same OS, so there's no
> vSAN or NSX line to renew.
>
> Christian

**Counties, cities, education (Lancaster):**

> Here's the Lancaster writeup.
>
> Fifteen years on VMware, about 150 thousand a year back, and vSAN replaced on the same hardware.
>
> For a county the relevant part is one line item instead of three: hypervisor, storage and backup.
>
> Christian

**Credit unions, banks, insurers (Alinsco):**

> Here's the Alinsco writeup.
>
> They moved off VxRail during business hours. Their CIO said no one even knew it happened, and he
> never took a Broadcom quote.
>
> For a branch network the useful part is that nothing had to be rebuilt afterward. The settings
> carry over.
>
> Christian

**Healthcare and multi-site retail (Topgolf):**

> Here's the Topgolf writeup.
>
> Over 100 sites, 6-node VxRail clusters down to 3-node, and Rubrik dropped entirely. Fleet upgrades
> went from 2 to 3 months down to 3 weeks.
>
> The upgrade window is usually the part that matters when you run a lot of small sites.
>
> Christian

**MSPs and providers (NETdepot):**

> Here's the NETdepot writeup.
>
> About 80 percent off their infrastructure software spend, and NSX replaced with the built-in SDN.
>
> For a provider the number that matters is cost per client node, since it sits in your margin
> rather than your budget.
>
> Christian

## Touch 3: one direct question

Near enough segment-neutral. The easy out is the point: it gets you a clean no instead of silence,
which is worth more than another unanswered send.

> Are you rethinking the stack with the Broadcom pricing, or is that settled for now?
>
> If it's settled, say so and I'll stop.
>
> Christian

Two alternates to rotate so a batch doesn't look identical:

> Is virtualization something you're looking at for 2027, or not a priority right now?
>
> Either answer is useful.
>
> Christian

> Worth a conversation, or should I leave it?
>
> Christian

## Touch 4, optional

Only if you want a second pass at the list. Otherwise stop at three and move the name to a
nurture list for the next quarter.

> Closing the loop on this one. If VMware renewal comes up later in the year, I'm around.
>
> Christian

## Before January 5

The pause is the right window for the deliverability checks, since none of them need the campaign
to be running:

1. **Seed test.** Send one message to a Gmail address and one to an M365 address you control.
   Check whether it lands in Primary, Promotions or spam. Tracking is off by design, so this is
   the only way you get placement data.
2. **Bounce rate.** Pull it for everything sent so far. Above a few percent and the domain
   reputation is the problem, not the copy.
3. **Provider match.** Gmail to Gmail, M365 to Microsoft, where you can sort the list that way.
4. **Domain age and warming.** If the sending domain is new or was not warmed, that outranks
   everything else on this page.
