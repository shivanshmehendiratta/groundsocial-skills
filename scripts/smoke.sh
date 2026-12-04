#!/usr/bin/env bash
# Needs curl and jq. Runs one cheap call from each skill against the live API (about 60 credits). Needs GROUNDSOCIAL_API_KEY.
set -u
gs() { curl -sS -G "https://api.groundsocial.dev$1" -H "Authorization: Bearer $GROUNDSOCIAL_API_KEY" "${@:2}"; }
fail=0
check() {
  local name=$1; shift
  # Fails on a top-level {"error": ...}; composite responses may carry per-leg errors, which are fine.
  if "$@" | jq -e 'type == "object" and has("error")' >/dev/null; then echo "FAIL $name"; fail=1; else echo "ok   $name"; fi
}
check groundsocial-api            gs /v1/utility/find --data-urlencode "task=reddit posts about a product"
check brand-mention-scan          gs /v1/prism/mentions --data-urlencode "name=Supabase" -d platforms=reddit,hackernews,bluesky
check competitor-social-audit     gs /v1/prism/creator-card -d handle=supabase
check creator-vetting             gs /v1/prism/creator-vet -d handle=mkbhd -d platform=tiktok
check subreddit-research          gs /v1/reddit/subreddits/selfhosted/rules
check tiktok-trend-scan           gs /v1/tiktok/trending/hashtags -d country=US -d period=7
check youtube-transcript-research gs /v1/youtube/videos/dQw4w9WgXcQ/transcript -d language=en
check comment-mining              gs /v1/youtube/videos/dQw4w9WgXcQ/comments -d order=top
check viral-outlier-finder         gs /v1/tiktok/users/duolingo/videos
check reddit-pain-point-miner      gs /v1/reddit/search/posts --data-urlencode "q=invoicing software" -d sort=relevance -d t=year -d limit=10
check competitor-ad-teardown       gs /v1/googleads/ads -d domain=notion.com -d region=US
check influencer-shortlist         gs /v1/tiktok/search/users --data-urlencode "q=sourdough"
check app-review-insights          gs /v1/googleplay/apps/com.duolingo/reviews -d depth=20
check trend-radar                  gs /v1/bluesky/trends -d limit=10
check launch-buzz-tracker          gs /v1/hackernews/search --data-urlencode "q=ladybird browser" -d hitsPerPage=10
check lead-signals                 gs /v1/bluesky/search/posts --data-urlencode "q=social listening recommend" -d limit=10
check hashtag-research             gs /v1/tiktok/hashtags/booktok
check cross-platform-digest        gs /v1/search/everywhere --data-urlencode "query=agent skills" -d platforms=reddit,hackernews,bluesky -d limit=10
check music-trend-tracker          gs /v1/applemusic/charts -d country=us -d type=songs -d limit=10
check telegram-channel-monitor     gs /v1/telegram/channels/durov
exit $fail
