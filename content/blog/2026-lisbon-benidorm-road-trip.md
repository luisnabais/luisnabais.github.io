Title: Lisbon to Benidorm and back in a Model 3: a road trip in numbers
Slug: lisbon-benidorm-model-3-road-trip
Date: 2026-11-27 10:00
Modified: 2026-11-28
Lang: en
Category: Electric Mobility
Tags: tesla, model-3, road-trip, teslamate, charging
Summary: Just over 2,000 km across Portugal and Spain in a Tesla Model 3 Long Range RWD, with every leg and every Supercharger stop measured by TeslaMate: consumption, charging times and what it all cost.

At the end of September I drove from the Lisbon area to Benidorm and back in my Tesla Model 3 Long Range RWD (2026). Range anxiety is still the first question people ask about electric cars on long trips, so instead of telling you "it went fine", here's the data.

Everything below comes from [TeslaMate](https://github.com/teslamate-org/teslamate), the self-hosted data logger I run in my homelab, which records every drive and every charging session straight from the car.

> **About the data:** to keep things private, exact dates, addresses and local driving (around home and around Benidorm) are left out. Distances start and end in the Lisbon area. Consumption is TeslaMate's estimate, based on the drop in rated range; charging energy and costs are per session, as recorded.

## The trip at a glance

<ul class="stat-grid">
    <li><span class="stat-label">Distance</span><span class="stat-value">2,033<span class="stat-unit">km</span></span></li>
    <li><span class="stat-label">Average consumption</span><span class="stat-value">15.2<span class="stat-unit">kWh/100 km</span></span></li>
    <li><span class="stat-label">Charging cost</span><span class="stat-value">€102<span class="stat-unit">(€5.02/100 km)</span></span></li>
    <li><span class="stat-label">Supercharger stops</span><span class="stat-value">7<span class="stat-unit">3h14 in total</span></span></li>
</ul>

- **Outbound:** 996 km over two days, with an overnight stop between Mérida and Manzanares. 10h17 of driving and 77 minutes of charging.
- **Return:** 1,037 km in a single day, about 12h40 from Benidorm to the Lisbon area. 10h24 of driving and 1h57 of charging.
- **Energy:** 286 kWh added at Superchargers, at an average of **€0.356/kWh**.
- **Tolls:** about €28, all in Portugal: €22 on the way out (Lisbon to Elvas) and €6 on the way back (Castelo Branco to Lisbon). No tolls at all in Spain.
- **Load:** four people on board and both trunks, front and rear, packed to the brim.
- **Driving:** always at the speed limit, 120 km/h on motorways wherever possible. I never slowed down to save battery.
- **Temperatures:** 21 to 36 °C outside, with the air conditioning on and set to 22 °C for the entire trip.

## Consumption, leg by leg

<div class="trip-chart" data-chart="consumption" data-trip="2026-09-benidorm"></div>
<p class="chart-caption">Hover over a bar for distance, speed, temperature and energy used.</p>

| Leg | km | Time | km/h | °C | kWh/100 km | Battery |
|:--|--:|--:|--:|--:|--:|--:|
| **Outbound** | | | | | | |
| Lisbon area → Mérida | 291 | 2h38 | 111 | 24 | 15.5 | 87% → 32% |
| Mérida → Manzanares (overnight stop) | 328 | 3h53 | 84 | 21 | 14.2 | 80% → 23% |
| Manzanares → Villar de Chinchilla | 204 | 2h05 | 98 | 25 | 16.8 | 68% → 26% |
| Villar de Chinchilla → Benidorm | 173 | 1h41 | 103 | 26 | 13.3 | 84% → 56% |
| **Return** | | | | | | |
| Benidorm → Villar de Chinchilla | 173 | 1h43 | 101 | 27 | 18.3 | 54% → 15% |
| Villar de Chinchilla → Ocaña | 256 | 2h15 | 114 | 31 | 14.5 | 74% → 29% |
| Ocaña → Oropesa | 183 | 1h55 | 96 | 36 | 14.2 | 80% → 48% |
| Oropesa → Castelo Branco | 236 | 2h44 | 86 | 36 | 15.0 | 77% → 34% |
| Castelo Branco → Lisbon area | 190 | 1h47 | 106 | 23 | 15.4 | 96% → 60% |

What stands out:

- **Elevation beats speed.** The same road between Benidorm and Villar de Chinchilla cost **18.3 kWh/100 km** going up and only **13.3** coming down. Benidorm is at sea level and the La Mancha plateau sits several hundred metres higher; that climb shows up clearly in the numbers, and the descent gives most of it back.
- **Speed matters less than I expected, at these temperatures.** The fastest leg (Villar de Chinchilla → Ocaña, 114 km/h average) came in at 14.5 kWh/100 km, below the trip average. Over long, flat motorway stretches the Model 3 is remarkably efficient, even fully loaded and cruising at the 120 km/h limit.
- **Heat costs little.** Ocaña → Oropesa ran at 36 °C with the AC working hard and still averaged 14.2 kWh/100 km. Cabin cooling is a small share of the energy compared with aerodynamics and elevation.

## Charging

<div class="trip-chart" data-chart="soc" data-trip="2026-09-benidorm"></div>
<p class="chart-caption">Battery level by distance driven. Each jump is a Supercharger stop; hover over a marker for details.</p>

| Supercharger | Battery | kWh | Time | Cost | €/kWh |
|:--|--:|--:|--:|--:|--:|
| **Outbound** | | | | | |
| Mérida (ES) | 32% → 80% | 39.0 | 26 min | €11.34 | 0.290 |
| Manzanares (ES) | 25% → 69% | 35.3 | 19 min | €11.75 | 0.333 |
| Villar de Chinchilla (ES) | 26% → 84% | 47.2 | 32 min | €15.80 | 0.335 |
| **Return** | | | | | |
| Villar de Chinchilla (ES) | 15% → 74% | 48.1 | 26 min | €17.50 | 0.364 |
| Ocaña (ES) | 29% → 80% | 41.7 | 27 min | €15.03 | 0.360 |
| Oropesa (ES) | 48% → 77% | 24.1 | 16 min | €8.58 | 0.356 |
| Castelo Branco (PT) | 34% → 96% | 51.0 | 48 min | €22.04 | 0.432 |

A few notes from the road:

- **Stops lined up with breaks.** Most stops were 16 to 30 minutes, which is about how long a coffee, a bathroom break and stretching your legs take anyway. I never waited for the car: every time I got back to it, it already had more charge than the next leg needed.
- **Castelo Branco was a dinner stop, not a charging stop.** We crossed back into Portugal starving, so we went for steaks at Portugália in Fórum Castelo Branco, right next to the Superchargers, and I left the car charging for the whole meal. That's why it went up to 96%, far more than needed: I arrived in the Lisbon area with 60%. Above 80% charging slows down a lot (64 kW on average for that session, against 90 to 115 kW at the others), but it didn't cost us a minute. It was the most expensive stop of the trip, though: €0.432/kWh, against €0.29 to €0.36 in Spain.
- **No need to charge at the overnight stop.** I left Mérida with 80%, which was enough to reach Manzanares the next day with 23% to spare.
- **Barely any loss while parked.** The car sat for almost a week in Benidorm and lost only about 1% of battery.
- **Arriving low is fine when the charger is planned.** I reached Villar de Chinchilla with 15% on the way back. That's more than enough margin when the car's navigation is routing you to a Supercharger and showing the predicted arrival level.

## On the road

- **Mérida → Manzanares: national roads in the dark.** Much of this leg was on national roads, not always in the best condition, but always very empty and very dark. With no street lighting at all, the headlights attracted insects, and I hit thousands of them. No exaggeration: I arrived with the whole front of the car covered. It's also the slowest leg in the table (84 km/h on average), which helps explain its low consumption.
- **A different way home.** On the way back we took another route, mostly motorway. But as we approached the Portuguese border, the motorway on the Spanish side was in terrible shape: we drove for many kilometres in the left lane, with nobody in the right one, because the right lane was badly damaged, probably by lorries. That's the Oropesa → Castelo Branco leg, the second slowest of the trip (86 km/h on average).

## Low-emission zones: check before you go

Many Spanish cities now have low-emission zones (*Zonas de Bajas Emisiones*, ZBE), and Benidorm is one of them. Access is usually checked by cameras that read number plates. An electric car is normally allowed in, but a car registered abroad has no Spanish environmental label, so the system can't know it's electric unless the plate has been registered beforehand. Skip that step and you risk a fine arriving at home weeks later.

The rules and the registration process change from city to city, so check the official site of each municipality you'll drive into before the trip.

For Benidorm, these are the two sites I used:

- [Visit Benidorm: Low Emission Zone (ZBE)](https://en.visitbenidorm.es/ver/8201/zona-de-bajas-emisiones-en-benidorm-zbe.html/)
- [RACE: Benidorm ZBE map](https://www.race.es/zonas-de-bajas-emisiones/mapa-zbe-benidorm) (in Spanish)

In my case, I contacted the hotel, the Benidorm city council and the car park before leaving, to make sure everyone was aligned and everything would be properly registered as soon as I arrived. In the end, the hotel took the car's number plate and handled the authorisation for us.

## Was it worth it?

In money, clearly: €102 in charging for just over 2,000 km, or about **€5 per 100 km** (not counting the difference between the 87% I left with and the 60% I came back with). For comparison, a diesel car using 5.0 L/100 km would cost **€9 per 100 km at €1.80/L** (about what diesel costs as I write this), or **€10 per 100 km at €2.00/L** (what it cost at the cheapest stations at the time of the trip). That's €183 to €203 for the same trip, roughly double. Tolls (about €28) would be the same for both cars, so I left them out of the comparison.

In time, the cost was about three hours of charging over three days of driving. All of it overlapped with breaks we would have taken anyway, coffee, lunch or dinner, so in practice the charging didn't add any time to the trip.

For me, the more interesting result is the data itself: seeing in numbers how much more elevation matters than speed or temperature. I'll keep doing these reports for future trips, and the tooling for them (a small script that turns TeslaMate data into anonymised per-leg numbers) will probably get its own post.
