# AI Tools Momentum Index

Which tools on the [Awesome AI Marketing](../README.md) list are gaining attention, and which are cooling off. Rebuilt automatically every Monday by [a GitHub Action](../.github/workflows/momentum.yml); nobody edits these numbers by hand.

**Last updated:** 28 December 2026

**This month's biggest mover:** Grammarly (+57%). **Cooling off most:** Mailchimp (-46%).

![Momentum chart](chart.svg)

| Rank | Tool | Momentum | Wikipedia views (28 days) | Change | HN mentions (28 days) | Change | GitHub stars | Stars gained (28 days) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Grammarly | **+57%** | 20,671 | +106% | 19 | +7% | – | – |
| 2 | CapCut | **+44%** | 50,151 | +76% | 4 | +12% | – | – |
| 3 | Ahrefs † | **+24%** | – | – | 11 | +24% | – | – |
| 4 | Listmonk † | **+24%** | – | – | 6 | +24% | 24,887 | 366 |
| 5 | Streamlit † | **+19%** | – | – | 7 | +19% | 47,042 | 476 |
| 6 | n8n | **+11%** | 8,738 | -9% | 62 | +30% | 215,814 | 3,242 |
| 7 | ElevenLabs | **+6%** | 30,983 | +4% | 42 | +8% | – | – |
| 8 | Ghost | **+5%** | 1,318 | +2% | 2 | +8% | 56,106 | 146 |
| 9 | Claude | **+3%** | 162,700 | -15% | 9,375 | +20% | – | – |
| 10 | Gemini | **+1%** | 46,663 | -22% | 2,028 | +25% | – | – |
| 11 | Midjourney | **+1%** | 12,784 | +2% | 18 | +0% | – | – |
| 12 | Umami † | **+0%** | – | – | 1 | +0% | 41,102 | 612 |
| 13 | Evidence † | **+0%** | – | – | 0 | +0% | 7,235 | 80 |
| 14 | Semrush | **-1%** | 3,479 | +9% | 2 | -10% | – | – |
| 15 | HeyGen | **-2%** | 2,168 | +3% | 1 | -7% | – | – |
| 16 | Zapier | **-2%** | 3,080 | -2% | 13 | -3% | – | – |
| 17 | Runway | **-3%** | 3,108 | -11% | 2 | +4% | – | – |
| 18 | ChatGPT | **-3%** | 994,173 | -34% | 1,710 | +27% | – | – |
| 19 | GrowthBook † | **-4%** | – | – | 0 | -4% | 8,760 | 89 |
| 20 | Google Analytics | **-4%** | 2,611 | -3% | 11 | -5% | – | – |
| 21 | Vercel | **-5%** | 12,190 | -6% | 296 | -4% | – | – |
| 22 | Descript † | **-7%** | – | – | 1 | -7% | – | – |
| 23 | Adobe Firefly | **-10%** | 1,803 | -10% | 1 | -10% | – | – |
| 24 | Notion | **-12%** | 8,841 | -11% | 99 | -13% | – | – |
| 25 | PostHog † | **-14%** | – | – | 30 | -14% | 41,813 | 557 |
| 26 | Model Context Protocol | **-15%** | 31,804 | -7% | 5 | -23% | 93,261 | 889 |
| 27 | Astro † | **-18%** | – | – | 3 | -18% | 64,968 | 621 |
| 28 | Figma | **-18%** | 13,670 | -15% | 121 | -22% | – | – |
| 29 | NotebookLM | **-23%** | 4,770 | -40% | 5 | -6% | – | – |
| 30 | Perplexity | **-25%** | 45,310 | -18% | 156 | -32% | – | – |
| 31 | Canva | **-44%** | 37,318 | -53% | 26 | -34% | – | – |
| 32 | Mailchimp | **-46%** | 3,989 | -43% | 7 | -48% | – | – |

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
