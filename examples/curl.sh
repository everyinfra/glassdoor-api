#!/usr/bin/env bash
# Glassdoor API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Glassdoor API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search Microsoft
#   bash examples/curl.sh profile "<company url>"    # search 结果里的 url / the url from a search result
#   bash examples/curl.sh reviews "<company url>"
#   bash examples/curl.sh salaries "<company url>"
#   bash examples/curl.sh interviews "<company url>"
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|reviews|salaries|interviews> <value>"}
value=${2:?"value: a company name or a company url"}

case "$action" in
  search)                                    params="{\"keyword\":\"$value\"}" ;;
  profile | reviews | salaries | interviews) params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, reviews, salaries or interviews)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"glassdoor\",\"action\":\"$action\",\"params\":$params}"
echo
