# AI Tools Momentum Index

Which tools on the [Awesome AI Marketing](../README.md) list are gaining attention, and which are cooling off. Rebuilt automatically every Monday by [a GitHub Action](../.github/workflows/momentum.yml); nobody edits these numbers by hand.

**Last updated:** 07 December 2026

**This month's biggest mover:** Mailchimp (+132%). **Cooling off most:** Canva (-49%).

![Momentum chart](chart.svg)

| Rank | Tool | Momentum | Wikipedia views (28 days) | Change | HN mentions (28 days) | Change | GitHub stars | Stars gained (28 days) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Mailchimp | **+132%** | 7,892 | +126% | 42 | +139% | – | – |
| 2 | Perplexity | **+62%** | 53,894 | -10% | 239 | +134% | – | – |
| 3 | Ahrefs † | **+31%** | – | – | 9 | +31% | – | – |
| 4 | Notion | **+25%** | 9,481 | -20% | 131 | +70% | – | – |
| 5 | n8n | **+24%** | 9,657 | -1% | 64 | +48% | 213,371 | – |
| 6 | CapCut | **+19%** | 30,425 | +37% | 1 | +0% | – | – |
| 7 | Claude | **+5%** | 192,345 | +4% | 7,663 | +7% | – | – |
| 8 | Semrush | **+4%** | 3,256 | -3% | 4 | +12% | – | – |
| 9 | Listmonk † | **+0%** | – | – | 0 | +0% | 24,603 | – |
| 10 | Astro † | **+0%** | – | – | 7 | +0% | 64,587 | – |
| 11 | Evidence † | **+0%** | – | – | 0 | +0% | 7,176 | – |
| 12 | Ghost | **-1%** | 1,323 | -2% | 1 | +0% | 55,990 | – |
| 13 | Grammarly | **-2%** | 11,981 | +23% | 9 | -26% | – | – |
| 14 | Adobe Firefly | **-2%** | 2,024 | -5% | 2 | +0% | – | – |
| 15 | Zapier | **-3%** | 3,211 | -9% | 11 | +3% | – | – |
| 16 | Vercel | **-3%** | 13,387 | -6% | 301 | -1% | – | – |
| 17 | HeyGen | **-3%** | 2,112 | -7% | 2 | +0% | – | – |
| 18 | GrowthBook † | **-4%** | – | – | 0 | -4% | 8,697 | – |
| 19 | ElevenLabs | **-4%** | 31,314 | +11% | 32 | -19% | – | – |
| 20 | Gemini | **-6%** | 55,288 | -35% | 1,648 | +23% | – | – |
| 21 | Streamlit † | **-6%** | – | – | 4 | -6% | 46,669 | – |
| 22 | Umami † | **-7%** | – | – | 1 | -7% | 40,644 | – |
| 23 | Model Context Protocol | **-8%** | 34,408 | -3% | 8 | -13% | 92,619 | – |
| 24 | Runway | **-9%** | 3,514 | -17% | 1 | +0% | – | – |
| 25 | Google Analytics | **-9%** | 2,385 | -38% | 17 | +20% | – | – |
| 26 | Midjourney | **-11%** | 12,297 | -10% | 15 | -11% | – | – |
| 27 | Figma | **-13%** | 15,180 | -21% | 126 | -4% | – | – |
| 28 | Descript † | **-13%** | – | – | 2 | -13% | – | – |
| 29 | NotebookLM | **-23%** | 6,789 | -44% | 7 | -3% | – | – |
| 30 | ChatGPT | **-28%** | 1,269,787 | -52% | 1,350 | -4% | – | – |
| 31 | PostHog † | **-34%** | – | – | 18 | -34% | 41,409 | – |
| 32 | Canva | **-49%** | 54,701 | -52% | 21 | -47% | – | – |

† One signal only (no Wikipedia article), so treat the score with more caution.

## How the score works

For each tool, every available signal compares the last 28 days with the 28 days before:

- **Wikipedia views**: daily page views of the tool's English Wikipedia article, excluding bots ([Wikimedia API](https://wikimedia.org/api/rest_v1/)).
- **Hacker News mentions**: stories and comments matching the tool's name ([HN Algolia API](https://hn.algolia.com/api)). A rough signal of builder interest.
- **GitHub stars**: shown for open-source tools as context, not scored. Stars gained appears once the index has 4 weeks of its own history.

Small numbers are damped (adding 500 views and 25 mentions to both windows) so a jump from 3 to 9 doesn't read as +200%. **Momentum** is the average change across the Wikipedia and Hacker News signals a tool has. It measures attention, not quality: a tool can trend because of bad news too.

Raw weekly numbers live in [data/history.csv](data/history.csv), so anyone can check or reuse them. The code is [momentum.py](momentum.py), standard-library Python with no keys.

## Run it yourself

```bash
python3 momentum/momentum.py
```

Add or change tools in [tools.json](tools.json).

## Data gaps this week

- Ahrefs: no wikipedia data for `Ahrefs`
