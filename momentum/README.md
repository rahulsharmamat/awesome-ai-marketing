# AI Tools Momentum Index

Which tools on the [Awesome AI Marketing](../README.md) list are gaining attention, and which are cooling off. Rebuilt automatically every Monday by [a GitHub Action](../.github/workflows/momentum.yml); nobody edits these numbers by hand.

**Last updated:** 30 November 2026

**This month's biggest mover:** Mailchimp (+122%). **Cooling off most:** ChatGPT (-22%).

![Momentum chart](chart.svg)

| Rank | Tool | Momentum | Wikipedia views (28 days) | Change | HN mentions (28 days) | Change | GitHub stars | Stars gained (28 days) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Mailchimp | **+122%** | 7,416 | +122% | 37 | +121% | – | – |
| 2 | Perplexity | **+99%** | 55,109 | -10% | 243 | +208% | – | – |
| 3 | Figma | **+60%** | 16,192 | -17% | 166 | +136% | – | – |
| 4 | PostHog † | **+36%** | – | – | 39 | +36% | 41,256 | – |
| 5 | Notion | **+26%** | 9,980 | -17% | 118 | +70% | – | – |
| 6 | Astro † | **+17%** | – | – | 9 | +17% | 64,347 | – |
| 7 | n8n | **+16%** | 9,630 | -1% | 43 | +33% | 212,572 | – |
| 8 | CapCut | **+15%** | 28,271 | +34% | 1 | -4% | – | – |
| 9 | Claude | **+14%** | 190,671 | +6% | 7,825 | +21% | – | – |
| 10 | Model Context Protocol | **+13%** | 34,366 | -4% | 14 | +30% | 92,372 | – |
| 11 | Canva | **+9%** | 80,525 | -10% | 53 | +28% | – | – |
| 12 | Zapier | **+8%** | 3,166 | -14% | 14 | +30% | – | – |
| 13 | Ahrefs † | **+7%** | – | – | 4 | +7% | – | – |
| 14 | Semrush | **+6%** | 3,151 | -9% | 5 | +20% | – | – |
| 15 | Gemini | **+5%** | 60,118 | -27% | 1,624 | +37% | – | – |
| 16 | Grammarly | **+5%** | 9,754 | -4% | 16 | +14% | – | – |
| 17 | Vercel | **+4%** | 13,000 | -7% | 310 | +16% | – | – |
| 18 | Adobe Firefly | **+4%** | 2,072 | -4% | 4 | +12% | – | – |
| 19 | Listmonk † | **+0%** | – | – | 0 | +0% | 24,521 | – |
| 20 | Evidence † | **+0%** | – | – | 0 | +0% | 7,155 | – |
| 21 | GrowthBook † | **+0%** | – | – | 1 | +0% | 8,671 | – |
| 22 | ElevenLabs | **-1%** | 29,817 | -1% | 37 | -2% | – | – |
| 23 | HeyGen | **-2%** | 2,092 | -11% | 3 | +8% | – | – |
| 24 | Descript † | **-3%** | – | – | 3 | -3% | – | – |
| 25 | Midjourney | **-4%** | 12,512 | -11% | 18 | +2% | – | – |
| 26 | Runway | **-7%** | 3,540 | -18% | 1 | +4% | – | – |
| 27 | Umami † | **-7%** | – | – | 1 | -7% | 40,490 | – |
| 28 | Ghost | **-8%** | 1,276 | -1% | 0 | -14% | 55,960 | – |
| 29 | Streamlit † | **-13%** | – | – | 2 | -13% | 46,566 | – |
| 30 | NotebookLM | **-15%** | 8,232 | -30% | 7 | +0% | – | – |
| 31 | Google Analytics | **-21%** | 2,722 | -30% | 13 | -12% | – | – |
| 32 | ChatGPT | **-22%** | 1,495,592 | -39% | 1,346 | -5% | – | – |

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
