-- total_launches
SELECT COUNT(*) as total_launches FROM launches;

-- success_rate_overall
SELECT AVG(Outcome) as success_rate FROM launches;

-- success_by_site
SELECT LaunchSite, AVG(Outcome) as success_rate, COUNT(*) as n FROM launches GROUP BY LaunchSite ORDER BY success_rate DESC;

-- avg_payload_by_orbit
SELECT Orbit, AVG(PayloadMass) as avg_payload FROM launches GROUP BY Orbit;

-- trend_by_year
SELECT strftime('%Y', Date) as Year, AVG(Outcome) as success_rate, COUNT(*) as n FROM launches GROUP BY Year ORDER BY Year;

-- top_boosters
SELECT BoosterVersion, AVG(Outcome) as success_rate, COUNT(*) as n FROM launches GROUP BY BoosterVersion ORDER BY success_rate DESC;

