import requests
import json

a = """
query {
  Media(search: "Chiikawa", type: ANIME) {
    id
    title { romaji native english }
    popularity
    averageScore
    episodes
    status
    startDate { year month day }
    nextAiringEpisode { airingAt episode }
    coverImage { large }
  }
}
"""

b = requests.post("https://graphql.anilist.co", json={"query": a})
print("status:", b.status_code)
c = b.json()
print(json.dumps(c, indent=2, ensure_ascii=False))

with open("data/anilist_chiikawa.json", "w", encoding="utf-8") as f:
    json.dump(c, f, indent=2, ensure_ascii=False)
print("saved")