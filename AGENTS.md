# Groundsocial research skills

This repo holds social media research workflows as Agent Skills under `skills/<name>/SKILL.md`. When the user asks
for social or web research (viral posts, trends, Reddit pain points, competitor ads, influencers, app reviews,
brand mentions, launch reactions, leads, hashtags, music, Telegram channels), open the matching `SKILL.md` and
follow its workflow:

| Need | Skill |
|---|---|
| Posts that beat an account's normal performance | `skills/viral-outlier-finder` |
| Problems and frustrations in a market | `skills/reddit-pain-point-miner` |
| A competitor's live ads | `skills/competitor-ad-teardown` |
| Creators for a niche or campaign | `skills/influencer-shortlist`, `skills/creator-vetting` |
| What app users complain about | `skills/app-review-insights` |
| What is trending today | `skills/trend-radar`, `skills/tiktok-trend-scan`, `skills/hashtag-research`, `skills/music-trend-tracker` |
| How a launch landed | `skills/launch-buzz-tracker` |
| People asking for a product like yours | `skills/lead-signals` |
| What people say about a brand or topic | `skills/brand-mention-scan`, `skills/cross-platform-digest` |
| A community or channel | `skills/subreddit-research`, `skills/telegram-channel-monitor` |
| A competitor's social accounts | `skills/competitor-social-audit` |
| Video content and comments | `skills/youtube-transcript-research`, `skills/comment-mining` |
| Anything else (auth, endpoints, errors) | `skills/groundsocial-api` |

Data comes from the Groundsocial API (`https://api.groundsocial.dev`, key in `GROUNDSOCIAL_API_KEY`) or its MCP
server (`https://api.groundsocial.dev/mcp`). Everything is read-only public data. Tell the user before a run that
will cost more than about 200 credits.
