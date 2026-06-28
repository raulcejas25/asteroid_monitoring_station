import requests


def asteroidMonitor(year, pha):
    base_url = "https://jsonmock.hackerrank.com/api/asteroids/search"
    page = 1
    total_pages = 1
    asteroids = []

    while page <= total_pages:
        url = f"{base_url}?discovery_date={year}&page={page}"
        response = requests.get(url)
        result = response.json()

        total_pages = result.get("total_pages", 0)

        for item in result.get("data", []):
            if item.get("pha") == pha:
                period = item.get("period_yr")

                if period is None or period == "":
                    period = 0
                else:
                    period = float(period)

                asteroids.append({
                    "designation": item.get("designation", ""),
                    "period": period,
                })

        page += 1

    asteroids.sort(key=lambda x: (x["period"], x["designation"]))

    return [a["designation"] for a in asteroids]
